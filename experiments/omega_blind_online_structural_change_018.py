#!/usr/bin/env python3
"""Ω-018: blind online detection of state, link, and rule changes.
Synthetic binary benchmark. The detector receives streams, not the change time.
"""
import json
from pathlib import Path
import numpy as np

N, T, BASE, WIN, STRIDE, NOISE = 4, 2400, 600, 400, 20, 0.01
CAL_SEEDS = range(1000, 1200)
TEST_SEEDS = range(3000, 3200)
PAIRS = [(0,1),(1,2),(2,3),(0,3)]

def make_table(rng):
    while True:
        z = rng.integers(0,2,4,dtype=np.int8)
        if all(any(z[m] != z[m^(1<<b)] for m in range(4) if not (m&(1<<b))) for b in range(2)):
            return z

def generate(seed, kind):
    rng=np.random.default_rng(seed)
    x=rng.integers(0,2,(T,N),dtype=np.int8)
    h=np.zeros(T,dtype=np.int8)
    cp=int(rng.integers(1100,1501))
    for t in range(1,T):
        p=.40 if kind=="state" and t>=cp else .03
        h[t]=h[t-1]^int(rng.random()<p)
    tables=[make_table(rng) for _ in range(N)]
    changed=[z.copy() for z in tables]
    if kind=="rule":
        changed[2]=make_table(rng)
        while np.array_equal(changed[2],tables[2]): changed[2]=make_table(rng)
    y=np.zeros((T,N),dtype=np.int8)
    for t in range(T):
        for i,(a,b) in enumerate(PAIRS):
            tab=changed[i] if kind=="rule" and t>=cp else tables[i]
            value=int(tab[int(x[t,a]) | (int(x[t,b])<<1)])
            hidden_link=(i==0)
            if kind=="link" and t>=cp: hidden_link=(i==2)
            if hidden_link: value ^= int(h[t])
            y[t,i]=value
    y ^= (rng.random(y.shape)<NOISE).astype(np.int8)
    return x,y,cp

def learn_visible(x,y):
    tabs=[]
    for i,(a,b) in enumerate(PAIRS):
        idx=x[:,a] | (x[:,b]<<1)
        tab=np.zeros(4,dtype=np.int8)
        for k in range(4):
            vals=y[idx==k,i]
            if len(vals): tab[k]=int(np.mean(vals)>=.5)
        tabs.append(tab)
    return tabs

def residuals(x,y,tabs):
    r=np.zeros_like(y)
    for i,(a,b) in enumerate(PAIRS):
        idx=x[:,a] | (x[:,b]<<1)
        r[:,i]=y[:,i]^tabs[i][idx]
    return r

def features(r,lo,hi):
    z=r[lo:hi]
    ac=[]
    for i in range(N):
        q=z[:,i].astype(float)
        if q[:-1].std()==0 or q[1:].std()==0: ac.append(0.)
        else:
            v=np.corrcoef(q[:-1],q[1:])[0,1]
            ac.append(float(v) if np.isfinite(v) else 0.)
    return np.asarray(ac),z.mean(axis=0)

def scan(seed,kind):
    x,y,cp=generate(seed,kind)
    tabs=learn_visible(x[:BASE],y[:BASE])
    r=residuals(x,y,tabs)
    base_ac,base_er=features(r,0,BASE)
    rows=[]
    for end in range(BASE+WIN,T+1,STRIDE):
        ac,er=features(r,end-WIN,end)
        rows.append((end,ac-base_ac,er-base_er))
    return cp,rows

def main():
    # Calibrate channel-specific family-wise thresholds on stable streams.
    cal_ac=[]; cal_er=[]
    for seed in CAL_SEEDS:
        _,rows=scan(seed,"stable")
        rows=[q for q in rows if q[0]>=BASE+WIN]
        cal_ac.append([max(abs(q[1][i]) for q in rows) for i in range(N)])
        cal_er.append([max(abs(q[2][i]) for q in rows) for i in range(N)])
    thr_ac=np.quantile(np.asarray(cal_ac),.99,axis=0)
    thr_er=np.quantile(np.asarray(cal_er),.99,axis=0)

    def detect(rows):
        for end,da,de in rows:
            a0,a2=da[0],da[2]
            if a0 < -thr_ac[0] and a2 > thr_ac[2]: return end,"link"
            if a0 < -thr_ac[0] and abs(a2) <= thr_ac[2]: return end,"state"
            if de[2] > thr_er[2] and np.max(np.abs(da)) <= np.max(thr_ac): return end,"rule"
        return None

    result={}
    for kind in ("state","link","rule","stable"):
        detections=[]
        for seed in TEST_SEEDS:
            cp,rows=scan(seed,kind)
            hit=detect([q for q in rows if q[0]>=BASE+WIN])
            detections.append((cp,hit))
        if kind=="stable":
            fp=sum(hit is not None for _,hit in detections)
            result[kind]={"false_alarms":fp,"test_streams":len(detections),"false_alarm_rate":fp/len(detections)}
        else:
            correct=sum(hit is not None and hit[1]==kind and hit[0]>=cp for cp,hit in detections)
            early=sum(hit is not None and hit[0]<cp for cp,hit in detections)
            wrong=sum(hit is not None and hit[1]!=kind and hit[0]>=cp for cp,hit in detections)
            missed=sum(hit is None for _,hit in detections)
            delays=[hit[0]-cp for cp,hit in detections if hit is not None and hit[1]==kind and hit[0]>=cp]
            result[kind]={
                "correct_after_change":correct,"early_detections":early,
                "wrong_type_after_change":wrong,"missed":missed,
                "detection_rate":correct/len(detections),
                "mean_detection_delay":float(np.mean(delays)) if delays else None
            }
    output={
        "experiment":"Ω-018","observed_channels":N,"hidden_state_channels":1,
        "steps":T,"baseline_steps":BASE,"rolling_window":WIN,"stride":STRIDE,
        "measurement_noise":NOISE,"calibration_seeds":[min(CAL_SEEDS),max(CAL_SEEDS)],
        "test_seeds":[min(TEST_SEEDS),max(TEST_SEEDS)],
        "change_time_randomized_range":[1100,1500],
        "calibrated_autocorrelation_thresholds":thr_ac.tolist(),
        "calibrated_residual_mean_thresholds":thr_er.tolist(),
        "results":result,
        "limitations":[
            "Synthetic benchmark with fixed visible input-parent pairs.",
            "The initial visible truth tables are learned from the first baseline interval.",
            "The hidden variable is a one-bit Markov process.",
            "Only one change type occurs per stream.",
            "This is a restricted online detector, not general hidden graph reconstruction."
        ]
    }
    Path("OMEGA_018_RESULTS.json").write_text(json.dumps(output,indent=2)+"\n")
    print(json.dumps(output,indent=2))

if __name__=="__main__": main()

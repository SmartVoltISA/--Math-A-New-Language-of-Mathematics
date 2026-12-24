#!/usr/bin/env python3
"""TIME / POSSIBILITY 005: dual-timescale reversible adaptation."""
import numpy as np, pandas as pd, json, hashlib
from pathlib import Path
from scipy.special import expit
from scipy.stats import t as tdist
N,STEPS,SEEDS,WINDOW=24,360,120,12
ETA_FAST,ETA_SINGLE,ETA_SLOW,L2,NOISE=.002,.001,.0002,.08,.22
OUT=Path(__file__).resolve().parent
def mkW(rng,scale):
    W=np.zeros((N,N))
    for i in range(N):
        js=rng.choice(np.delete(np.arange(N),i),4,replace=False)
        W[i,js]=rng.choice([-1.,1.],4)*scale/4
    return W
def sim(seed):
    rng=np.random.default_rng(seed); W0=mkW(rng,.75); W1=mkW(rng,1.); W2=mkW(rng,.9)
    b=rng.normal(0,.08,N); q=rng.choice([-1,1],N).astype(np.int8)
    states=[q.copy()]; hs=[]; regs=[]
    for step in range(STEPS):
        h=float(rng.choice([-1.,-.5,0.,.5,1.]))
        reg=0 if step<100 or 200<=step<280 else (1 if step<200 else 2)
        W=(W0,W1,W2)[reg]
        p=expit((b+.85*h+W@q)/NOISE)
        q=np.where(rng.random(N)<p,1,-1).astype(np.int8)
        states.append(q.copy()); hs.append(h); regs.append(reg)
    return np.asarray(states),np.asarray(hs),np.asarray(regs),W0,b
def pred(W,q,h,b): return expit((b+.85*h+W@q)/NOISE)
def bce(p,y):
    yy=(y>0).astype(float)
    return -np.mean(yy*np.log(np.clip(p,1e-9,1))+(1-yy)*np.log(np.clip(1-p,1e-9,1)))
def update(W,q,y,h,b,W0,eta):
    p=pred(W,q,h,b); r=p-(y>0).astype(float)
    W-=eta*(np.outer(r,q)/NOISE+L2*(W-W0)); np.fill_diagonal(W,0)
    return W
def ci(v):
    a=np.asarray(v,float); n=len(a); m=a.mean(); se=a.std(ddof=1)/np.sqrt(n); q=tdist.ppf(.975,n-1)
    return [float(m),float(m-q*se),float(m+q*se)]
def main():
    rows=[]
    for seed in range(105000,105000+SEEDS):
        states,hs,regs,W0,b=sim(seed); Ws=W0.copy(); Wf=W0.copy(); Wl=W0.copy()
        hist={"base":[],"fast":[],"slow":[]}
        for step in range(STEPS):
            q,y,h=states[step],states[step+1],hs[step]
            p0,pf,pl=pred(W0,q,h,b),pred(Wf,q,h,b),pred(Wl,q,h,b)
            ps=pred(Ws,q,h,b)
            means={k:(np.mean(v[-WINDOW:]) if len(v)>=WINDOW else np.inf) for k,v in hist.items()}
            choice=min(means,key=means.get) if len(hist["base"])>=WINDOW else "base"
            psel={"base":p0,"fast":pf,"slow":pl}[choice]
            rows.append((seed,step,int(regs[step]),np.mean((p0>=.5)!=(y>0)),np.mean((ps>=.5)!=(y>0)),
                         np.mean((pf>=.5)!=(y>0)),np.mean((pl>=.5)!=(y>0)),
                         np.mean((psel>=.5)!=(y>0)),choice))
            hist["base"].append(bce(p0,y)); hist["fast"].append(bce(pf,y)); hist["slow"].append(bce(pl,y))
            Ws=update(Ws,q,y,h,b,W0,ETA_SINGLE)
            Wf=update(Wf,q,y,h,b,W0,ETA_FAST)
            Wl=update(Wl,q,y,h,b,W0,ETA_SLOW)
    df=pd.DataFrame(rows,columns=["seed","step","regime","fixed_error","single_adaptive_error","fast_error","slow_error","dual_selector_error","selected"])
    df["phase"]=np.select([df.step<100,df.step<200,df.step<280],[0,1,2],default=3)
    df.to_csv(OUT/"omega_plec_time_possibility_005_raw.csv",index=False,float_format="%.8f")
    per=df.groupby(["seed","phase"])[["fixed_error","single_adaptive_error","fast_error","slow_error","dual_selector_error"]].mean().reset_index()
    summary={"experiment":"TIME_POSSIBILITY_005","seeds":SEEDS,"nodes":N,"steps_per_seed":STEPS,"transitions":SEEDS*STEPS,"window":WINDOW,"phase_results":{},"selection_by_phase":{}}
    cols=["fixed_error","single_adaptive_error","fast_error","slow_error","dual_selector_error"]
    for ph in range(4):
        sub=per[per.phase==ph]
        summary["phase_results"][str(ph)]={c:ci(sub[c]) for c in cols}
        summary["phase_results"][str(ph)]["dual_minus_single_pp"]=ci((sub.dual_selector_error-sub.single_adaptive_error)*100)
        summary["selection_by_phase"][str(ph)]={str(k):float(v) for k,v in df[df.phase==ph].selected.value_counts(normalize=True).items()}
    raw=OUT/"omega_plec_time_possibility_005_raw.csv"
    summary["sha256_csv"]=hashlib.sha256(raw.read_bytes()).hexdigest()
    (OUT/"omega_plec_time_possibility_005_summary.json").write_text(json.dumps(summary,indent=2))
    print(json.dumps(summary,indent=2))
if __name__=="__main__": main()

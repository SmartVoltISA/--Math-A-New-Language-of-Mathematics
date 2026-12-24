#!/usr/bin/env python3
"""TIME / POSSIBILITY 003: adaptive transition-rule test in a synthetic binary network."""
from __future__ import annotations
import json
from pathlib import Path
import numpy as np
import pandas as pd
from scipy.special import expit
from scipy.stats import t as tdist

N=24
STEPS=360
SEEDS=300
BASE_SEED=84000
ETA_EDGE=0.001
L2_EDGE=0.08
ETA_GLOBAL=0.003
FIELD_LEVELS=np.array([-1.0,-0.5,0.0,0.5,1.0])
OUT=Path(__file__).resolve().parent

def make_W(rng, scale):
    W=np.zeros((N,N),dtype=float)
    for i in range(N):
        js=rng.choice([j for j in range(N) if j!=i],size=4,replace=False)
        W[i,js]=rng.choice([-1.0,1.0],size=4)*scale/4.0
    return W

def transition(q,h,W,bias,rng):
    z=bias+0.85*h+W@q
    p=expit(z/0.22)
    return np.where(rng.random(N)<p,1,-1).astype(np.int8)

def simulate(seed):
    rng=np.random.default_rng(seed)
    W0=make_W(rng,0.75)
    W1=make_W(rng,1.0)
    W2=make_W(rng,0.9)
    bias=rng.normal(0,0.08,N)
    q=np.where(rng.random(N)<0.5,1,-1).astype(np.int8)
    states=[q.copy()]
    fields=[]
    regimes=[]
    for step in range(STEPS):
        h=float(rng.choice(FIELD_LEVELS))
        if step<100: W,reg=W0,0
        elif step<200: W,reg=W1,1
        elif step<280: W,reg=W0,0
        else: W,reg=W2,2
        q=transition(q,h,W,bias,rng)
        states.append(q.copy())
        fields.append(h)
        regimes.append(reg)
    return np.asarray(states,dtype=np.int8),np.asarray(fields),np.asarray(regimes),W0,W1,W2,bias

def run(seed):
    states,fields,regimes,W0,W1,W2,bias=simulate(seed)
    W_ad=W0.copy()
    scale=1.0
    rows=[]
    for step in range(STEPS):
        q=states[step].astype(float)
        y=states[step+1]
        h=fields[step]
        yy=(y>0).astype(float)
        Wtrue={0:W0,1:W1,2:W2}[int(regimes[step])]
        p_fixed=expit((bias+0.85*h+W0@q)/0.22)
        p_global=expit((bias+0.85*h+scale*(W0@q))/0.22)
        p_rel=expit((bias+0.85*h+W_ad@q)/0.22)
        p_oracle=expit((bias+0.85*h+Wtrue@q)/0.22)
        e_fixed=float(np.mean((p_fixed>=0.5)!=yy))
        e_global=float(np.mean((p_global>=0.5)!=yy))
        e_rel=float(np.mean((p_rel>=0.5)!=yy))
        e_oracle=float(np.mean((p_oracle>=0.5)!=yy))
        rows.append((seed,step,int(regimes[step]),e_fixed,e_global,e_rel,e_oracle))
        grad_global=float(np.mean((p_global-yy)*(W0@q)/0.22)+0.05*(scale-1.0))
        scale=float(np.clip(scale-ETA_GLOBAL*grad_global,0.2,2.0))
        gradW=np.outer(p_rel-yy,q)/0.22+L2_EDGE*(W_ad-W0)
        W_ad-=ETA_EDGE*gradW
        np.fill_diagonal(W_ad,0.0)
    return rows

def ci(x):
    a=np.asarray(x,dtype=float)
    n=len(a); m=float(a.mean())
    se=float(a.std(ddof=1)/np.sqrt(n))
    q=float(tdist.ppf(0.975,n-1))
    return {"mean":m,"ci95_low":m-q*se,"ci95_high":m+q*se,"sd":float(a.std(ddof=1))}

def main():
    rows=[]
    for i in range(SEEDS):
        rows.extend(run(BASE_SEED+i))
    cols=["seed","step","regime","fixed_full_state_error","global_adaptive_error",
          "relational_adaptive_error","true_rule_oracle_error"]
    df=pd.DataFrame(rows,columns=cols)
    df["phase"]=np.select([df.step<100,df.step<200,df.step<280],[0,1,2],default=3)
    df.to_csv(OUT/"omega_plec_time_possibility_003_raw.csv",index=False,float_format="%.8f")
    per=df.groupby(["seed","phase"])[cols[3:7]].mean().reset_index()
    names={0:"baseline_regime_0",1:"changed_regime_1",2:"return_regime_0",3:"novel_regime_2"}
    summary={}
    for phase in range(4):
        sub=per[per.phase==phase]
        summary[names[phase]]={}
        for col in cols[3:7]:
            summary[names[phase]][col]=ci(sub[col])
        for col in ["global_adaptive_error","relational_adaptive_error"]:
            summary[names[phase]][col+"_gain_vs_fixed"]=ci(sub["fixed_full_state_error"]-sub[col])
    summary["design"]={"seeds":SEEDS,"nodes":N,"steps_per_seed":STEPS,
        "total_transitions":SEEDS*STEPS,"regime_schedule":{"0-99":"W0","100-199":"W1","200-279":"W0 return","280-359":"W2 novel"},
        "eta_edge":ETA_EDGE,"l2_edge":L2_EDGE,"eta_global":ETA_GLOBAL,
        "field_levels":FIELD_LEVELS.tolist(),"noise_scale":0.22}
    (OUT/"omega_plec_time_possibility_003_summary.json").write_text(json.dumps(summary,indent=2)+"\n")
    print(json.dumps(summary,indent=2))

if __name__=="__main__":
    main()

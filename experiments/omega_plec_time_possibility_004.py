#!/usr/bin/env python3
"""TIME / POSSIBILITY 004: causal transition-rule bank retrieval in a synthetic binary network."""
from __future__ import annotations
import json
from pathlib import Path
import numpy as np
import pandas as pd
from scipy.special import expit
from scipy.stats import t as tdist

N=24; STEPS=360; SEEDS=300; BASE_SEED=97000
WINDOW=8; SAVE_EVERY=40; MAX_BANK=8; ETA=0.001; L2=0.08
OUT=Path(__file__).resolve().parent

def make_W(rng,scale):
    W=np.zeros((N,N))
    for i in range(N):
        js=rng.choice([j for j in range(N) if j!=i],size=4,replace=False)
        W[i,js]=rng.choice([-1.0,1.0],size=4)*scale/4.0
    return W

def transition(q,h,W,bias,rng):
    p=expit((bias+0.85*h+W@q)/0.22)
    return np.where(rng.random(N)<p,1,-1).astype(np.int8)

def simulate(seed):
    rng=np.random.default_rng(seed)
    W0=make_W(rng,0.75); W1=make_W(rng,1.0); W2=make_W(rng,0.9)
    bias=rng.normal(0,0.08,N)
    q=np.where(rng.random(N)<0.5,1,-1).astype(np.int8)
    states=[q.copy()]; fields=[]; regimes=[]
    for step in range(STEPS):
        h=float(rng.choice([-1.0,-0.5,0.0,0.5,1.0]))
        if step<100: W,reg=W0,0
        elif step<200: W,reg=W1,1
        elif step<280: W,reg=W0,0
        else: W,reg=W2,2
        q=transition(q,h,W,bias,rng)
        states.append(q.copy()); fields.append(h); regimes.append(reg)
    return np.asarray(states),np.asarray(fields),np.asarray(regimes),W0,bias

def logloss(W,Q,H,Y,bias):
    z=bias[None,:]+0.85*H[:,None]+Q@W.T
    p=np.clip(expit(z/0.22),1e-9,1-1e-9)
    yy=(Y>0).astype(float)
    return float(np.mean(-(yy*np.log(p)+(1-yy)*np.log(1-p))))

def run(seed):
    states,fields,regimes,W0,bias=simulate(seed)
    W_ad=W0.copy(); bank=[W0.copy()]; rows=[]
    for step in range(STEPS):
        q=states[step].astype(float); y=states[step+1]; h=fields[step]
        yy=(y>0).astype(float)
        p0=expit((bias+0.85*h+W0@q)/0.22)
        pa=expit((bias+0.85*h+W_ad@q)/0.22)
        e0=float(np.mean((p0>=0.5)!=yy)); ea=float(np.mean((pa>=0.5)!=yy))
        if step>=WINDOW:
            Q=states[step-WINDOW:step].astype(float)
            H=fields[step-WINDOW:step]
            Y=states[step-WINDOW+1:step+1]
            losses=[logloss(W,Q,H,Y,bias) for W in bank]
            losses.append(logloss(W_ad,Q,H,Y,bias))
            idx=int(np.argmin(losses))
            Wsel=bank[idx] if idx<len(bank) else W_ad
            stored=int(idx<len(bank))
        else:
            Wsel=W0; stored=1
        ps=expit((bias+0.85*h+Wsel@q)/0.22)
        eb=float(np.mean((ps>=0.5)!=yy))
        rows.append((seed,step,int(regimes[step]),e0,ea,eb,stored,len(bank)))
        gradW=np.outer(pa-yy,q)/0.22+L2*(W_ad-W0)
        W_ad-=ETA*gradW
        np.fill_diagonal(W_ad,0.0)
        if (step+1)%SAVE_EVERY==0:
            bank.append(W_ad.copy())
            if len(bank)>MAX_BANK: bank.pop(1)
    return rows

def ci(x):
    a=np.asarray(x,dtype=float); n=len(a); m=float(a.mean())
    se=float(a.std(ddof=1)/np.sqrt(n)); q=float(tdist.ppf(0.975,n-1))
    return {"mean":m,"ci95_low":m-q*se,"ci95_high":m+q*se}

def main():
    rows=[]
    for i in range(SEEDS): rows.extend(run(BASE_SEED+i))
    cols=["seed","step","regime","fixed_error","adaptive_error","bank_error","selected_stored_model","bank_size"]
    df=pd.DataFrame(rows,columns=cols)
    df["phase"]=np.select([df.step<100,df.step<200,df.step<280],[0,1,2],default=3)
    df.to_csv(OUT/"omega_plec_time_possibility_004_raw.csv",index=False,float_format="%.8f")
    per=df.groupby(["seed","phase"])[["fixed_error","adaptive_error","bank_error"]].mean().reset_index()
    summary={}; names={0:"baseline_W0",1:"changed_W1",2:"return_W0",3:"novel_W2"}
    for ph in range(4):
        sub=per[per.phase==ph]; summary[names[ph]]={}
        for c in ["fixed_error","adaptive_error","bank_error"]: summary[names[ph]][c]=ci(sub[c])
        summary[names[ph]]["bank_gain_vs_fixed"]=ci(sub.fixed_error-sub.bank_error)
        summary[names[ph]]["bank_gain_vs_adaptive"]=ci(sub.adaptive_error-sub.bank_error)
        summary[names[ph]]["stored_model_selection_rate"]=float(df[df.phase==ph].groupby("seed").selected_stored_model.mean().mean())
    summary["design"]={"seeds":SEEDS,"nodes":N,"steps_per_seed":STEPS,"total_transitions":SEEDS*STEPS,
        "window":WINDOW,"snapshot_interval":SAVE_EVERY,"max_bank":MAX_BANK,"edge_learning_rate":ETA,
        "edge_shrinkage":L2,"regime_schedule":"W0(0-99) -> W1(100-199) -> W0(200-279) -> W2(280-359)"}
    (OUT/"omega_plec_time_possibility_004_summary.json").write_text(json.dumps(summary,indent=2)+"\n")
    print(json.dumps(summary,indent=2))

if __name__=="__main__": main()

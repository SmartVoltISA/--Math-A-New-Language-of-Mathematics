#!/usr/bin/env python3
"""Ω-Memory v2: relevance, staleness and corrupted-memory controls."""
import json
import numpy as np

SEEDS=[20270111,20270112,20270113,20270114,20270115]
EPISODES=180
N_CAL=12
N_TEST=32
SIGMA=0.035
RIDGE=1e-7

def phi(kind,x):
    if kind=="linear": return np.c_[x,np.ones_like(x)]
    if kind=="quadratic": return np.c_[x*x,x,np.ones_like(x)]
    return np.c_[np.exp(np.clip(x,-2.5,2.5)),np.ones_like(x)]

def law(kind,x,p):
    a,b=p[:2]
    if kind=="linear": return a*x+b
    if kind=="quadratic": return a*x*x+b*x
    return a*np.exp(np.clip(b*x,-2.5,2.5))

def fit(kind,x,y):
    X=phi(kind,x)
    return np.linalg.solve(X.T@X+RIDGE*np.eye(X.shape[1]),X.T@y)

def pred(kind,c,x): return phi(kind,x)@c

def episode(rng,i):
    kind=["linear","quadratic","exponential"][(i//15)%3]
    regime="base" if i<75 else ("shift" if i<135 else "wide")
    lo,hi={"base":(-1,1),"shift":(-1.3,1.3),"wide":(-1.8,1.8)}[regime]
    block=i//15
    a=0.7+0.12*block+rng.normal(0,.12)
    b=rng.uniform(-.25,.25)
    if i in (48,96,144): a += 0.8
    p=(a,b)
    xc=rng.uniform(lo,hi,N_CAL)
    xt=np.linspace(lo,hi,N_TEST)
    yc=law(kind,xc,p)+rng.normal(0,SIGMA,N_CAL)
    yt=law(kind,xt,p)+rng.normal(0,SIGMA,N_TEST)
    return kind,regime,xc,yc,xt,yt

def rmse(yhat,y): return float(np.sqrt(np.mean((yhat-y)**2)))

def run(seed):
    rng=np.random.default_rng(seed)
    mem=[]
    labels=["A_current_only","B_unfiltered_raw","C_similarity_raw","D_gated_structured"]
    out={k:[] for k in labels}
    for i in range(EPISODES):
        kind,reg,xc,yc,xt,yt=episode(rng,i)
        c0=fit(kind,xc,yc)
        out[labels[0]].append(rmse(pred(kind,c0,xt),yt))
        raw=[r for r in mem if r["kind"]==kind and r["regime"]==reg and "x" in r]
        if raw:
            xx=np.concatenate([r["x"] for r in raw[-10:]]+[xc])
            yy=np.concatenate([r["y"] for r in raw[-10:]]+[yc])
            cb=fit(kind,xx,yy)
        else: cb=c0
        out[labels[1]].append(rmse(pred(kind,cb,xt),yt))
        candidates=[r for r in mem if r["kind"]==kind and r["regime"]==reg and "coef" in r]
        if candidates:
            ds=np.array([np.linalg.norm(r["coef"]-c0) for r in candidates])
            order=np.argsort(ds)[:5]
            weights=np.exp(-ds[order]/(np.median(ds[order])+1e-6))
            weights=weights/weights.sum()
            old=np.average(np.stack([candidates[j]["coef"] for j in order]),axis=0,weights=weights)
            cc=.5*c0+.5*old
        else: cc=c0
        out[labels[2]].append(rmse(pred(kind,cc,xt),yt))
        candidates=[r for r in mem if r["kind"]==kind and r["regime"]==reg and "coef" in r]
        if candidates:
            scored=[(rmse(pred(kind,r["coef"],xc),yc),r) for r in candidates[-20:]]
            olderr,oldrec=min(scored,key=lambda z:z[0])
            curerr=rmse(pred(kind,c0,xc),yc)
            age=i-oldrec["episode"]
            if age<=24 and olderr < .97*curerr:
                cd=.75*c0+.25*oldrec["coef"]
            else: cd=c0
        else: cd=c0
        out[labels[3]].append(rmse(pred(kind,cd,xt),yt))
        mem.append({"kind":kind,"regime":reg,"x":xc.copy(),"y":yc.copy(),
                    "coef":c0.copy(),"episode":i,"corrupted":False})
        if i%29==7 and mem:
            j=max(0,len(mem)-rng.integers(2,min(12,len(mem))+1))
            mem[j]["coef"]=mem[j]["coef"]+rng.normal(0,1.5,size=mem[j]["coef"].shape)
            if "y" in mem[j]: mem[j]["y"]=mem[j]["y"]+rng.normal(0,1.0,size=mem[j]["y"].shape)
            mem[j]["corrupted"]=True
        if len(mem)>260: mem.pop(0)
    return out

def main():
    agg={}; per={}
    for s in SEEDS:
        r=run(s); per[str(s)]={}
        for k,v in r.items():
            agg.setdefault(k,[]).extend(v)
            per[str(s)][k]=float(np.mean(v))
    a=float(np.mean(agg["A_current_only"]))
    summary={}
    for k,v in agg.items():
        summary[k]={"mean_rmse":float(np.mean(v)),"median_rmse":float(np.median(v)),
                    "p90_rmse":float(np.quantile(v,.9)),
                    "change_vs_A_pct":100*(float(np.mean(v))-a)/a}
    return {"title":"OMEGA-MEMORY-V2","classification":"SYNTHETIC_CONTROLLED_BENCHMARK",
            "seeds":SEEDS,"episodes_per_seed":EPISODES,"total_episodes_per_variant":len(SEEDS)*EPISODES,
            "calibration_points":N_CAL,"test_points":N_TEST,"noise_sigma":SIGMA,
            "memory_corruption":"periodic synthetic corruption of stored model and raw observations",
            "summary":summary,"per_seed":per,
            "limitations":["Synthetic known function families only.",
            "Task family and regime labels are visible to retrieval.",
            "Parameter drift and abrupt shifts are synthetic, not measured physical processes.",
            "Calibration residual gating is not a guarantee against overfitting.",
            "The test does not establish general intelligence or physical-law discovery."]}

if __name__=="__main__": print(json.dumps(main(),indent=2))

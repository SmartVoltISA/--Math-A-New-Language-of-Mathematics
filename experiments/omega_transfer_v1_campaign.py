#!/usr/bin/env python3
"""Ω-Transfer v1: test law-family transfer, parameter changes and concept drift."""
import json
import numpy as np

SEEDS=[20270131,20270201,20270202,20270203,20270204]
STREAMS=4
EP_PER_STREAM=50
SIGMA=.04
FAMILIES=["linear","quadratic","exponential","sine"]
UNKNOWN="cubic"
RIDGE=1e-5

def design(k,x):
    if k=="linear": return np.c_[x,np.ones_like(x)]
    if k=="quadratic": return np.c_[x*x,x,np.ones_like(x)]
    if k=="exponential": return np.c_[np.exp(np.clip(x,-2.5,2.5)),np.ones_like(x)]
    if k=="sine": return np.c_[np.sin(1.3*x),x,np.ones_like(x)]
    if k=="cubic": return np.c_[x**3,x*x,x,np.ones_like(x)]
    raise ValueError(k)

def truth(k,x,p):
    a,b,c=p
    if k=="linear": return a*x+b
    if k=="quadratic": return a*x*x+b*x+c
    if k=="exponential": return a*np.exp(np.clip(b*x,-2.5,2.5))+c
    if k=="sine": return a*np.sin(1.3*x+b)+c
    return a*x**3+b*x*x+c*x

def fit(k,x,y):
    X=design(k,x)
    return np.linalg.solve(X.T@X+RIDGE*np.eye(X.shape[1]),X.T@y)

def rmse(k,coef,x,y):
    return float(np.sqrt(np.mean((design(k,x)@coef-y)**2)))

def episode_data(rng, stream, t):
    families=["linear","quadratic","exponential","sine"]
    k=families[stream]
    if t<20:
        lo,hi=-1,1
        phase="train"
        actual=k
    elif t<40:
        lo,hi=-2,2
        phase="transfer"
        actual=k
    else:
        lo,hi=-1.5,1.5
        phase="drift"
        actual=UNKNOWN if stream==3 else k
    scale=(1.0 if t<20 else 1.7 if t<40 else 1.25)
    p=(rng.uniform(.55,1.15)*scale,rng.uniform(-.35,.35),rng.uniform(-.2,.2))
    if t>=40 and stream==1:
        p=(p[0]*-1.4,p[1],p[2])
    x=rng.uniform(lo,hi,18)
    y=truth(actual,x,p)+rng.normal(0,SIGMA,len(x))
    return actual,phase,x,y

def aic_choice(x,y):
    vals=[]
    n=len(x)
    for k in FAMILIES:
        c=fit(k,x,y)
        e=max(np.mean((design(k,x)@c-y)**2),1e-9)
        p=design(k,x).shape[1]
        vals.append((n*np.log(e)+2*p+2*p*(p+1)/max(1,n-p-1),k,c))
    vals.sort(key=lambda z:z[0])
    return vals

def run(seed):
    rng=np.random.default_rng(seed)
    out={k:[] for k in ["A_episode_induction","B_frozen_memory","C_revisable_memory"]}
    diag={"C_correct_family":0,"C_abstain_unknown":0,"C_wrong_unknown_accept":0,
          "C_detected_drift":0,"C_preserved_parameter_change":0,"transfer_trials":0,
          "unknown_trials":0,"known_trials":0}
    for stream in range(STREAMS):
        stored=None
        validated=0
        for t in range(EP_PER_STREAM):
            actual,phase,x,y=episode_data(rng,stream,t)
            perm=rng.permutation(len(x)); tr=perm[:12]; va=perm[12:]
            xt,yt=x[tr],y[tr]; xv,yv=x[va],y[va]
            ranked=aic_choice(xt,yt)
            ka,ca=ranked[0][1],ranked[0][2]
            ea=rmse(ka,ca,xv,yv)
            out["A_episode_induction"].append(ea)
            if stored is None:
                stored=ka
            cb=fit(stored,xt,yt)
            eb=rmse(stored,cb,xv,yv)
            out["B_frozen_memory"].append(eb)
            ccand=stored if stored is not None else ka
            ccoef=fit(ccand,xt,yt)
            ecand=rmse(ccand,ccoef,xv,yv)
            if ecand <= ea*1.08:
                kc,coef,ec=ccand,ccoef,ecand
                if phase=="drift" and actual==UNKNOWN and kc!=UNKNOWN:
                    diag["C_wrong_unknown_accept"]+=1
            else:
                kc,coef,ec=ka,ca,ea
                if phase=="drift":
                    diag["C_detected_drift"]+=1
                if ec < ea*1.02:
                    stored=ka
                    validated=1
            if phase=="drift" and stream==3:
                if ec > .16:
                    diag["C_abstain_unknown"]+=1
                else:
                    diag["C_wrong_unknown_accept"]+=1
            out["C_revisable_memory"].append(ec)
            if actual==UNKNOWN: diag["unknown_trials"]+=1
            else: diag["known_trials"]+=1
            if kc==actual: diag["C_correct_family"]+=1
            if phase=="transfer": diag["transfer_trials"]+=1
            if phase=="drift" and actual!="cubic" and kc==actual:
                diag["C_preserved_parameter_change"]+=1
            if phase=="train" and ea < .12:
                if stored is None or validated==0:
                    stored=ka
                validated+=1
    return out,diag

def main():
    agg={k:[] for k in ["A_episode_induction","B_frozen_memory","C_revisable_memory"]}
    diags=[]; per={}
    for seed in SEEDS:
        r,d=run(seed); diags.append(d); per[str(seed)]={}
        for k,v in r.items():
            agg[k].extend(v); per[str(seed)][k]=float(np.mean(v))
    a=float(np.mean(agg["A_episode_induction"]))
    summary={}
    for k,v in agg.items():
        m=float(np.mean(v))
        summary[k]={"mean_rmse":m,"median_rmse":float(np.median(v)),
                    "p90_rmse":float(np.quantile(v,.9)),
                    "change_vs_A_pct":100*(m-a)/a}
    diagnostics={k:int(sum(d[k] for d in diags)) for k in diags[0]}
    return {"title":"OMEGA-TRANSFER-V1","classification":"SYNTHETIC_TRANSFER_AND_DRIFT_BENCHMARK",
            "seeds":SEEDS,"streams_per_seed":STREAMS,"episodes_per_stream":EP_PER_STREAM,
            "total_episodes":len(SEEDS)*STREAMS*EP_PER_STREAM,
            "calibration_split":"12 fit / 6 held-out validation",
            "noise_sigma":SIGMA,"summary":summary,"diagnostics":diagnostics,"per_seed":per,
            "limitations":["The benchmark uses a small predeclared family set.",
            "Unknown cubic family appears only in one stream's final drift phase.",
            "Memory logic is a deliberately simple baseline, not a mature learning algorithm.",
            "Validation uses six points and may be noisy.",
            "Synthetic results do not establish real-world or physical-law transfer."]}

if __name__=="__main__": print(json.dumps(main(),indent=2))

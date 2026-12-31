"""Paired sequential campaign for active vs random Ω observer selection."""
import numpy as np
from omega_geometry_observer_v2_2 import make_observer,sequential_test,choose_candidate

def run_one(rng,h,policy,discrepancy,max_steps=12,pool_size=80,alpha=.05,beta=.10):
    observations=[]
    for _ in range(max_steps):
        candidates=[make_observer(rng.normal(size=4),rng.uniform(.35,.9,3)) for _ in range(pool_size)]
        if policy=="active": idx,_=choose_candidate(candidates,discrepancy)
        else: idx=int(rng.integers(pool_size))
        P,C=candidates[idx]; mean0=P@np.zeros(4); mean1=P@discrepancy
        mean=mean1 if h else mean0
        y=mean+rng.multivariate_normal(np.zeros(3),C)
        observations.append((y,mean0,mean1,C))
        result=sequential_test(observations,alpha,beta)
        if result["decision"]!="UNRESOLVED": return result
    return sequential_test(observations,alpha,beta)

def campaign(trials=1000,seed=20270112,max_steps=12,pool_size=80,alpha=.05,beta=.10):
    rng=np.random.default_rng(seed)
    out={p:{h:{"correct":0,"wrong":0,"unresolved":0,"samples":0} for h in (0,1)} for p in ("active","random")}
    for _ in range(trials):
        direction=rng.normal(size=4); direction/=np.linalg.norm(direction)
        discrepancy=rng.uniform(.7,1.3)*direction
        for policy in ("active","random"):
            for h in (0,1):
                r=run_one(rng,h,policy,discrepancy,max_steps,pool_size,alpha,beta)
                key="correct" if ((r["decision"]=="H1")==bool(h)) else ("unresolved" if r["decision"]=="UNRESOLVED" else "wrong")
                out[policy][h][key]+=1; out[policy][h]["samples"]+=r["samples"]
    summary={}
    for p in out:
        summary[p]={}
        for h in (0,1):
            d=out[p][h]; summary[p][f"H{h}"]={"correct_rate":d["correct"]/trials,"wrong_rate":d["wrong"]/trials,"unresolved_rate":d["unresolved"]/trials,"mean_samples":d["samples"]/trials}
    return {"seed":seed,"trials":trials,"max_steps":max_steps,"pool_size":pool_size,"alpha":alpha,"beta":beta,"results":summary}

if __name__=="__main__": print(campaign())

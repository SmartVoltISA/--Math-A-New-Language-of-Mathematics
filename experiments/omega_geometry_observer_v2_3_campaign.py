"""Synthetic campaign for Ω v2.3: H0, H1 and out-of-family H2."""
import numpy as np
from omega_geometry_observer_v2_3 import make_observer, select_candidate, sequential_three_way


def run_case(rng, truth, policy, max_steps=8, pool_size=24):
    state0=np.zeros(4)
    state1=np.array([1.0,0.0,0.0,0.0])
    state2=np.array([0.0,2.0,-1.5,1.2])
    observations=[]
    for _ in range(max_steps):
        candidates=[make_observer(rng.normal(size=4),
                                  rng.uniform(.35,.9,3))
                    for _ in range(pool_size)]
        idx=select_candidate(candidates,state0,state1,policy,rng)
        P,C=candidates[idx]
        truth_state={0:state0,1:state1,2:state2}[truth]
        y=P@truth_state+rng.multivariate_normal(np.zeros(3),C)
        observations.append((P,C,y))
        result=sequential_three_way(observations,state0,state1,
                                    alpha=.05,inadequacy_limit=6.5,min_samples=2)
        if result["decision"]!="UNRESOLVED":
            return result
    return sequential_three_way(observations,state0,state1,
                                alpha=.05,inadequacy_limit=6.5,min_samples=2)


def campaign(trials=120,seed=20270113,max_steps=8,pool_size=24):
    rng=np.random.default_rng(seed)
    results={p:{h:{"correct":0,"wrong":0,"inadequate":0,"unresolved":0,"samples":0}
                for h in (0,1,2)} for p in ("active","random")}
    for policy in ("active","random"):
        for truth in (0,1,2):
            for _ in range(trials):
                r=run_case(rng,truth,policy,max_steps,pool_size)
                d=results[policy][truth]
                if truth==2:
                    if r["decision"]=="MODEL_INADEQUATE": d["correct"]+=1
                    elif r["decision"]=="UNRESOLVED": d["unresolved"]+=1
                    else: d["wrong"]+=1
                else:
                    if r["decision"]==("H0" if truth==0 else "H1"): d["correct"]+=1
                    elif r["decision"]=="MODEL_INADEQUATE": d["inadequate"]+=1
                    elif r["decision"]=="UNRESOLVED": d["unresolved"]+=1
                    else: d["wrong"]+=1
                d["samples"]+=r["samples"]
    summary={}
    for p in results:
        summary[p]={}
        for h,d in results[p].items():
            summary[p][f"H{h}"]={k:(v/trials) for k,v in d.items()}
    return {"seed":seed,"trials_per_condition":trials,"max_steps":max_steps,
            "pool_size":pool_size,"results":summary}


if __name__=="__main__":
    print(campaign())

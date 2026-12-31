"""Synthetic multi-mechanism campaign for Ω Observer v2.4."""
import numpy as np
from omega_geometry_observer_v2_4 import make_bank, diagnose


def generate_case(rng, truth, n_obs=40):
    n_bank=8
    bank=make_bank(rng.normal(size=(n_bank,4)),
                   [rng.uniform(.01,.04,3) for _ in range(n_bank)])
    x0=np.array([.4,-.3,.2,.5])
    x1=x0+np.array([1.,0,0,0])
    fault_id=int(rng.integers(n_bank))
    local_bias=np.array([.8,-.65,.7])
    gain=.45
    nonlinear=.8
    noise_scale=4.0
    observations=[]
    ids=[i % n_bank for i in range(n_obs)]
    for oid in ids:
        P,C=bank[oid]
        m=P@x0
        if truth=="H0": mu=m; cov=C
        elif truth=="STATE_CHANGE": mu=P@x1; cov=C
        elif truth=="LOCAL_OBSERVER_FAULT":
            mu=m+(local_bias if oid==fault_id else 0); cov=C
        elif truth=="COMMON_GAIN": mu=(1+gain)*m; cov=C
        elif truth=="NOISE_INFLATION": mu=m; cov=C*noise_scale
        elif truth=="NONLINEAR_RESPONSE": mu=m+nonlinear*(m*m); cov=C
        y=mu+rng.multivariate_normal(np.zeros(3),cov)
        observations.append((oid,P,C,y))
    return observations,x0,x1


def campaign(trials=250,seed=20270114):
    rng=np.random.default_rng(seed)
    labels=("H0","STATE_CHANGE","LOCAL_OBSERVER_FAULT",
            "COMMON_GAIN","NOISE_INFLATION","NONLINEAR_RESPONSE")
    out={label:{"correct":0,"wrong":0,"abstain":0} for label in labels}
    confusion={label:{} for label in labels}
    for truth in labels:
        for _ in range(trials):
            obs,x0,x1=generate_case(rng,truth)
            result=diagnose(obs,x0,x1,ambiguity_margin=0.5)
            pred=result["decision"]
            confusion[truth][pred]=confusion[truth].get(pred,0)+1
            if pred==truth: out[truth]["correct"]+=1
            elif pred=="INSUFFICIENT_EVIDENCE": out[truth]["abstain"]+=1
            else: out[truth]["wrong"]+=1
    return {"seed":seed,"trials_per_mechanism":trials,
            "results":{k:{a:v/trials for a,v in d.items()} for k,d in out.items()},
            "confusion":confusion}


if __name__=="__main__":
    print(campaign())

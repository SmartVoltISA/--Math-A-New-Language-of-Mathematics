#!/usr/bin/env python3
"""Ω-019: blind visible-graph recovery under latent variables and regime changes."""
import itertools, json
from pathlib import Path
import numpy as np
N,H,T=5,2,1600
NOISE,MISSING=0.02,0.05
KINDS=("stable","state","link","rule","combo")
SEEDS=range(3000,3050)
def random_truth_table(rng,k):
    while True:
        a=rng.integers(0,2,1<<k,dtype=np.int8)
        if all(any(a[m]!=a[m^(1<<b)] for m in range(1<<k) if not(m&(1<<b))) for b in range(k)): return a
def generate(seed,kind):
    rng=np.random.default_rng(seed); cp=int(rng.integers(800,1001)); parents=[]; tables=[]
    for i in range(N):
        cand=[j for j in range(N) if j!=i]; k=int(rng.integers(1,3))
        parents.append(tuple(sorted(map(int,rng.choice(cand,k,replace=False))))); tables.append(random_truth_table(rng,k))
    tables2=[t.copy() for t in tables]; hidden_links=[int(rng.integers(H)) if rng.random()<.5 else None for _ in range(N)]
    if kind in ("combo","rule"):
        changed_target=int(rng.integers(N)); tables2[changed_target]=random_truth_table(rng,len(parents[changed_target]))
        while np.array_equal(tables2[changed_target],tables[changed_target]): tables2[changed_target]=random_truth_table(rng,len(parents[changed_target]))
    else: changed_target=None
    if kind in ("combo","link"):
        linked=[i for i,v in enumerate(hidden_links) if v is not None]
        old_target=linked[0] if linked else 0; new_target=(old_target+1)%N
        new_hidden=1-(hidden_links[old_target] if hidden_links[old_target] is not None else 0)
    else: old_target=new_target=new_hidden=None
    x=rng.integers(0,2,(T,N),dtype=np.int8); h=np.zeros((T,H),dtype=np.int8)
    for t in range(1,T):
        p=.30 if kind in ("combo","state") and t>=cp else .04
        h[t]=h[t-1]^(rng.random(H)<p).astype(np.int8)
    y=np.zeros((T,N),dtype=np.int8)
    for t in range(T):
        for target,par in enumerate(parents):
            tab=tables2[target] if t>=cp and kind in ("combo","rule") and target==changed_target else tables[target]
            key=sum(int(x[t,j])<<b for b,j in enumerate(par)); value=int(tab[key]); link=hidden_links[target]
            if t>=cp and kind in ("combo","link"):
                if target==old_target: link=None
                if target==new_target: link=new_hidden
            if link is not None: value ^= int(h[t,link])
            y[t,target]=value
    y ^= (rng.random(y.shape)<NOISE).astype(np.int8)
    observed=rng.random(y.shape)>=MISSING
    return x,y,observed,parents
def fit_target(x,y,o,target,lo,hi):
    ix=np.arange(lo,hi); split=int(.65*len(ix)); tr,va=ix[:split],ix[split:]; candidates=[]
    for k in range(3):
        for par in itertools.combinations([j for j in range(N) if j!=target],k):
            kt=np.zeros(len(tr),int); kv=np.zeros(len(va),int)
            for b,j in enumerate(par): kt|=x[tr,j].astype(int)<<b; kv|=x[va,j].astype(int)<<b
            counts=np.zeros(1<<k); ones=np.zeros(1<<k)
            for key,val,ok in zip(kt,y[tr,target],o[tr,target]):
                if ok: counts[key]+=1; ones[key]+=val
            table=(ones>=counts/2).astype(np.int8); valid=o[va,target]
            acc=float(np.mean(table[kv[valid]]==y[va,target][valid])) if valid.any() else .5
            candidates.append((acc-.002*k,acc,par))
    candidates.sort(key=lambda z:z[0],reverse=True)
    return candidates[0][2],candidates[0][1]
def recover(seed,kind,lo,hi):
    x,y,o,truth=generate(seed,kind); fitted=[fit_target(x,y,o,i,lo,hi) for i in range(N)]
    return sum(fitted[i][0]==truth[i] for i in range(N))/N,float(np.mean([v[1] for v in fitted]))
def main():
    results={}
    for kind in KINDS:
        pre=[recover(s,kind,250,650) for s in SEEDS]
        post=[recover(s,kind,1100,1500) for s in SEEDS]
        results[kind]={"systems":len(SEEDS),
          "pre_change_exact_parent_set_rate":float(np.mean([v[0] for v in pre])),
          "post_change_exact_parent_set_rate":float(np.mean([v[0] for v in post])),
          "pre_change_mean_validation_accuracy":float(np.mean([v[1] for v in pre])),
          "post_change_mean_validation_accuracy":float(np.mean([v[1] for v in post]))}
    out={"experiment":"Ω-019","observed_channels":N,"latent_channels":H,"steps":T,
      "measurement_noise":NOISE,"missing_rate":MISSING,"test_seed_range":[min(SEEDS),max(SEEDS)],
      "conditions":list(KINDS),"learner":"enumerate observed parent sets of size 0..2; fit empirical Boolean truth table; choose best held-out validation score with small complexity penalty",
      "important":"Prediction accuracy is not equivalent to correct structural recovery.","results":results}
    Path("OMEGA_019_RESULTS.json").write_text(json.dumps(out,indent=2)+"\n"); print(json.dumps(out,indent=2))
if __name__=="__main__": main()

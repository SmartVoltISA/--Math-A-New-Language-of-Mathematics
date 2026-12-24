#!/usr/bin/env python3
"""Reproducible Ω–PLEC TIME / POSSIBILITY 001 experiment."""
from __future__ import annotations
import json
from collections import defaultdict
from pathlib import Path
import numpy as np
import pandas as pd

N=12
ENSEMBLES=100
HISTORIES=5000
HGRID=np.linspace(-1.0,1.0,41)
PGRID=np.linspace(-1.0,1.0,41)
OUT=Path(__file__).resolve().parent

def upd_one(s,h,a,b):
    z=s.copy()
    z[h>=a]=1
    z[h<=b]=-1
    return z

def one(seed):
    r=np.random.default_rng(seed)
    a=r.uniform(.1,1.,N)
    b=r.uniform(-1.,-.1,N)
    lengths=r.integers(2,16,size=HISTORIES)
    seq=r.choice(HGRID,size=(HISTORIES,15))
    states=-np.ones((HISTORIES,N),dtype=np.int8)
    rows=np.arange(HISTORIES)
    for t in range(15):
        active=rows[lengths>t]
        h=seq[active,t,None]
        block=states[active]
        block[h>=a]=1
        block[h<=b]=-1
        states[active]=block
    # Common final field H=0
    states[:, np.where(0.0>=a)[0]]=1
    states[:, np.where(0.0<=b)[0]]=-1
    sampled_unique=sum(len(set(map(tuple,states[states.sum(axis=1)==m].tolist())))
                       for m in np.unique(states.sum(axis=1)))

    # Exact closure from all-negative state over finite probe grid
    start=tuple([-1]*N)
    seen={start}
    frontier=[start]
    while frontier:
        st=frontier.pop()
        sv=np.asarray(st,dtype=np.int8)
        for h in PGRID:
            ns=tuple(upd_one(sv,float(h),a,b).tolist())
            if ns not in seen:
                seen.add(ns); frontier.append(ns)

    groups=defaultdict(list)
    for st in seen:
        groups[int(sum(st))].append(st)
    pair_n=div_n=0
    div_fracs=[]
    for m,sts in groups.items():
        n=len(sts)
        if n<2: continue
        total=n*(n-1)//2
        k=min(20,total)
        if total<=20:
            pairs=[(i,j) for i in range(n) for j in range(i+1,n)]
        else:
            # Sample unique unordered index pairs without constructing all combinations.
            pairset=set()
            while len(pairset)<k:
                i,j=r.choice(n,size=2,replace=False)
                pairset.add((min(int(i),int(j)),max(int(i),int(j))))
            pairs=list(pairset)
        A=np.asarray([sts[i] for i,j in pairs],dtype=np.int8)
        B=np.asarray([sts[j] for i,j in pairs],dtype=np.int8)
        diff=np.zeros(len(pairs),dtype=bool)
        for h in PGRID:
            AA=A.copy(); BB=B.copy()
            AA[:,h>=a]=1; AA[:,h<=b]=-1
            BB[:,h>=a]=1; BB[:,h<=b]=-1
            diff |= (AA.sum(axis=1)!=BB.sum(axis=1))
        frac=np.zeros(len(pairs),dtype=float)
        for h in PGRID:
            AA=A.copy(); BB=B.copy()
            AA[:,h>=a]=1; AA[:,h<=b]=-1
            BB[:,h>=a]=1; BB[:,h<=b]=-1
            frac += (AA.sum(axis=1)!=BB.sum(axis=1))
        frac/=len(PGRID)
        pair_n+=len(pairs)
        div_n+=int(diff.sum())
        div_fracs.extend(frac.tolist())

    return {
      "seed":seed,"reachable_states":len(seen),"macro_values":len(groups),
      "same_macro_pairs_tested":pair_n,"pairs_with_future_divergence":div_n,
      "mean_probe_divergence_fraction":float(np.mean(div_fracs)) if div_fracs else 0.,
      "max_states_in_macro_class":max(map(len,groups.values())),
      "sampled_history_macro_classes":int(len(np.unique(states.sum(axis=1)))),
      "sampled_unique_history_states":int(sampled_unique)
    }

def main():
    df=pd.DataFrame([one(8000+i) for i in range(ENSEMBLES)])
    df.to_csv(OUT/"omega_plec_time_possibility_001_ensemble_results.csv",index=False,float_format="%.6f")
    pairs=int(df.same_macro_pairs_tested.sum())
    divergent=int(df.pairs_with_future_divergence.sum())
    summary={
      "experiment_id":"OMEGA_PLEC_TIME_POSSIBILITY_001","status":"executed",
      "model":"discrete_rate_independent_hysteron_ensemble (Preisach-like)",
      "hysterons_per_ensemble":N,"ensemble_count":ENSEMBLES,
      "random_histories_per_ensemble":HISTORIES,
      "total_random_histories":ENSEMBLES*HISTORIES,
      "history_field_grid_points":len(HGRID),"probe_field_grid_points":len(PGRID),
      "total_same_macro_pairs_tested":pairs,"total_pairs_with_future_divergence":divergent,
      "pair_fraction_with_future_divergence":divergent/pairs if pairs else None,
      "ensembles_with_at_least_one_macro_alias":int((df.same_macro_pairs_tested>0).sum()),
      "mean_reachable_internal_states":float(df.reachable_states.mean()),
      "median_reachable_internal_states":float(df.reachable_states.median()),
      "min_reachable_internal_states":int(df.reachable_states.min()),
      "max_reachable_internal_states":int(df.reachable_states.max()),
      "mean_probe_divergence_fraction_per_pair":float(df.mean_probe_divergence_fraction.mean()),
      "mean_max_states_in_macro_class":float(df.max_states_in_macro_class.mean()),
      "interpretation":[
        "Distinct reachable internal configurations can share the same scalar macrostate.",
        "For tested same-macro pairs, a common future field probe produced different next macrostates.",
        "The complete internal hysteron state and current field determine the next state in this deterministic model; the raw path adds no further predictive information.",
        "This is evidence of coarse-observable aliasing and path dependence in the model, not a new physical law or proof of PLEC."
      ],
      "limitations":[
        "Synthetic rate-independent model, not laboratory data.",
        "Finite field grid and sampled histories.",
        "Duration-dependent kinetics and parameter drift are not tested.",
        "The full internal state may not be directly observable in a real material."
      ]
    }
    (OUT/"omega_plec_time_possibility_001_summary.json").write_text(json.dumps(summary,indent=2),encoding="utf-8")
    print(json.dumps(summary,indent=2))

if __name__=="__main__": main()

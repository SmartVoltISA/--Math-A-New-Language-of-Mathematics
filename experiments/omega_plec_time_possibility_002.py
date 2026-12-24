#!/usr/bin/env python3
"""Ω–PLEC TIME / POSSIBILITY 002: finite-rate hysteron kinetics."""
from __future__ import annotations
import json
from pathlib import Path
import numpy as np
import pandas as pd
from scipy.stats import t as tdist

N=12
ENSEMBLES=40
HISTORIES=1000
HISTORY_GRID=np.linspace(-1.0,1.0,41)
PROBE_GRID=np.linspace(-1.0,1.0,41)
DWELL_OPTIONS=np.array([0.02,0.05,0.1,0.2])
OUT=Path(__file__).resolve().parent

def one(seed):
    r=np.random.default_rng(seed)
    alpha=r.uniform(0.15,1.0,N)
    beta=r.uniform(-1.0,-0.15,N)
    tau=np.exp(r.uniform(np.log(0.02),np.log(0.25),N))
    records=[]
    for _ in range(HISTORIES):
        length=int(r.integers(3,13))
        sequence=r.choice(HISTORY_GRID,size=length)
        durations=r.choice(DWELL_OPTIONS,size=length)
        mode=np.full(N,-1,dtype=np.int8)
        x=np.full(N,-1.0,dtype=float)
        for h,dt in zip(sequence,durations):
            mode[h>=alpha]=1
            mode[h<=beta]=-1
            x=mode+(x-mode)*np.exp(-dt/tau)
        mode[0.0>=alpha]=1
        mode[0.0<=beta]=-1
        x=mode+(x-mode)*np.exp(-0.05/tau)
        key=int(np.round(float(x.sum())/0.1))
        records.append((key,mode.copy(),x.copy()))
    bins={}
    for key,mode,x in records:
        bins.setdefault(key,[]).append((mode,x))
    tested=divergent_pairs=0
    probe_fraction_sum=gap_sum=0.0
    for states in bins.values():
        count=len(states)
        if count<2:
            continue
        total=count*(count-1)//2
        if total<=20:
            pairs=[(i,j) for i in range(count) for j in range(i+1,count)]
        else:
            pairset=set()
            while len(pairset)<20:
                i,j=r.choice(count,size=2,replace=False)
                pairset.add((min(int(i),int(j)),max(int(i),int(j))))
            pairs=list(pairset)
        A_mode=np.asarray([states[i][0] for i,j in pairs],dtype=np.int8)
        B_mode=np.asarray([states[j][0] for i,j in pairs],dtype=np.int8)
        A_x=np.asarray([states[i][1] for i,j in pairs],dtype=float)
        B_x=np.asarray([states[j][1] for i,j in pairs],dtype=float)
        frac=np.zeros(len(pairs),dtype=float)
        gap=np.zeros(len(pairs),dtype=float)
        for h in PROBE_GRID:
            am=A_mode.copy()
            bm=B_mode.copy()
            am[:,h>=alpha]=1
            am[:,h<=beta]=-1
            bm[:,h>=alpha]=1
            bm[:,h<=beta]=-1
            ax=am+(A_x-am)*np.exp(-0.05/tau)
            bx=bm+(B_x-bm)*np.exp(-0.05/tau)
            difference=np.abs(ax.sum(axis=1)-bx.sum(axis=1))
            frac += difference>1e-3
            gap += difference
        frac/=len(PROBE_GRID)
        gap/=len(PROBE_GRID)
        tested+=len(pairs)
        divergent_pairs+=int(np.sum(frac>0))
        probe_fraction_sum+=float(frac.sum())
        gap_sum+=float(gap.sum())
    path=np.linspace(-1.0,1.0,21)
    trajectories={}
    for dt in (0.01,0.2):
        mode=np.full(N,-1,dtype=np.int8)
        x=np.full(N,-1.0,dtype=float)
        trace=[]
        for h in path:
            mode[h>=alpha]=1
            mode[h<=beta]=-1
            x=mode+(x-mode)*np.exp(-dt/tau)
            trace.append(float(x.sum()))
        trajectories[str(dt)]=trace
    relay=np.full(N,-1,dtype=np.int8)
    for h in path:
        relay[h>=alpha]=1
        relay[h<=beta]=-1
    relay_final=float(relay.sum())
    return {
      "seed":seed,"histories":HISTORIES,"macro_bins":len(bins),
      "same_macro_bin_pairs":tested,
      "pairs_with_any_future_response_difference":divergent_pairs,
      "pair_fraction_with_any_future_difference":divergent_pairs/tested if tested else 0.0,
      "mean_probe_divergence_fraction":probe_fraction_sum/tested if tested else 0.0,
      "mean_future_abs_macro_gap":gap_sum/tested if tested else 0.0,
      "fast_final_M":trajectories["0.01"][-1],
      "slow_final_M":trajectories["0.2"][-1],
      "kinetic_rate_final_abs_difference":abs(trajectories["0.01"][-1]-trajectories["0.2"][-1]),
      "ideal_relay_final_M":relay_final,
      "ideal_relay_rate_difference":0.0
    }

def mean_ci(values):
    x=np.asarray(values,dtype=float)
    n=len(x)
    mean=float(x.mean())
    se=float(x.std(ddof=1)/np.sqrt(n))
    q=float(tdist.ppf(0.975,n-1))
    return {"mean":mean,"ci95_low":mean-q*se,"ci95_high":mean+q*se,"sd":float(x.std(ddof=1))}

def main():
    df=pd.DataFrame([one(91000+i) for i in range(ENSEMBLES)])
    df.to_csv(OUT/"omega_plec_time_possibility_002_ensemble_results.csv",index=False,float_format="%.6f")
    summary={
      "experiment_id":"OMEGA_PLEC_TIME_POSSIBILITY_002",
      "status":"executed",
      "model":"finite-rate Preisach-like hysterons with exponential relaxation",
      "hysterons_per_ensemble":N,
      "ensemble_count":ENSEMBLES,
      "random_histories_per_ensemble":HISTORIES,
      "total_random_histories":ENSEMBLES*HISTORIES,
      "thresholds":{"alpha":"independent U(0.15,1.0)","beta":"independent U(-1.0,-0.15)"},
      "relaxation_time_tau":"log-uniform U(0.02,0.25) seconds",
      "history_dwell_options_seconds":DWELL_OPTIONS.tolist(),
      "final_history_field":0.0,
      "final_history_dwell_seconds":0.05,
      "macro_observation_bin_width":0.1,
      "future_probe_grid_points":len(PROBE_GRID),
      "same_macro_bin_pairs_tested":int(df.same_macro_bin_pairs.sum()),
      "pairs_with_any_future_response_difference":int(df.pairs_with_any_future_response_difference.sum()),
      "pair_fraction_with_any_future_difference":mean_ci(df.pair_fraction_with_any_future_difference),
      "mean_probe_divergence_fraction":mean_ci(df.mean_probe_divergence_fraction),
      "mean_future_abs_macro_gap":mean_ci(df.mean_future_abs_macro_gap),
      "kinetic_rate_final_abs_difference":mean_ci(df.kinetic_rate_final_abs_difference),
      "ideal_relay_rate_difference":0.0,
      "interpretation":[
        "Different internal mode/relaxation configurations within the same 0.1-wide macro-observation bin often have different responses to identical future field probes.",
        "For the same initial state and monotone field path, finite-rate kinetics produce different final states at dwell times 0.01 s and 0.2 s.",
        "The ideal rate-independent relay control is duration-independent for the same monotone path.",
        "This supports separate roles for path-dependent internal state and duration-dependent kinetics in this synthetic model; it does not establish PLEC as a new physical law."
      ],
      "limitations":[
        "Synthetic kinetic hysteron model, not laboratory measurements or material-calibrated parameters.",
        "Macrostate equality is operationalized as the same 0.1-wide measurement bin, not exact equality of continuous M.",
        "The full internal mode and continuous relaxation vector is sufficient for deterministic prediction in this model.",
        "No adaptive threshold drift or learned relational state is tested."
      ]
    }
    (OUT/"omega_plec_time_possibility_002_summary.json").write_text(json.dumps(summary,indent=2),encoding="utf-8")
    print(json.dumps(summary,indent=2))

if __name__=="__main__":
    main()

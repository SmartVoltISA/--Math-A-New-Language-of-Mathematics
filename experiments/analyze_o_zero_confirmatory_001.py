#!/usr/bin/env python3
"""Seed-level paired analysis for Ω-0 Confirmatory Protocol 001."""
import argparse,csv,json
from collections import defaultdict
import numpy as np

ARMS=("B_degree_random","C_boundary","D_shuffled","E_measured_unused")

def sign_flip_p(x,rng,draws=100000):
    x=np.asarray(x,float); obs=abs(x.mean()); n=len(x)
    signs=rng.choice((-1.,1.),size=(draws,n))
    vals=np.abs((signs*x).mean(axis=1))
    return float((1+np.count_nonzero(vals>=obs))/(draws+1))

def boot_ci(x,rng,draws=20000):
    x=np.asarray(x,float); n=len(x)
    samples=x[rng.integers(0,n,size=(draws,n))].mean(axis=1)
    return [float(np.quantile(samples,.025)),float(np.quantile(samples,.975))]

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("csv_path")
    ap.add_argument("--out",default="omega_boundary_confirmatory_analysis.json")
    ap.add_argument("--seed",type=int,default=20261203)
    a=ap.parse_args()
    by=defaultdict(dict)
    with open(a.csv_path,newline="",encoding="utf-8") as f:
        for r in csv.DictReader(f):
            by[int(r["seed"])].setdefault(int(r["block"]),{})[r["condition"]]=r
    eligible=[]; low=[]
    for seed,blocks in by.items():
        informative=[]
        for block,arms in blocks.items():
            if all(name in arms and int(arms[name]["matched_successful_swaps"])>0 for name in ARMS):
                informative.append(arms)
        if len(informative)<10:
            low.append({"seed":seed,"informative_blocks":len(informative)})
            continue
        means={}
        for name in ARMS:
            means[name]=float(np.mean([float(b[name]["partition_ari_start_end"]) for b in informative]))
        eligible.append({"seed":seed,"blocks":len(informative),**means})
    if len(eligible)<2:
        raise SystemExit("Insufficient eligible seeds for paired analysis; no inferential test run.")
    rng=np.random.default_rng(a.seed)
    d_cd=np.array([r["C_boundary"]-r["D_shuffled"] for r in eligible])
    d_ce=np.array([r["C_boundary"]-r["E_measured_unused"] for r in eligible])
    p1=sign_flip_p(d_cd,rng); p2=sign_flip_p(d_ce,rng)
    # Holm adjustment for the two preregistered primary contrasts.
    ordered=sorted([(p1,"C_vs_D"),(p2,"C_vs_E")])
    adjusted={}
    running=0.
    for rank,(p,name) in enumerate(ordered):
        running=max(running,min(1.,p*(2-rank)))
        adjusted[name]=running
    out={
      "status":"ANALYSIS_ONLY_NOT_AUTOMATICALLY_A_CONFIRMATORY_PASS",
      "eligible_seed_count":len(eligible),"low_information_seed_count":len(low),
      "eligible_seed_details":eligible,"low_information_seeds":low,
      "contrasts":{
        "C_vs_D":{"mean_paired_difference":float(d_cd.mean()),"ci95_bootstrap":boot_ci(d_cd,rng),"paired_sign_flip_p":p1,"holm_adjusted_p":adjusted["C_vs_D"]},
        "C_vs_E":{"mean_paired_difference":float(d_ce.mean()),"ci95_bootstrap":boot_ci(d_ce,rng),"paired_sign_flip_p":p2,"holm_adjusted_p":adjusted["C_vs_E"]}
      },
      "bootstrap_draws":20000,"sign_flip_draws":100000,
      "interpretation":"Positive differences favor C on partition persistence. Evaluate fragmentation, density cells and all preregistered falsification gates before any scientific conclusion."
    }
    with open(a.out,"w",encoding="utf-8") as f: json.dump(out,f,indent=2)
    print(json.dumps({k:v for k,v in out.items() if k not in ("eligible_seed_details","low_information_seeds")},indent=2))

if __name__=="__main__": main()

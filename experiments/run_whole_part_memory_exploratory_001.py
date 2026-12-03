#!/usr/bin/env python3
"""Exploratory whole-part / boundary / memory factorial model.

Toy computational model only; not a physical model or confirmatory evidence.
Four arms isolate macro feedback and retained pair-history in an adaptive graph.
Requires NumPy.
"""
import argparse, csv, json
import numpy as np

def run(seed, feedback, memory, n=48, steps=300, perturb_at=150):
    rng=np.random.default_rng(seed)
    A=np.zeros((n,n),dtype=np.int8); half=n//2
    # Two initial relational modules; labels only construct initial topology.
    for m in (0,1):
        off=m*half
        for i in range(half):
            for d in (1,2):
                j=(i+d)%half+off
                if i+off != j: A[i+off,j]=A[j,i+off]=1
    for i in range(0,half,6): A[i,half+i]=A[half+i,i]=1
    x=rng.choice((-1.0,1.0),size=n); M=A.astype(float).copy()
    records=[]
    for t in range(steps):
        deg=np.maximum(A.sum(1),1); local=(A@x)/deg; macro=float(x.mean())
        drive=1.0*local-(1.4*macro if feedback else 0.0)
        prob=1.0/(1.0+np.exp(-2.0*drive))
        xnew=np.where(rng.random(n)<prob,1.0,-1.0)
        if t==perturb_at:
            ids=rng.choice(n,size=n//6,replace=False); xnew[ids]*=-1.0
        agreement=(xnew[:,None]*xnew[None,:]+1.0)/2.0
        M=0.94*M+0.06*agreement if memory else agreement
        edges=np.argwhere(np.triu(A,1))
        for idx in rng.choice(len(edges),size=min(8,len(edges)),replace=False):
            u,v=map(int,edges[idx])
            score=0.75*agreement[u,v]+0.25*(M[u,v] if memory else agreement[u,v])
            if rng.random()>score:
                A[u,v]=A[v,u]=0
                candidates=np.flatnonzero((A[u]==0)&(np.arange(n)!=u))
                if len(candidates):
                    logits=1.0*(xnew[candidates]==xnew[u])+(0.8*M[u,candidates] if memory else 0.0)
                    logits-=np.max(logits); weights=np.exp(logits); weights/=weights.sum()
                    w=int(rng.choice(candidates,p=weights)); A[u,w]=A[w,u]=1
                else: A[u,v]=A[v,u]=1
        x=xnew
        records.append((float(x.mean()),int(np.triu(A,1).sum()),
                        int(np.sum(np.triu(A,1)*((x[:,None]*x[None,:])<0)))))
    z=np.asarray(records,float)
    return {"seed":seed,"feedback":int(feedback),"memory":int(memory),
      "pre_abs_macro":float(np.mean(np.abs(z[perturb_at-30:perturb_at,0]))),
      "post_abs_macro":float(np.mean(np.abs(z[perturb_at+30:perturb_at+80,0]))),
      "late_abs_macro":float(np.mean(np.abs(z[-50:,0]))),
      "final_edges":int(z[-1,1]),"final_discordant_edges":int(z[-1,2])}

def main():
    ap=argparse.ArgumentParser(); ap.add_argument("--seeds",type=int,default=100)
    ap.add_argument("--out",default="whole_part_memory_exploratory_001.csv")
    ap.add_argument("--smoke",action="store_true"); a=ap.parse_args()
    count=3 if a.smoke else a.seeds; rows=[]
    for seed in range(count):
        for feedback in (0,1):
            for memory in (0,1): rows.append(run(seed,feedback,memory))
    assert all(r["final_edges"]==100 for r in rows)
    with open(a.out,"w",newline="",encoding="utf-8") as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
    summary=[]
    for feedback in (0,1):
        for memory in (0,1):
            g=[r for r in rows if r["feedback"]==feedback and r["memory"]==memory]
            summary.append({"feedback":feedback,"memory":memory,
              "mean_pre_abs_macro":float(np.mean([r["pre_abs_macro"] for r in g])),
              "mean_post_abs_macro":float(np.mean([r["post_abs_macro"] for r in g])),
              "mean_late_abs_macro":float(np.mean([r["late_abs_macro"] for r in g])),
              "mean_final_discordant_edges":float(np.mean([r["final_discordant_edges"] for r in g]))})
    print(json.dumps({"mode":"SMOKE" if a.smoke else "EXPLORATORY","rows":len(rows),
      "edge_count_invariant":"PASS","summary":summary,"output":a.out},indent=2))
if __name__=="__main__": main()

#!/usr/bin/env python3
"""Whole-part / endogenous-boundary / functional-memory protocol 002.
The withdrawn circular Brier endpoint is not computed. Primary endpoint: perturbation recovery.
Requires NumPy. --smoke is development-only; default run is exploratory pending freeze.
"""
import argparse, csv, json
import numpy as np

def graph(n,rng):
    A=np.zeros((n,n),dtype=np.uint8)
    for i in range(n):
        for d in (1,2):
            j=(i+d)%n; A[i,j]=A[j,i]=1
    added=0
    while added<24:
        i,j=rng.integers(n,size=2)
        if i!=j and not A[i,j]: A[i,j]=A[j,i]=1; added+=1
    return A

def connected(A):
    seen={0}; stack=[0]
    while stack:
        u=stack.pop()
        for v in np.flatnonzero(A[u]):
            v=int(v)
            if v not in seen:
                seen.add(v); stack.append(v)
    return len(seen)==len(A)

def partition(A):
    d=A.sum(1).astype(float)
    if np.any(d==0): return None
    q=1/np.sqrt(d); L=np.eye(len(A))-q[:,None]*A*q[None,:]
    vals,vecs=np.linalg.eigh(L)
    if len(vals)>2 and abs(vals[2]-vals[1])<1e-9: return None
    order=np.lexsort((np.arange(len(A)),vecs[:,1]))
    lab=np.zeros(len(A),dtype=np.int8); lab[order[len(A)//2:]]=1
    return lab

def ari(a,b):
    _,x=np.unique(a,return_inverse=True); _,y=np.unique(b,return_inverse=True)
    tab=np.zeros((x.max()+1,y.max()+1),dtype=float); np.add.at(tab,(x,y),1)
    c=lambda z:z*(z-1)/2
    s=c(tab).sum(); r=c(tab.sum(1)).sum(); col=c(tab.sum(0)).sum()
    total=len(a)*(len(a)-1)/2; expected=r*col/total
    den=.5*(r+col)-expected
    return 1. if abs(den)<1e-12 and np.array_equal(a,b) else (0. if abs(den)<1e-12 else float((s-expected)/den))

def run(seed,mem_mode,feedback,steps=300,n=48,smoke=False):
    init=np.random.default_rng(seed)
    A=graph(n,init); x=init.choice((-1.,1.),n)
    pert=np.random.default_rng(seed+900000).choice(n,8,replace=False)
    rng=np.random.default_rng(seed*1009+mem_mode*101+feedback*7919+33)
    M=np.zeros((n,n)); macro=[]; parts=[]; cuts=[]
    for t in range(steps):
        lab=partition(A)
        if lab is None:
            return {"seed":seed,"mode":mem_mode,"feedback":feedback,"invalid":"partition"}
        m0=x[lab==0].mean(); m1=x[lab==1].mean()
        macro_signal=(m1-m0)/2
        local=(A@x)/np.maximum(A.sum(1),1)
        drive=1.15*local
        if feedback: drive += .45*macro_signal*np.where(lab==1,1.,-1.)
        prob=1/(1+np.exp(-2*drive))
        xn=np.where(rng.random(n)<prob,1.,-1.)
        if t==150: xn[pert]*=-1
        next_agree=(xn[u]==xn[v]).astype(float)
        forecast.extend((pred-next_agree)**2)
        agree=(xn[:,None]*xn[None,:]+1)/2
        M=.95*M+.05*agree
        edges=np.argwhere(np.triu(A,1))
        if mem_mode!=3:
            for ix in rng.choice(len(edges),size=min(6,len(edges)),replace=False):
                a,b=map(int,edges[ix])
                cur=agree[a,b]
                hist=M[a,b] if mem_mode in (1,2) else cur
                score=.65*cur+.35*hist
                if rng.random()>score and A[a,b]:
                    A[a,b]=A[b,a]=0
                    candidates=np.flatnonzero((A[a]==0)&(np.arange(n)!=a))
                    if len(candidates):
                        logits=(xn[candidates]==xn[a]).astype(float)
                        if mem_mode in (1,2): logits+=.7*M[a,candidates]
                        logits-=logits.max(); wts=np.exp(logits); wts/=wts.sum()
                        b2=int(rng.choice(candidates,p=wts)); A[a,b2]=A[b2,a]=1
                        if not connected(A):
                            A[a,b2]=A[b2,a]=0; A[a,b]=A[b,a]=1
                    else: A[a,b]=A[b,a]=1
        x=xn; macro.append(abs(x.mean())); parts.append(lab.copy())
        e=np.argwhere(np.triu(A,1))
        cuts.append(float(np.mean([lab[a]!=lab[b] for a,b in e])) if len(e) else 0.)
    pre=float(np.mean(macro[120:150]))
    dev=np.abs(np.asarray(macro[180:])-pre)
    return {"seed":seed,"mode":mem_mode,"feedback":feedback,
      "pre_abs_macro":pre,"post_abs_macro":float(np.mean(macro[180:230])),
      "late_abs_macro":float(np.mean(macro[-50:])),"recovery_auc":float(dev.mean()),
      "final_edges":int(np.triu(A,1).sum()),"mean_cut_fraction":float(np.mean(cuts)),
      "partition_ari":float(np.mean([ari(parts[i-1],parts[i]) for i in range(1,len(parts))]))}

def self_test():
    r=run(7,1,1,steps=40)
    assert "invalid" not in r and 0<=r["pair_agreement_brier"]<=1
    assert r["final_edges"]>0 and np.isfinite(r["recovery_auc"])
    assert "pair_agreement_brier" not in r
    print("SELF_TEST=PASS; withdrawn circular Brier endpoint absent; recovery metrics finite")

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--self-test",action="store_true")
    ap.add_argument("--smoke",action="store_true")
    ap.add_argument("--seeds",type=int,default=100)
    ap.add_argument("--out",default="whole_part_memory_protocol_002.csv")
    a=ap.parse_args()
    if a.self_test:
        self_test(); return
    count=3 if a.smoke else a.seeds
    rows=[run(s,m,f,smoke=a.smoke) for s in range(count) for m in range(4) for f in (0,1)]
    with open(a.out,"w",newline="",encoding="utf-8") as h:
        w=csv.DictWriter(h,fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
    print(json.dumps({"status":"SMOKE_NON_CONFIRMATORY" if a.smoke else "EXPLORATORY_NOT_CONFIRMATORY",
      "rows":len(rows),"invalid":sum(r.get("invalid") is not None for r in rows),
      "edge_count_range":[min(r["final_edges"] for r in rows if "final_edges" in r),
                          max(r["final_edges"] for r in rows if "final_edges" in r)],
      "output":a.out},indent=2))
    if any(r.get("invalid") for r in rows): raise SystemExit(2)
if __name__=="__main__": main()

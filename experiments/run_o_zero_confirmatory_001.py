#!/usr/bin/env python3
"""Ω-0 Confirmatory Protocol 001 runner. NumPy required; A-E only.
F (state-homophily) is deferred to a separately specified secondary protocol.
"""
import argparse, csv, json
import numpy as np

NAMES = ("A_static", "B_degree_random", "C_boundary", "D_shuffled", "E_measured_unused")

def components(A):
    seen=set(); sizes=[]
    for s in range(len(A)):
        if s in seen: continue
        stack=[s]; seen.add(s); size=0
        while stack:
            u=stack.pop(); size+=1
            for v in np.flatnonzero(A[u]):
                v=int(v)
                if v not in seen: seen.add(v); stack.append(v)
        sizes.append(size)
    return sizes

def make_graph(n,k,rng):
    p=k/(n-1)
    for _ in range(1000):
        U=np.triu(rng.random((n,n))<p,1); A=(U|U.T).astype(np.uint8)
        if len(components(A))==1: return A
    raise RuntimeError("connected ER graph generation failed")

def partition(A,tol=1e-9):
    d=A.sum(1).astype(float)
    if np.any(d==0): return None,"isolated_vertex"
    q=1/np.sqrt(d); L=np.eye(len(A))-q[:,None]*A*q[None,:]
    vals,vecs=np.linalg.eigh(L)
    if len(vals)>2 and abs(vals[2]-vals[1])<=tol*max(1.,abs(vals[2])):
        return None,"degenerate_fiedler_eigenspace"
    order=np.lexsort((np.arange(len(A)),vecs[:,1]))
    lab=np.zeros(len(A),dtype=np.int8); lab[order[len(A)//2:]]=1
    return lab,None

def ari(a,b):
    _,x=np.unique(a,return_inverse=True); _,y=np.unique(b,return_inverse=True)
    tab=np.zeros((x.max()+1,y.max()+1),dtype=np.int64); np.add.at(tab,(x,y),1)
    c2=lambda z:z*(z-1)/2
    s=float(c2(tab).sum()); r=float(c2(tab.sum(1)).sum()); c=float(c2(tab.sum(0)).sum())
    t=len(a)*(len(a)-1)/2; e=r*c/t if t else 0.; den=.5*(r+c)-e
    return 1. if abs(den)<1e-14 and np.array_equal(a,b) else (0. if abs(den)<1e-14 else (s-e)/den)

def edge_list(A):
    return [(int(i),int(j)) for i,j in zip(*np.where(np.triu(A,1)))]

def proposals(A,rng,mode,labels,cap=10,limit=5000):
    W=A.copy(); ops=[]
    for _ in range(limit):
        if len(ops)>=cap: break
        if mode in ("boundary","shuffled"):
            cut=[(int(i),int(j)) for i,j in zip(*np.where(np.triu(W,1))) if labels[i]!=labels[j]]
            if len(cut)<2: break
            ix=rng.integers(0,len(cut),2)
            if ix[0]==ix[1]: continue
            (a,b),(c,d)=cut[int(ix[0])],cut[int(ix[1])]
            if labels[a]==1: a,b=b,a
            if labels[c]==1: c,d=d,c
            if len({a,b,c,d})<4: continue
            new=((a,c),(b,d))
        else:
            es=edge_list(W)
            if len(es)<2: break
            ix=rng.integers(0,len(es),2)
            if ix[0]==ix[1]: continue
            (a,b),(c,d)=es[int(ix[0])],es[int(ix[1])]
            if len({a,b,c,d})<4: continue
            new=(((a,d),(c,b)) if rng.integers(2)==0 else ((a,c),(b,d)))
        (x,y),(z,w)=new
        if W[x,y] or W[z,w]: continue
        W[a,b]=W[b,a]=0; W[c,d]=W[d,c]=0
        W[x,y]=W[y,x]=1; W[z,w]=W[w,z]=1
        ops.append(((a,b),(c,d),new))
    return ops

def replay(A,ops,count):
    W=A.copy()
    for (a,b),(c,d),((x,y),(z,w)) in ops[:count]:
        if not W[a,b] or not W[c,d] or W[x,y] or W[z,w]:
            raise AssertionError("invalid replay sequence")
        W[a,b]=W[b,a]=0; W[c,d]=W[d,c]=0
        W[x,y]=W[y,x]=1; W[z,w]=W[w,z]=1
    return W

def shuffled(n,size,rng):
    lab=np.zeros(n,dtype=np.int8); lab[rng.permutation(n)[:size]]=1
    return lab

def run_seed(seed,n,k,blocks,attempt_limit,cap):
    A0=make_graph(n,k,np.random.default_rng(seed)); deg0=A0.sum(0).copy()
    p,e=partition(A0)
    if e: return [],{"seed":seed,"invalid":"initial_"+e}
    rngs={name:np.random.default_rng(seed*1009+i*7919+17) for i,name in enumerate(NAMES)}
    states={name:A0.copy() for name in NAMES}; rows=[]
    for block in range(1,blocks+1):
        starts={name:partition(A) for name,A in states.items()}
        if any(err for _,err in starts.values()):
            return rows,{"seed":seed,"invalid":f"block_{block}_partition"}
        props={}
        for name in NAMES[1:]:
            lab=starts[name][0]
            if name=="C_boundary": mode,target="boundary",lab
            elif name=="D_shuffled": mode,target="shuffled",shuffled(n,int(lab.sum()),rngs[name])
            else: mode,target="random",None
            props[name]=proposals(states[name],rngs[name],mode,target,cap,attempt_limit)
        matched=min(len(v) for v in props.values())
        for name in NAMES:
            before=states[name]
            after=before.copy() if name=="A_static" else replay(before,props[name],matched)
            if int(np.triu(after,1).sum())!=int(np.triu(before,1).sum()): raise AssertionError("edge count")
            if not np.array_equal(after.sum(0),before.sum(0)): raise AssertionError("degree sequence")
            end,e=partition(after)
            if e: return rows,{"seed":seed,"invalid":f"block_{block}_{name}_{e}"}
            frozen=starts[name][0]; comps=components(after); m=int(np.triu(after,1).sum())
            cut=sum(int(after[i,j]) for i in range(n) for j in range(i+1,n) if frozen[i]!=frozen[j])
            lam=np.linalg.eigvalsh(np.eye(n)-(1/np.sqrt(after.sum(1).astype(float)))[:,None]*after*(1/np.sqrt(after.sum(1).astype(float)))[None,:])[1]
            rows.append({"seed":seed,"n":n,"target_mean_degree":k,"block":block,"condition":name,
              "proposal_attempt_limit":attempt_limit,"candidate_successes":0 if name=="A_static" else len(props[name]),
              "matched_successful_swaps":0 if name=="A_static" else matched,"edge_count":m,
              "degree_sequence_preserved":bool(np.array_equal(after.sum(0),deg0)),
              "component_count":len(comps),"largest_component_fraction":max(comps)/n,
              "cycle_rank":m-n+len(comps),"frozen_cut_fraction":cut/m if m else 0.,
              "partition_ari_start_end":ari(frozen,end),"fiedler_lambda2":float(lam)})
            states[name]=after
    return rows,None

def self_test():
    rng=np.random.default_rng(12345); A=make_graph(40,8,rng); p,e=partition(A)
    assert e is None and set(np.unique(p))=={0,1}
    deg=A.sum(0).copy(); m=int(np.triu(A,1).sum())
    ops=proposals(A,np.random.default_rng(7),"random",None,10,5000); B=replay(A,ops,len(ops))
    assert int(np.triu(B,1).sum())==m and np.array_equal(B.sum(0),deg)
    cut=lambda G:int(sum(G[i,j] for i in range(len(G)) for j in range(i+1,len(G)) if p[i]!=p[j]))
    ops=proposals(A,np.random.default_rng(8),"boundary",p,10,5000); C=replay(A,ops,len(ops))
    assert cut(C)<=cut(A) and np.array_equal(C.sum(0),deg)
    assert ari(p,p)==1.
    print("SELF_TEST=PASS; partition, edge-count, degree-sequence, frozen-cut invariants=PASS")

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--self-test",action="store_true")
    ap.add_argument("--smoke",action="store_true",help="non-confirmatory small test only")
    ap.add_argument("--out",default="omega_boundary_confirmatory_raw.csv")
    a=ap.parse_args()
    if a.self_test: self_test(); return
    if a.smoke:
        configs=[(32,6,5,range(3))]
        cap,limit=10,5000
    else:
        configs=[(128,8,20,range(20261203,20261303)),(128,16,20,range(20261203,20261303)),
                 (256,8,20,range(20261203,20261303)),(256,16,20,range(20261203,20261303))]
        cap,limit=10,5000
    rows=[]; invalid=[]
    for n,k,blocks,seeds in configs:
        for seed in seeds:
            r,bad=run_seed(seed,n,k,blocks,limit,cap); rows.extend(r)
            if bad: invalid.append(bad)
    if rows:
        with open(a.out,"w",newline="",encoding="utf-8") as f:
            w=csv.DictWriter(f,fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
    print(json.dumps({"mode":"SMOKE_NON_CONFIRMATORY" if a.smoke else "CONFIRMATORY",
      "rows":len(rows),"invalid_runs":len(invalid),"invalid_examples":invalid[:5],
      "output":a.out,"conditions":NAMES},indent=2))
    if invalid: raise SystemExit(2)

if __name__=="__main__": main()

#!/usr/bin/env python3
"""OMEGA-037: adaptive-scale memory assembly; deterministic synthetic experiment."""
import random, math, json, statistics
from collections import Counter
N=12
EDGES=[(i,j) for i in range(N) for j in range(i+1,N)]
SEEDS=400
COVERAGE=.35
NOISE=.02
def same(i,j): return i//4==j//4
def templates(r):
    pref=[r.choice([-1,1]) for _ in range(3)]
    A={}; B={}
    for e in EDGES:
        if same(*e):
            pa,pb=(.78,.22) if pref[e[0]//4]>0 else (.22,.78)
        else: pa=pb=.18
        A[e]=int(r.random()<pa); B[e]=int(r.random()<pb)
    return A,B
def target_graph(A,B,mode,r):
    if mode=="whole":
        s=r.choice([A,B]); return {e:int(s[e]^(r.random()<NOISE)) for e in EDGES}
    if mode=="module":
        choice=[r.choice([A,B]) for _ in range(3)]
        return {e:int((choice[e[0]//4] if same(*e) else r.choice([A,B]))[e]^(r.random()<NOISE)) for e in EDGES}
    if mode=="edge":
        return {e:int(r.choice([A,B])[e]^(r.random()<NOISE)) for e in EDGES}
    order=[0,1,2]; r.shuffle(order); src={order[0]:A,order[1]:B}; out={}
    for e in EDGES:
        s=src.get(e[0]//4,r.choice([A,B])); out[e]=int(s[e]^(r.random()<NOISE))
    return out
def acc(p,t,es): return sum((p[e]>=.5)==bool(t[e]) for e in es)/len(es)
def ll(p,t,es):
    return -sum(math.log(max(1e-6,min(1-1e-6,p[e] if t[e] else 1-p[e]))) for e in es)/len(es)
def infer(A,B):
    sig=[]
    for i in range(N):
        sig.append([A[(min(i,j),max(i,j))]-B[(min(i,j),max(i,j))] for j in range(N) if j!=i])
    def d(a,b): return sum((x-y)**2 for x,y in zip(a,b))/len(a)
    best=None
    for k in range(2,6):
        centers=[sig[(i*N)//k] for i in range(k)]
        for _ in range(12):
            labels=[min(range(k),key=lambda c:d(sig[i],centers[c])) for i in range(N)]
            centers=[[sum(sig[i][z] for i in range(N) if labels[i]==c)/labels.count(c) for z in range(N-1)] if labels.count(c) else centers[c] for c in range(k)]
        within=sum(d(sig[i],centers[labels[i]]) for i in range(N))
        between=sum(min(d(sig[i],centers[c]) for c in range(k) if c!=labels[i]) for i in range(N))
        score=between/(within+.05)-.035*k
        if best is None or score>best[0]: best=(score,labels)
    return best[1]
def run(seed,mode):
    r=random.Random(seed*1009+sum(map(ord,mode))); A,B=templates(r); T=target_graph(A,B,mode,r)
    es=EDGES[:]; r.shuffle(es); obs=es[:int(len(es)*COVERAGE)]
    nv=max(1,int(len(obs)*.25)); val=obs[:nv]; train=obs[nv:]; test=es[len(obs):]
    sa=sum(A[e]==T[e] for e in train); sb=sum(B[e]==T[e] for e in train); glob=A if sa>=sb else B
    basep=(sum(T[e] for e in train)+1)/(len(train)+2); base={e:basep for e in EDGES}
    whole={e:.98*glob[e]+.01 for e in EDGES}
    edge={}
    for e in EDGES:
        if e in train: v=T[e]
        else:
            ctx=[x for x in train if e[0] in x or e[1] in x]
            ca=sum(A[x]==T[x] for x in ctx); cb=sum(B[x]==T[x] for x in ctx)
            v=(A if ca>=cb else B)[e]
        edge[e]=.98*v+.01
    labels=infer(A,B); groups={}
    for e in train: groups.setdefault(tuple(sorted((labels[e[0]],labels[e[1]]))),[]).append(e)
    cluster={}
    for e in EDGES:
        xs=groups.get(tuple(sorted((labels[e[0]],labels[e[1]]))),[])
        src=(A if sum(A[x]==T[x] for x in xs)>=sum(B[x]==T[x] for x in xs) else B) if len(xs)>=2 else glob
        cluster[e]=.98*(T[e] if e in train else src[e])+.01
    cand={"whole":whole,"edge":edge,"discovered_cluster":cluster}
    selected=min(cand,key=lambda m:ll(cand[m],T,val)); preds={"baseline":base,**cand,"adaptive":cand[selected]}
    bv=list(B.values()); r.shuffle(bv); Bs=dict(zip(EDGES,bv))
    csrc=A if sum(A[e]==T[e] for e in train)>=sum(Bs[e]==T[e] for e in train) else Bs
    preds["negative_control_shuffled_B"]={e:.98*csrc[e]+.01 for e in EDGES}
    metrics={m:{"test_accuracy":acc(p,T,test),"test_logloss":ll(p,T,test)} for m,p in preds.items()}
    tp=fp=fn=0
    for i,j in EDGES:
        truth=same(i,j); guess=labels[i]==labels[j]
        if truth and guess: tp+=1
        elif guess: fp+=1
        elif truth: fn+=1
    f1=2*tp/(2*tp+fp+fn) if 2*tp+fp+fn else 0
    return metrics,selected,f1
def main():
    modes=["whole","module","edge","mixed"]; agg={m:{} for m in modes}; choices={m:Counter() for m in modes}; f=[]
    for mode in modes:
        for s in range(SEEDS):
            metrics,sel,f1=run(s+1,mode); choices[mode][sel]+=1; f.append(f1)
            for method,v in metrics.items(): agg[mode].setdefault(method,[]).append(v)
    out={"experiment":"OMEGA-037","seeds_per_regime":SEEDS,"total_runs":SEEDS*len(modes),"regimes":modes,"coverage":COVERAGE,"noise":NOISE,"validation_fraction_of_observed":.25,
      "results":{m:{k:{"test_accuracy":round(statistics.mean(x["test_accuracy"] for x in vals),5),"test_logloss":round(statistics.mean(x["test_logloss"] for x in vals),5)} for k,vals in methods.items()} for m,methods in agg.items()},
      "adaptive_scale_selection":{m:dict(c) for m,c in choices.items()},"partition_pairwise_f1_mean":round(statistics.mean(f),5)}
    print(json.dumps(out,indent=2,sort_keys=True))
if __name__=="__main__": main()

#!/usr/bin/env python3
"""OMEGA-038: coverage/noise/topology stress test for adaptive memory assembly."""
import random, itertools, statistics, collections, json, time

N=15
EDGES=[(i,j) for i in range(N) for j in range(i+1,N)]
SEEDS=20
COVS=[.10,.20,.35,.50,.70]
NOISES=[.02,.10]
TOPOLOGIES=["disjoint","hierarchical","overlap"]
REGIMES=["whole","module","edge","mixed"]

def groups_for(top):
    if top=="disjoint":
        return [set(range(0,5)),set(range(5,10)),set(range(10,15))]
    if top=="hierarchical":
        return [set(range(0,4)),set(range(4,8)),set(range(8,12)),set(range(12,15)),
                set(range(0,8)),set(range(8,15)),set(range(15))]
    return [set(range(0,8)),set(range(4,12)),set(range(8,15))]

def make_templates(r,groups):
    A={}; B={}
    signs=[r.choice([-1,1]) for _ in groups]
    for e in EDGES:
        ks=[k for k,g in enumerate(groups) if e[0] in g and e[1] in g]
        if ks:
            k=min(ks,key=lambda z:len(groups[z]))
            pa=.72 if signs[k]>0 else .28
            pb=1-pa
        else: pa=pb=.15
        A[e]=int(r.random()<pa); B[e]=int(r.random()<pb)
    return A,B

def make_target(r,A,B,groups,regime,noise):
    if regime=="whole":
        src=r.choice([A,B]); T={e:src[e] for e in EDGES}
    elif regime=="edge":
        T={e:r.choice([A,B])[e] for e in EDGES}
    else:
        pick=[r.choice([A,B]) for _ in groups]; T={}
        for e in EDGES:
            ks=[k for k,g in enumerate(groups) if e[0] in g and e[1] in g]
            k=min(ks,key=lambda z:len(groups[z])) if ks else None
            if regime=="module":
                src=pick[k] if k is not None else r.choice([A,B])
            else:
                src=pick[k] if k is not None and r.random()<.7 else r.choice([A,B])
            T[e]=src[e]
    return {e:int(v ^ (r.random()<noise)) for e,v in T.items()}

def infer_labels(A,B):
    sig=[[A[e]-B[e] for e in EDGES if i in e] for i in range(N)]
    def d(x,y): return sum((a-b)**2 for a,b in zip(x,y))
    k=3; centers=[sig[(i*N)//k][:] for i in range(k)]; labels=[0]*N
    for _ in range(5):
        labels=[min(range(k),key=lambda c:d(sig[i],centers[c])) for i in range(N)]
        for c in range(k):
            inds=[i for i in range(N) if labels[i]==c]
            if inds: centers[c]=[sum(sig[i][z] for i in inds)/len(inds) for z in range(len(sig[0]))]
    return labels

def run(seed,top,reg,cov,noise):
    r=random.Random(seed*1000003+sum(map(ord,top+reg))+int(cov*1000)+int(noise*10000))
    groups=groups_for(top); A,B=make_templates(r,groups); T=make_target(r,A,B,groups,reg,noise)
    order=EDGES[:]; r.shuffle(order); obs=order[:max(6,int(len(order)*cov))]
    r.shuffle(obs); nv=max(2,int(len(obs)*.25)); val=obs[:nv]; train=obs[nv:]
    obs_set=set(obs); test=[e for e in EDGES if e not in obs_set]
    glob=A if sum(A[e]==T[e] for e in train)>=sum(B[e]==T[e] for e in train) else B
    local={}
    for e in EDGES:
        ctx=[x for x in train if e[0] in x or e[1] in x]
        aa=sum(A[x]==T[x] for x in ctx); bb=sum(B[x]==T[x] for x in ctx)
        src=(A if aa>=bb else B) if ctx else glob
        local[e]=src[e]
    labels=infer_labels(A,B); cluster={}
    for e in EDGES:
        pair=tuple(sorted((labels[e[0]],labels[e[1]])))
        ctx=[x for x in train if tuple(sorted((labels[x[0]],labels[x[1]])))==pair]
        aa=sum(A[x]==T[x] for x in ctx); bb=sum(B[x]==T[x] for x in ctx)
        src=(A if aa>=bb else B) if len(ctx)>=2 else glob
        cluster[e]=src[e]
    preds={"whole":glob,"local":local,"cluster":cluster}
    selected=max(preds,key=lambda m:sum(preds[m][e]==T[e] for e in val))
    preds["adaptive"]=preds[selected]
    acc={m:sum(p[e]==T[e] for e in test)/len(test) for m,p in preds.items()}
    tp=fp=fn=0
    for i,j in itertools.combinations(range(N),2):
        truth=any(i in g and j in g for g in groups); guess=labels[i]==labels[j]
        if truth and guess: tp+=1
        elif guess: fp+=1
        elif truth: fn+=1
    f1=2*tp/(2*tp+fp+fn) if 2*tp+fp+fn else 0
    return acc,selected,f1

def main():
    t0=time.time(); agg=collections.defaultdict(list); choices=collections.defaultdict(collections.Counter)
    f1s=collections.defaultdict(list); runs=0
    for top in TOPOLOGIES:
      for reg in REGIMES:
       for cov in COVS:
        for noise in NOISES:
         key=(top,reg,cov,noise)
         for s in range(SEEDS):
          a,sel,f=run(s+1,top,reg,cov,noise); runs+=1
          for m,v in a.items(): agg[key+(m,)].append(v)
          choices[key][sel]+=1; f1s[key].append(f)
    summary={}
    for top in TOPOLOGIES:
     for reg in REGIMES:
      vals={}
      for m in ["whole","local","cluster","adaptive"]:
       xs=[v for cov in COVS for noise in NOISES for v in agg[(top,reg,cov,noise,m)]]
       vals[m]=round(statistics.mean(xs),4)
      fs=[v for cov in COVS for noise in NOISES for v in f1s[(top,reg,cov,noise)]]
      summary[top+"/"+reg]={"accuracy":vals,"mean_partition_f1":round(statistics.mean(fs),4)}
    coverage={}
    for cov in COVS:
     for noise in NOISES:
      coverage[str(cov)+"|"+str(noise)]={}
      for m in ["whole","local","cluster","adaptive"]:
       xs=[v for top in TOPOLOGIES for reg in REGIMES for v in agg[(top,reg,cov,noise,m)]]
       coverage[str(cov)+"|"+str(noise)][m]=round(statistics.mean(xs),4)
    out={"experiment":"OMEGA-038","runs":runs,"seeds_per_cell":SEEDS,"cells":len(TOPOLOGIES)*len(REGIMES)*len(COVS)*len(NOISES),
         "topologies":TOPOLOGIES,"target_regimes":REGIMES,"coverages":COVS,"noise_levels":NOISES,
         "elapsed_seconds":round(time.time()-t0,2),"summary":summary,"coverage_summary":coverage}
    print(json.dumps(out,indent=2,sort_keys=True))
if __name__=="__main__": main()

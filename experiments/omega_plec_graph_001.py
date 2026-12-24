#!/usr/bin/env python3
"""Exploratory Ω × PLEC Graph 001 pilot; standard library only.
Finite toy model, not a physical simulation or a fully specified Ω_0 operator.
"""
import argparse,csv,json,math,random,statistics
from collections import defaultdict

ARMS=("null","boundary","memory4","feedback","matched_random_boundary","matched_random_memory4","matched_random_feedback")
METRICS=("mean_occupancy","mean_lcc_fraction","final_occupancy","final_lcc_fraction","total_births")

def make_graph(n,k,rng):
    p=k/(n-1); adj=[set() for _ in range(n)]
    for i in range(n):
        for j in range(i+1,n):
            if rng.random()<p: adj[i].add(j); adj[j].add(i)
    for i in range(n):
        if not adj[i]:
            j=rng.randrange(n-1); j += (j>=i); adj[i].add(j); adj[j].add(i)
    return adj

def largest_zero_component(adj,s):
    seen=set(); best=0
    for i,x in enumerate(s):
        if x==0 and i not in seen:
            todo=[i]; seen.add(i); size=0
            while todo:
                u=todo.pop(); size+=1
                for v in adj[u]:
                    if s[v]==0 and v not in seen: seen.add(v); todo.append(v)
            best=max(best,size)
    return best

def boundary(adj,s,i):
    vals=[s[j] for j in adj[i] if s[j]!=0]
    return bool(vals) and 1 in vals and -1 in vals and abs(sum(vals))/len(vals)<=.34

def simulate(adj,initial,seed,ttl=1,feedback=0,steps=60,schedule=None):
    rng=random.Random(seed); s=initial[:]; rem=[0]*len(s)
    occ=[]; lcc=[]; births=[]; total=0
    for t in range(steps):
        for i,x in enumerate(s):
            if x==0:
                rem[i]-=1
                if rem[i]<=0:
                    vals=[s[j] for j in adj[i] if s[j]!=0]; z=sum(vals)
                    s[i]=1 if z>0 else (-1 if z<0 else rng.choice((-1,1)))
        candidates=[i for i,x in enumerate(s) if x!=0]
        if schedule is None:
            born=[]
            for i in candidates:
                if boundary(adj,s,i):
                    z=sum(s[j]==0 for j in adj[i])
                    if rng.random()<min(.95,.35*(1+feedback*z)): born.append(i)
        else:
            count=schedule[t] if t<len(schedule) else 0
            born=rng.sample(candidates,min(count,len(candidates))) if count else []
        for i in born: s[i]=0; rem[i]=ttl
        births.append(len(born)); total+=len(born)
        occ.append(sum(x==0 for x in s)/len(s))
        lcc.append(largest_zero_component(adj,s)/len(s))
    return {"mean_occupancy":statistics.mean(occ),"mean_lcc_fraction":statistics.mean(lcc),
            "final_occupancy":occ[-1],"final_lcc_fraction":lcc[-1],
            "total_births":total,"schedule":births}

def run():
    rows=[]
    for n in (64,128):
        for seed in range(100):
            adj=make_graph(n,6,random.Random(100000+n*1000+seed))
            ir=random.Random(200000+n*1000+seed)
            initial=[1 if ir.random()<.5 else -1 for _ in range(n)]
            base=300000+n*1000+seed
            b=simulate(adj,initial,base+2)
            m=simulate(adj,initial,base+3,ttl=4)
            f=simulate(adj,initial,base+4,feedback=.75)
            z=simulate(adj,initial,base+1,schedule=[0]*60)
            rb=simulate(adj,initial,base+5,schedule=b["schedule"])
            rm=simulate(adj,initial,base+6,ttl=4,schedule=m["schedule"])
            rf=simulate(adj,initial,base+7,schedule=f["schedule"])
            for arm,r in zip(ARMS,(z,b,m,f,rb,rm,rf)):
                rows.append({"n":n,"seed":seed,"arm":arm,**{k:r[k] for k in METRICS}})
    return rows

def summarize(rows):
    ix={(r["n"],r["seed"],r["arm"]):r for r in rows}
    means={}
    for n in (64,128):
        means[str(n)]={}
        for arm in ARMS:
            subset=[r for r in rows if r["n"]==n and r["arm"]==arm]
            means[str(n)][arm]={m:round(statistics.mean(r[m] for r in subset),6) for m in METRICS}
    paired={}
    for n in (64,128):
        for arm,ctrl in (("boundary","matched_random_boundary"),("memory4","matched_random_memory4"),("feedback","matched_random_feedback")):
            for metric in ("mean_lcc_fraction","final_lcc_fraction"):
                d=[ix[(n,s,arm)][metric]-ix[(n,s,ctrl)][metric] for s in range(100)]
                mean=statistics.mean(d); se=statistics.stdev(d)/math.sqrt(len(d))
                paired[f"n{n}_{arm}_{metric}"]=[round(mean,6),round(mean-1.96*se,6),round(mean+1.96*se,6)]
    return {"design":{"nodes":[64,128],"seeds_per_size":100,"steps":60,"target_mean_degree":6,
                      "arms":list(ARMS),"arm_runs":len(rows),"status":"exploratory pilot; not preregistered"},
            "mean_metrics":means,"paired_difference_mean_and_approx_95ci_vs_arm_matched_random":paired}

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--csv",default="omega_plec_graph_001_raw.csv")
    p.add_argument("--summary",default="omega_plec_graph_001_summary.json")
    a=p.parse_args(); rows=run()
    with open(a.csv,"w",newline="",encoding="utf-8") as f:
        w=csv.DictWriter(f,fieldnames=["n","seed","arm",*METRICS]); w.writeheader(); w.writerows(rows)
    result=summarize(rows)
    with open(a.summary,"w",encoding="utf-8") as f: json.dump(result,f,ensure_ascii=False,indent=2)
    print(json.dumps(result,ensure_ascii=False,indent=2))

if __name__=="__main__": main()

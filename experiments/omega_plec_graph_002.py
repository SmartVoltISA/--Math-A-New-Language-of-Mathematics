#!/usr/bin/env python3
"""OMEGA x PLEC Graph 002 exploratory factorial experiment.

No seeded boundary: | is born only when a node's non-| neighborhood contains
both + and - and has normalized sign imbalance <= threshold.
Matched-random control receives exactly the same per-step number of births
and TTL as the endogenous arm, but birth locations are sampled uniformly.
"""
import argparse, csv, json, math, random, hashlib
import numpy as np
import networkx as nx

TOPOLOGIES=("er","small_world","modular")
SIZES=(64,128,256)
TTLS=(1,2,4,8)
MODES=("sync","async")
SEEDS=10
STEPS=24
FREEZE_STEPS=8
BIRTH_PROB=0.35
IMBALANCE_THRESHOLD=0.25
BASE_DEGREE=6

def stable_seed(*parts):
    raw="|".join(map(str,parts)).encode()
    return int.from_bytes(hashlib.sha256(raw).digest()[:4],"big")

def make_graph(n,topology,seed):
    r=random.Random(seed)
    if topology=="er":
        g=nx.gnp_random_graph(n,BASE_DEGREE/(n-1),seed=seed)
    elif topology=="small_world":
        g=nx.watts_strogatz_graph(n,6,0.12,seed=seed)
    else:
        m=4
        groups=[list(range(i*n//m,(i+1)*n//m)) for i in range(m)]
        g=nx.Graph(); g.add_nodes_from(range(n))
        for group in groups:
            for i in group:
                for j in group:
                    if i<j and r.random()<(BASE_DEGREE*0.9666667)/(len(group)-1):
                        g.add_edge(i,j)
        for a in range(m):
            for b in range(a+1,m):
                for _ in range(max(1,n//64)):
                    g.add_edge(r.choice(groups[a]),r.choice(groups[b]))
    for v in list(g.nodes):
        if g.degree(v)==0:
            g.add_edge(v,r.choice([u for u in range(n) if u!=v]))
    return [np.array(sorted(g.neighbors(i)),dtype=np.int32) for i in range(n)]

def largest_component_fraction(state,adj):
    active=set(np.flatnonzero(state==0).tolist())
    if not active: return 0.0
    best=0
    while active:
        root=active.pop(); stack=[root]; size=1
        while stack:
            v=stack.pop()
            for u in adj[v]:
                ui=int(u)
                if ui in active:
                    active.remove(ui); stack.append(ui); size+=1
        best=max(best,size)
    return best/len(state)

def conflict_candidates(state,adj):
    out=[]
    for v,neigh in enumerate(adj):
        if state[v]==0 or len(neigh)==0: continue
        plus=minus=0
        for u in neigh:
            value=int(state[int(u)])
            if value==1: plus+=1
            elif value==-1: minus+=1
        total=plus+minus
        if plus>0 and minus>0 and total>0 and abs(plus-minus)/total<=IMBALANCE_THRESHOLD:
            out.append(v)
    return out

def step_update(state,ttl_left,adj,mode,birth_nodes,ttl,rng,allow_birth=True):
    n=len(state); birth_set=set(birth_nodes) if allow_birth else set(); born=0
    if mode=="sync":
        old_state=state.copy(); old_ttl=ttl_left.copy()
        next_state=old_state.copy(); next_ttl=old_ttl.copy()
        for v in range(n):
            if old_state[v]==0:
                next_ttl[v]-=1
                if next_ttl[v]<=0:
                    plus=minus=0
                    for u in adj[v]:
                        value=int(old_state[int(u)])
                        if value==1: plus+=1
                        elif value==-1: minus+=1
                    if plus>minus: next_state[v]=1
                    elif minus>plus: next_state[v]=-1
                    else: next_state[v]=rng.choice((-1,1))
                    next_ttl[v]=0
            elif v in birth_set:
                next_state[v]=0; next_ttl[v]=ttl; born+=1
        state[:]=next_state; ttl_left[:]=next_ttl
    else:
        order=list(range(n)); rng.shuffle(order)
        for v in order:
            if state[v]==0:
                ttl_left[v]-=1
                if ttl_left[v]<=0:
                    plus=minus=0
                    for u in adj[v]:
                        value=int(state[int(u)])
                        if value==1: plus+=1
                        elif value==-1: minus+=1
                    if plus>minus: state[v]=1
                    elif minus>plus: state[v]=-1
                    else: state[v]=rng.choice((-1,1))
                    ttl_left[v]=0
            elif v in birth_set:
                state[v]=0; ttl_left[v]=ttl; born+=1
    return born

def simulate_pair(adj,initial,ttl,mode,seed):
    rng=random.Random(stable_seed(seed,"endo"))
    state=initial.copy(); ttl_left=np.zeros(len(state),dtype=np.int32)
    schedule=[]; lcc=[]; occ=[]; births=0
    for step in range(STEPS):
        chosen=[v for v in conflict_candidates(state,adj) if rng.random()<BIRTH_PROB]
        schedule.append(len(chosen))
        births+=step_update(state,ttl_left,adj,mode,chosen,ttl,rng)
        if step%4==3 or step==STEPS-1:
            lcc.append(largest_component_fraction(state,adj))
        occ.append(float(np.mean(state==0)))
    e={"mean_lcc":float(np.mean(lcc)),"final_lcc":float(lcc[-1]),
       "mean_occupancy":float(np.mean(occ)),"births":int(births)}
    freeze=[]
    for _ in range(FREEZE_STEPS):
        step_update(state,ttl_left,adj,mode,[],ttl,rng,allow_birth=False)
        freeze.append(largest_component_fraction(state,adj))
    e["post_freeze_lcc"]=freeze[-1]; e["freeze_mean_lcc"]=float(np.mean(freeze))

    rr=random.Random(stable_seed(seed,"matched"))
    rs=initial.copy(); rttl=np.zeros(len(rs),dtype=np.int32)
    rlcc=[]; rocc=[]; rbirths=0
    for step,count in enumerate(schedule):
        eligible=[i for i in range(len(rs)) if rs[i]!=0]
        rr.shuffle(eligible); chosen=eligible[:min(count,len(eligible))]
        rbirths+=step_update(rs,rttl,adj,mode,chosen,ttl,rr)
        if step%4==3 or step==STEPS-1:
            rlcc.append(largest_component_fraction(rs,adj))
        rocc.append(float(np.mean(rs==0)))
    r={"mean_lcc":float(np.mean(rlcc)),"final_lcc":float(rlcc[-1]),
       "mean_occupancy":float(np.mean(rocc)),"births":int(rbirths)}
    freeze=[]
    for _ in range(FREEZE_STEPS):
        step_update(rs,rttl,adj,mode,[],ttl,rr,allow_birth=False)
        freeze.append(largest_component_fraction(rs,adj))
    r["post_freeze_lcc"]=freeze[-1]; r["freeze_mean_lcc"]=float(np.mean(freeze))
    return e,r

def run(out_csv,out_summary,seeds=SEEDS):
    rows=[]
    for topology in TOPOLOGIES:
      for n in SIZES:
       for ttl in TTLS:
        for mode in MODES:
         for rep in range(seeds):
          seed=stable_seed("graph002",topology,n,ttl,mode,rep)
          adj=make_graph(n,topology,stable_seed(seed,"graph"))
          irng=np.random.default_rng(stable_seed(seed,"initial"))
          initial=irng.choice(np.array([-1,1],dtype=np.int8),size=n)
          e,r=simulate_pair(adj,initial,ttl,mode,seed)
          for arm,metrics in (("endogenous",e),("matched_random",r)):
           rows.append({"topology":topology,"n":n,"ttl":ttl,"mode":mode,
                        "replicate":rep,"seed":seed,"arm":arm,**metrics})
    fields=list(rows[0])
    with open(out_csv,"w",newline="") as f:
        w=csv.DictWriter(f,fieldnames=fields); w.writeheader(); w.writerows(rows)
    groups={}; keys=("topology","n","ttl","mode")
    for row in rows:
        key=tuple(row[k] for k in keys)
        groups.setdefault(key,{"endogenous":[],"matched_random":[]})[row["arm"]].append(row)
    summary=[]
    for key,arms in groups.items():
        e=arms["endogenous"]; r=arms["matched_random"]; item=dict(zip(keys,key))
        for metric in ("mean_lcc","final_lcc","post_freeze_lcc","freeze_mean_lcc","mean_occupancy","births"):
            diffs=[a[metric]-b[metric] for a,b in zip(e,r)]
            mean=float(np.mean(diffs)); sd=float(np.std(diffs,ddof=1)); se=sd/math.sqrt(len(diffs))
            item[metric+"_endo_mean"]=float(np.mean([x[metric] for x in e]))
            item[metric+"_random_mean"]=float(np.mean([x[metric] for x in r]))
            item[metric+"_paired_diff"]=mean
            item[metric+"_ci95_low"]=mean-1.96*se
            item[metric+"_ci95_high"]=mean+1.96*se
        summary.append(item)
    payload={"experiment":"OMEGA x PLEC Graph 002","status":"exploratory_pilot",
      "seed_count_per_cell":seeds,"cell_count":len(groups),"arm_runs":len(rows),
      "paired_seed_design":True,"topologies":list(TOPOLOGIES),"sizes":list(SIZES),
      "ttls":list(TTLS),"update_modes":list(MODES),"steps":STEPS,"freeze_steps":FREEZE_STEPS,
      "birth_rule":{"both_signs_required":True,"normalized_imbalance_max":IMBALANCE_THRESHOLD,
                    "birth_probability":BIRTH_PROB},
      "control":"matched random placement with exact endogenous per-step birth counts and same TTL",
      "summary":summary}
    with open(out_summary,"w") as f: json.dump(payload,f,indent=2)
    return payload

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--csv",default="omega_plec_graph_002_raw.csv")
    p.add_argument("--summary",default="omega_plec_graph_002_summary.json")
    p.add_argument("--seeds",type=int,default=SEEDS)
    a=p.parse_args(); result=run(a.csv,a.summary,a.seeds)
    print(json.dumps({k:v for k,v in result.items() if k!="summary"},indent=2))

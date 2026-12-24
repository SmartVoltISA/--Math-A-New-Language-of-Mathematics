#!/usr/bin/env python3
"""OMEGA PLEC Graph 007 reproducible runner. Dependencies: networkx, numpy, pandas, scipy."""
import argparse, json, random
import numpy as np
import pandas as pd
import networkx as nx
from scipy import stats

TOPOS=("ER","SW","MOD")
SIZES=(64,128)
NSEEDS=100
ARMS=("STATIC","LOCAL_ADAPTIVE","SHUFFLED_ADAPTIVE")
TRAIN=40
PROBE=40
WASHOUT=15
TTL=3
PB=.28
INC=.20
DECAY=.98
GAMMA=.9

def g007_graph(kind,n,seed):
    if kind=="ER":
        G=nx.gnp_random_graph(n,6/(n-1),seed=seed)
    elif kind=="SW":
        G=nx.watts_strogatz_graph(n,6,.15,seed=seed)
    else:
        b=n//4
        pout=.015
        pin=(6-pout*(n-b))/(b-1)
        sizes=[b]*4
        probs=[[pin if i==j else pout for j in range(4)] for i in range(4)]
        G=nx.stochastic_block_model(sizes,probs,seed=seed)
    comps=[list(c) for c in nx.connected_components(G)]
    if len(comps)>1:
        rr=random.Random(seed+991)
        for a,b in zip(comps[:-1],comps[1:]):
            G.add_edge(rr.choice(a),rr.choice(b))
    return G

def g007_candidates(G,s):
    out=[]
    for i,x in enumerate(s):
        if x==0: continue
        vals=[s[j] for j in G.neighbors(i) if s[j]!=0]
        if vals and 1 in vals and -1 in vals and abs(sum(vals))/len(vals)<=.5:
            out.append(i)
    return out

def g007_recover(G,s,r,rng):
    ns=s.copy(); nr=r.copy()
    for i,x in enumerate(s):
        if x==0:
            nr[i]-=1
            if nr[i]<=0:
                vals=[s[j] for j in G.neighbors(i) if s[j]!=0]
                z=sum(vals)
                ns[i]=1 if z>0 else (-1 if z<0 else rng.choice((-1,1)))
                nr[i]=0
    return ns,nr

def g007_schedule(G,initial,seed):
    rng=random.Random(seed)
    s=initial.copy(); r=[0]*len(s); schedule=[]
    for _ in range(TRAIN):
        s,r=g007_recover(G,s,r,rng)
        born=[i for i in g007_candidates(G,s) if rng.random()<PB]
        for i in born:
            s[i]=0; r[i]=TTL
        schedule.append(born)
    return schedule

def g007_train_weights(G,schedule,edges):
    w={e:1.0 for e in edges}
    counts=[]
    for born in schedule:
        upd={tuple(sorted((i,j))) for i in born for j in G.neighbors(i)}
        counts.append(len(upd))
        for e in upd: w[e]+=INC
    return w,counts

def g007_step(G,s,r,w,rng,edges,mode=None,forced=None,decay=False):
    s,r=g007_recover(G,s,r,rng)
    born=[]
    for i in g007_candidates(G,s):
        vals=[w[tuple(sorted((i,j)))] for j in G.neighbors(i)]
        mem=max(0.0,sum(vals)/len(vals)-1.0) if vals else 0.0
        p=min(.8,PB*(1+GAMMA*min(2.0,mem)))
        if rng.random()<p: born.append(i)
    for i in born:
        s[i]=0; r[i]=TTL
    if decay:
        for e in w: w[e]=1.0+(w[e]-1.0)*DECAY
    upd=set()
    if mode=="LOCAL":
        upd={tuple(sorted((i,j))) for i in born for j in G.neighbors(i)}
    elif mode=="RANDOM" and forced:
        upd=set(rng.sample(edges,min(forced,len(edges))))
    for e in upd: w[e]+=INC
    zeros=[i for i,x in enumerate(s) if x==0]
    lcc=max((len(c) for c in nx.connected_components(G.subgraph(zeros))),default=0)/len(s)
    return s,r,len(born),lcc,len(upd)

def g007_run_arm(G,arm,seed,initial,trained,edges,local_counts=None):
    rng=random.Random(seed)
    w={e:1.0 for e in edges} if arm=="STATIC" else trained.copy()
    if arm=="SHUFFLED_ADAPTIVE":
        vals=list(w.values())
        random.Random(seed+700001).shuffle(vals)
        w=dict(zip(edges,vals))
    s=initial.copy(); r=[0]*len(s)
    out={}; all_updates=[]
    for phase in (1,2):
        lvals=[]; ovals=[]; births=0
        for t in range(PROBE):
            mode=None; forced=None; decay=False
            if arm=="LOCAL_ADAPTIVE":
                mode="LOCAL"; decay=True
            elif arm=="SHUFFLED_ADAPTIVE":
                mode="RANDOM"; decay=True
                forced=local_counts[(phase-1)*PROBE+t]
            s,r,b,l,u=g007_step(G,s,r,w,rng,edges,mode,forced,decay)
            lvals.append(l); ovals.append(sum(x==0 for x in s)/len(s))
            births+=b; all_updates.append(u)
        out[f"phase{phase}_mean_lcc"]=float(np.mean(lvals))
        out[f"phase{phase}_final_lcc"]=float(lvals[-1])
        out[f"phase{phase}_births"]=births
        out[f"phase{phase}_mean_occupancy"]=float(np.mean(ovals))
        if phase==1:
            for _ in range(WASHOUT):
                s,r=g007_recover(G,s,r,rng)
                if arm in ("LOCAL_ADAPTIVE","SHUFFLED_ADAPTIVE"):
                    for e in w: w[e]=1.0+(w[e]-1.0)*DECAY
            s=[1 if rng.random()<.5 else -1 for _ in s]
            r=[0]*len(s)
    out["probe_adaptive_updates"]=sum(all_updates)
    out["edge_memory_excess"]=float(np.mean([x-1.0 for x in w.values()])) if w else 0.0
    return out,all_updates

def g007_run_seed(kind,n,seed):
    code={"ER":1,"SW":2,"MOD":3}[kind]
    G=g007_graph(kind,n,seed*100000+code)
    edges=[tuple(sorted(e)) for e in G.edges()]
    ir=random.Random(2000000+seed+n*100+code*1000000)
    init=[1 if ir.random()<.5 else -1 for _ in range(n)]
    sched=g007_schedule(G,init,3000000+seed+n*100+code*1000000)
    trained,train_counts=g007_train_weights(G,sched,edges)
    loc,loc_counts=g007_run_arm(G,"LOCAL_ADAPTIVE",4000000+seed+n*100+code*1000000,init,trained,edges)
    shuf,shuf_counts=g007_run_arm(G,"SHUFFLED_ADAPTIVE",5000000+seed+n*100+code*1000000,init,trained,edges,loc_counts)
    if loc_counts != shuf_counts:
        raise RuntimeError("Per-step adaptive update budgets are not matched")
    stat,_=g007_run_arm(G,"STATIC",6000000+seed+n*100+code*1000000,init,trained,edges)
    base={"topology":kind,"n":n,"seed":seed,"mean_degree":2*G.number_of_edges()/n,
          "training_births":sum(map(len,sched)),"training_edge_updates":sum(train_counts)}
    return [{**base,"arm":"STATIC",**stat},
            {**base,"arm":"LOCAL_ADAPTIVE",**loc},
            {**base,"arm":"SHUFFLED_ADAPTIVE",**shuf}]

def paired_stats(df,a,b,metric,filt=None):
    x=df[df.arm==a][["topology","n","seed",metric]]
    y=df[df.arm==b][["topology","n","seed",metric]]
    if filt:
        for k,v in filt.items():
            x=x[x[k]==v]; y=y[y[k]==v]
    m=x.merge(y,on=["topology","n","seed"],suffixes=("_a","_b"))
    d=(m[metric+"_a"]-m[metric+"_b"]).to_numpy()
    rng=np.random.default_rng(78123)
    B=20000
    boot=np.mean(rng.choice(d,size=(B,len(d)),replace=True),axis=1)
    signs=rng.choice(np.array([-1.,1.]),size=(100000,len(d)))
    perm=np.mean(signs*d,axis=1)
    p=(np.sum(np.abs(perm)>=abs(np.mean(d)))+1)/(len(perm)+1)
    tcrit=stats.t.ppf(.975,len(d)-1)
    se=np.std(d,ddof=1)/np.sqrt(len(d))
    return {"n_pairs":len(d),"mean_difference":float(np.mean(d)),
            "t_ci95":[float(np.mean(d)-tcrit*se),float(np.mean(d)+tcrit*se)],
            "bootstrap_percentile_ci95":[float(np.quantile(boot,.025)),float(np.quantile(boot,.975))],
            "sign_flip_p_two_sided":float(p),
            "positive":int((d>0).sum()),"negative":int((d<0).sum()),"ties":int((d==0).sum())},d

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--csv",default="omega_plec_graph_007_raw.csv")
    ap.add_argument("--summary",default="omega_plec_graph_007_summary.json")
    args=ap.parse_args()
    rows=[]
    for topo in TOPOS:
        for n in SIZES:
            for seed in range(NSEEDS):
                rows.extend(g007_run_seed(topo,n,seed))
    df=pd.DataFrame(rows)
    if len(df)!=1800: raise RuntimeError(f"Expected 1800 rows, got {len(df)}")
    piv=df.pivot_table(index=["topology","n","seed"],columns="arm",values="training_edge_updates")
    if not (piv.nunique(axis=1)==1).all(): raise RuntimeError("Training edge update budgets mismatch")
    connected=0
    for topo in TOPOS:
        for n in SIZES:
            for seed in range(NSEEDS):
                code={"ER":1,"SW":2,"MOD":3}[topo]
                G=g007_graph(topo,n,seed*100000+code)
                connected += int(nx.is_connected(G))
    if connected!=600: raise RuntimeError(f"Only {connected}/600 graphs connected")
    primary,_=paired_stats(df,"LOCAL_ADAPTIVE","SHUFFLED_ADAPTIVE","phase2_mean_lcc")
    final,_=paired_stats(df,"LOCAL_ADAPTIVE","SHUFFLED_ADAPTIVE","phase2_final_lcc")
    births,_=paired_stats(df,"LOCAL_ADAPTIVE","SHUFFLED_ADAPTIVE","phase2_births")
    occupancy,_=paired_stats(df,"LOCAL_ADAPTIVE","SHUFFLED_ADAPTIVE","phase2_mean_occupancy")
    local_static,_=paired_stats(df,"LOCAL_ADAPTIVE","STATIC","phase2_mean_lcc")
    shuffled_static,_=paired_stats(df,"SHUFFLED_ADAPTIVE","STATIC","phase2_mean_lcc")
    subgroups={}
    for topo in TOPOS:
        for n in SIZES:
            z,_=paired_stats(df,"LOCAL_ADAPTIVE","SHUFFLED_ADAPTIVE","phase2_mean_lcc",{"topology":topo,"n":n})
            subgroups[f"{topo}_{n}"]=z
    means=df.groupby("arm")[["phase1_mean_lcc","phase2_mean_lcc","phase2_final_lcc","phase2_births","phase2_mean_occupancy","edge_memory_excess"]].mean().to_dict(orient="index")
    degree={f"{t}_{n}":float(df[(df.topology==t)&(df.n==n)].mean_degree.mean()) for t in TOPOS for n in SIZES}
    val={"rows":len(df),"expected_rows":1800,"connected_graphs":connected,
         "training_edge_update_budgets_equal":True,"adaptive_update_budgets_equal_per_step":True,
         "mean_degree_by_topology_size":degree,
         "max_mean_degree_deviation_from_6":max(abs(v-6) for v in degree.values())}
    val["all_checks_pass"]=val["rows"]==1800 and connected==600 and val["training_edge_update_budgets_equal"] and val["adaptive_update_budgets_equal_per_step"] and val["max_mean_degree_deviation_from_6"]<.15
    summary={"experiment":"OMEGA_PLEC_GRAPH_007",
      "status":"completed high-replication exploratory/confirmatory-style simulation; primary contrast fixed before run in this session, not independently preregistered",
      "design":{"topologies":list(TOPOS),"sizes":list(SIZES),"seeds_per_topology_size":NSEEDS,"base_graphs":600,
        "arms":list(ARMS),"arm_runs":len(df),"training_steps":TRAIN,"probe_steps_per_phase":PROBE,
        "washout_steps":WASHOUT,"ttl":TTL,"base_birth_probability":PB,"edge_reinforcement_increment":INC,
        "decay_factor":DECAY,"feedback_gamma":GAMMA,
        "primary_endpoint":"phase-2 time-averaged largest connected component fraction",
        "primary_contrast":"LOCAL_ADAPTIVE minus SHUFFLED_ADAPTIVE"},
      "validation":val,"primary_comparison":primary,
      "secondary_comparisons":{"phase2_final_lcc":final,"phase2_births":births,"phase2_mean_occupancy":occupancy},
      "controls":{"LOCAL_ADAPTIVE_minus_STATIC":local_static,"SHUFFLED_ADAPTIVE_minus_STATIC":shuffled_static},
      "arm_means":means,"topology_size_subgroups":subgroups}
    df.to_csv(args.csv,index=False)
    with open(args.summary,"w",encoding="utf-8") as f: json.dump(summary,f,ensure_ascii=False,indent=2)
    print(json.dumps({"validation":val,"primary_comparison":primary,"secondary_final":final},ensure_ascii=False,indent=2))
    if not val["all_checks_pass"]: raise SystemExit("Validation failed")
if __name__=="__main__": main()

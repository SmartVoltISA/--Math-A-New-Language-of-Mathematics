#!/usr/bin/env python3
"""Ω×PLEC Graph 003 finite toy experiment; standard library only."""
import random, statistics, json, csv
NODES=(64,128); TOPOS=("ER","WS","MOD"); SEEDS=60
def add(g,u,v):
    if u==v or v in g[u]: return False
    g[u].add(v); g[v].add(u); return True
def rem(g,u,v):
    if v not in g[u]: return False
    g[u].remove(v); g[v].remove(u); return True
def graph(n,seed,topo):
    r=random.Random(seed); g=[set() for _ in range(n)]
    if topo=="ER":
        for u in range(n):
            for v in range(u+1,n):
                if r.random()<6/(n-1): add(g,u,v)
    elif topo=="WS":
        for u in range(n):
            for d in range(1,4): add(g,u,(u+d)%n)
        for u in range(n):
            for d in range(1,4):
                v=(u+d)%n
                if v in g[u] and r.random()<.12:
                    c=[x for x in range(n) if x!=u and x not in g[u]]
                    if c: rem(g,u,v); add(g,u,r.choice(c))
    else:
        m=n//4; pout=.04; pin=(6-(n-m)*pout)/(m-1)
        for u in range(n):
            for v in range(u+1,n):
                if r.random()<(pin if u//m==v//m else pout): add(g,u,v)
    return g
def lcc(g,s):
    seen=set(); best=0
    for i,x in enumerate(s):
        if x==0 and i not in seen:
            q=[i]; seen.add(i); z=0
            while q:
                u=q.pop(); z+=1
                for v in g[u]:
                    if s[v]==0 and v not in seen: seen.add(v); q.append(v)
            best=max(best,z)
    return best/len(s)
def eligible(g,s):
    out=[]
    for i,x in enumerate(s):
        if x==0: continue
        a=[s[j] for j in g[i] if s[j]!=0]
        if a and 1 in a and -1 in a and abs(sum(a))/len(a)<=.34: out.append(i)
    return out
def local_edit(g,active,r):
    n=len(g); count=0; r.shuffle(active)
    for u in active[:max(1,n//16)]:
        nb=list(g[u]); pairs=[(nb[a],nb[b]) for a in range(len(nb)) for b in range(a+1,len(nb)) if nb[b] not in g[nb[a]]]
        if not pairs: continue
        x,y=r.choice(pairs); add(g,x,y)
        edges=[(a,b) for a in range(n) for b in g[a] if a<b and (a,b)!=(min(x,y),max(x,y))]
        if edges: a,b=r.choice(edges); rem(g,a,b); count+=1
        else: rem(g,x,y)
    return count
def random_edit(g,count,r):
    n=len(g); done=0
    for _ in range(count):
        pair=None
        for z in range(100):
            a=r.randrange(n); b=r.randrange(n)
            if a!=b and b not in g[a]: pair=(a,b); break
        if pair is None: continue
        a,b=pair; add(g,a,b)
        edges=[(x,y) for x in range(n) for y in g[x] if x<y and (x,y)!=(min(a,b),max(a,b))]
        if not edges: rem(g,a,b); continue
        x,y=r.choice(edges); rem(g,x,y); done+=1
    return done
def sim(g0,initial,seed,arm,births=None,edits_schedule=None):
    g=[set(x) for x in g0]; s=initial[:]; n=len(s); ttl=[0]*n; r=random.Random(seed)
    p1=[]; p2=[]; occ=[]; edits=0; bs=[]; es=[]
    for t in range(90):
        old=s[:]; nt=ttl[:]; ns=old[:]
        for i,x in enumerate(old):
            if x==0:
                nt[i]-=1
                if nt[i]<=0:
                    z=sum(old[j] for j in g[i] if old[j]!=0)
                    ns[i]=1 if z>0 else (-1 if z<0 else r.choice((-1,1))); nt[i]=0
        s,ttl=ns,nt
        if t<60:
            if births is None: born=[i for i in eligible(g,s) if r.random()<.35]
            else:
                pool=[i for i,x in enumerate(s) if x!=0]; born=r.sample(pool,min(births[t],len(pool))) if births[t] else []
            for i in born: s[i]=0; ttl[i]=4
            bs.append(len(born))
        active=[i for i,x in enumerate(s) if x==0]
        if t<60 and arm=="LOCAL":
            e=local_edit(g,active,r); edits+=e; es.append(e)
        elif t<60 and arm=="RANDOM":
            e=random_edit(g,edits_schedule[t] if edits_schedule else 0,r); edits+=e
        v=lcc(g,s); (p1 if t<60 else p2).append(v); occ.append(sum(x==0 for x in s)/n)
    e0={(u,v) for u in range(n) for v in g0[u] if u<v}; e1={(u,v) for u in range(n) for v in g[u] if u<v}
    return {"mean_lcc_phase1":statistics.mean(p1),"mean_lcc_phase2":statistics.mean(p2),"final_lcc_phase2":p2[-1],"mean_occupancy":statistics.mean(occ),"edge_edits":edits,"edge_overlap":len(e0&e1)/max(1,len(e0)),"birth_schedule":bs,"edit_schedule":es}
def ci(x):
    m=statistics.mean(x); se=statistics.stdev(x)/(len(x)**.5); return [m,m-1.96*se,m+1.96*se]
def main():
    rows=[]; ix={}
    for n in NODES:
      for topo in TOPOS:
       for seed in range(SEEDS):
        g=graph(n,1000000+n*10000+seed,topo); rr=random.Random(2000000+n*10000+seed); init=[1 if rr.random()<.5 else -1 for _ in range(n)]; b=3000000+n*10000+seed
        a=sim(g,init,b+1,"LOCAL"); c=sim(g,init,b+2,"STATIC",a["birth_schedule"]); d=sim(g,init,b+3,"RANDOM",a["birth_schedule"],a["edit_schedule"])
        for arm,z in (("LOCAL",a),("STATIC",c),("RANDOM",d)):
            row={"n":n,"topology":topo,"seed":seed,"arm":arm,**{k:v for k,v in z.items() if k not in ("birth_schedule","edit_schedule")}}
            rows.append(row); ix[n,topo,seed,arm]=row
    paired={}
    for metric in ("mean_lcc_phase1","mean_lcc_phase2","final_lcc_phase2","edge_overlap"):
      for ctrl in ("RANDOM","STATIC"):
        vals=[ix[n,t,s,"LOCAL"][metric]-ix[n,t,s,ctrl][metric] for n in NODES for t in TOPOS for s in range(SEEDS)]
        paired[metric+"_LOCAL_minus_"+ctrl]=ci(vals)
    out={"design":{"nodes":NODES,"topologies":TOPOS,"seeds_per_cell":SEEDS,"arms":3,"arm_runs":len(rows),"ticks":90,"ttl":4},"paired_effects":paired}
    with open("omega_plec_graph_003_raw.csv","w",newline="") as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
    with open("omega_plec_graph_003_summary.json","w") as f: json.dump(out,f,indent=2)
    print(json.dumps(out,indent=2))
if __name__=="__main__": main()

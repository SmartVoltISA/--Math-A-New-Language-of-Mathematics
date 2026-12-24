#!/usr/bin/env python3
"""Graph 006 reproducible exploratory simulation; dependencies: networkx, numpy, pandas, scipy."""
import argparse,json,random
import networkx as nx
import numpy as np
import pandas as pd
from scipy import stats
TOPOS=('ER','SW','MOD'); SIZES=(64,128); ARMS=('STATIC','LOCAL_FIXED','SHUFFLED_FIXED','LOCAL_DECAY','SHUFFLED_DECAY','LOCAL_ADAPTIVE','SHUFFLED_ADAPTIVE')
SEEDS=40; TRAIN=40; PROBE=40; WASHOUT=15; TTL=3; PB=.28; INC=.20; DECAY=.98; GAMMA=.9
def graph(kind,n,seed):
 if kind=='ER': return nx.gnp_random_graph(n,6/(n-1),seed=seed)
 if kind=='SW': return nx.watts_strogatz_graph(n,6,.15,seed=seed)
 b=n//4; po=.015; pi=(6-po*(n-b))/(b-1); sizes=[b]*4; probs=[[pi if i==j else po for j in range(4)] for i in range(4)]; return nx.stochastic_block_model(sizes,probs,seed=seed)
def edges_of(G): return [tuple(sorted(e)) for e in G.edges()]
def candidates(G,s):
 out=[]
 for i,x in enumerate(s):
  if x==0: continue
  v=[s[j] for j in G.neighbors(i) if s[j]!=0]
  if v and 1 in v and -1 in v and abs(sum(v))/len(v)<=.5: out.append(i)
 return out
def recover(G,s,r,rng):
 ns=s.copy(); nr=r.copy()
 for i,x in enumerate(s):
  if x==0:
   nr[i]-=1
   if nr[i]<=0:
    v=[s[j] for j in G.neighbors(i) if s[j]!=0]; z=sum(v); ns[i]=1 if z>0 else (-1 if z<0 else rng.choice((-1,1))); nr[i]=0
 return ns,nr
def schedule(G,initial,seed):
 rng=random.Random(seed); s=initial.copy(); r=[0]*len(s); out=[]
 for _ in range(TRAIN):
  s,r=recover(G,s,r,rng); born=[i for i in candidates(G,s) if rng.random()<PB]
  for i in born: s[i]=0; r[i]=TTL
  out.append(born)
 return out
def train_weights(G,sch,edges):
 w={e:1. for e in edges}; counts=[]
 for born in sch:
  upd={tuple(sorted((i,j))) for i in born for j in G.neighbors(i)}; counts.append(len(upd))
  for e in upd: w[e]+=INC
 return w,counts
def step(G,s,r,w,rng,edges,mode=None,forced=None,decay=False,edge_rng=None):
 s,r=recover(G,s,r,rng); born=[]
 for i in candidates(G,s):
  v=[w[tuple(sorted((i,j)))] for j in G.neighbors(i)]; mem=max(0.,sum(v)/len(v)-1.) if v else 0.; p=min(.8,PB*(1+GAMMA*min(2.,mem)))
  if rng.random()<p: born.append(i)
 for i in born: s[i]=0; r[i]=TTL
 if decay:
  for e in w: w[e]=1.+(w[e]-1.)*DECAY
 upd=set()
 if mode=='LOCAL': upd={tuple(sorted((i,j))) for i in born for j in G.neighbors(i)}
 elif mode=='RANDOM' and forced: upd=set((edge_rng or rng).sample(edges,min(forced,len(edges))))
 for e in upd: w[e]+=INC
 z=[i for i,x in enumerate(s) if x==0]; l=max((len(c) for c in nx.connected_components(G.subgraph(z))),default=0)/len(s)
 return s,r,len(born),l,len(upd)
def run_arm(G,arm,seed,initial,trained,edges,local_counts=None):
 rng=random.Random(seed); edge_rng=random.Random(seed+888888); w=({e:1. for e in edges} if arm=='STATIC' else trained.copy())
 if arm.startswith('SHUFFLED'):
  vals=list(w.values()); random.Random(seed+700001).shuffle(vals); w=dict(zip(edges,vals))
 s=initial.copy(); r=[0]*len(s); out={}; updates=[]
 for phase in (1,2):
  ls=[]; os=[]; births=0
  for t in range(PROBE):
   mode=None; forced=None; dec=False
   if arm in ('LOCAL_DECAY','SHUFFLED_DECAY'): dec=True
   elif arm=='LOCAL_ADAPTIVE': mode='LOCAL'; dec=True
   elif arm=='SHUFFLED_ADAPTIVE': mode='RANDOM'; dec=True; forced=local_counts[(phase-1)*PROBE+t]
   s,r,b,l,u=step(G,s,r,w,rng,edges,mode,forced,dec,edge_rng); ls.append(l); os.append(sum(x==0 for x in s)/len(s)); births+=b; updates.append(u)
  out[f'phase{phase}_mean_lcc']=float(np.mean(ls)); out[f'phase{phase}_final_lcc']=float(ls[-1]); out[f'phase{phase}_births']=births; out[f'phase{phase}_mean_occupancy']=float(np.mean(os))
  if phase==1:
   for _ in range(WASHOUT):
    s,r=recover(G,s,r,rng)
    if arm in ('LOCAL_DECAY','SHUFFLED_DECAY','LOCAL_ADAPTIVE','SHUFFLED_ADAPTIVE'):
     for e in w: w[e]=1.+(w[e]-1.)*DECAY
   s=[1 if rng.random()<.5 else -1 for _ in s]; r=[0]*len(s)
 out['mean_lcc_both_phases']=float(np.mean([out['phase1_mean_lcc'],out['phase2_mean_lcc']])); out['mean_lcc_phase2']=out['phase2_mean_lcc']; out['final_lcc_phase2']=out['phase2_final_lcc']; out['total_probe_births']=out['phase1_births']+out['phase2_births']; out['edge_memory_excess']=float(np.mean([x-1 for x in w.values()])) if w else 0.; out['max_edge_weight']=max(w.values()) if w else 1.; out['probe_adaptive_updates']=sum(updates)
 return out,updates
def run_seed(kind,n,seed):
 code={'ER':1,'SW':2,'MOD':3}[kind]; G=graph(kind,n,seed*100000+code); edges=edges_of(G); ir=random.Random(2000000+seed+n*100+code*1000000); init=[1 if ir.random()<.5 else -1 for _ in range(n)]; sch=schedule(G,init,3000000+seed+n*100); tw,tc=train_weights(G,sch,edges)
 la,lc=run_arm(G,'LOCAL_ADAPTIVE',4000000+seed+n*100,init,tw,edges); ra,rc=run_arm(G,'SHUFFLED_ADAPTIVE',4000000+seed+n*100,init,tw,edges,lc)
 if lc!=rc: raise RuntimeError('Per-step adaptive update matching failed')
 rows=[]
 for ai,arm in enumerate(ARMS):
  if arm=='LOCAL_ADAPTIVE': res=la
  elif arm=='SHUFFLED_ADAPTIVE': res=ra
  else:
   base=6000000+seed*10+n*100; seed_map={'STATIC':base,'LOCAL_FIXED':base+1,'SHUFFLED_FIXED':base+1,'LOCAL_DECAY':base+2,'SHUFFLED_DECAY':base+2,'LOCAL_ADAPTIVE':base+3,'SHUFFLED_ADAPTIVE':base+3}; res,_=run_arm(G,arm,seed_map[arm],init,tw,edges)
  rows.append({'topology':kind,'n':n,'seed':seed,'arm':arm,'mean_degree':2*G.number_of_edges()/n,'training_births':sum(map(len,sch)),'training_edge_updates':sum(tc),'training_memory_mass':sum(x-1 for x in tw.values()),**res})
 return rows
def paired(df,a,b,metric,filters=None):
 x=df[df.arm==a][['topology','n','seed',metric]]; y=df[df.arm==b][['topology','n','seed',metric]]
 if filters:
  for k,v in filters.items(): x=x[x[k]==v]; y=y[y[k]==v]
 m=x.merge(y,on=['topology','n','seed'],suffixes=('_a','_b')); d=(m[metric+'_a']-m[metric+'_b']).to_numpy(); mu=float(np.mean(d)); se=float(np.std(d,ddof=1)/np.sqrt(len(d))); c=float(stats.t.ppf(.975,len(d)-1))
 return {'pairs':len(d),'mean_difference':mu,'ci95_low':mu-c*se,'ci95_high':mu+c*se,'positive_pairs':int(np.sum(d>0)),'negative_pairs':int(np.sum(d<0)),'ties':int(np.sum(d==0))}
def main():
 p=argparse.ArgumentParser(); p.add_argument('--csv',default='omega_plec_graph_006_raw.csv'); p.add_argument('--summary',default='omega_plec_graph_006_summary.json'); a=p.parse_args(); rows=[]
 for t in TOPOS:
  for n in SIZES:
   for seed in range(SEEDS): rows.extend(run_seed(t,n,seed))
 df=pd.DataFrame(rows); piv=lambda metric: df.pivot_table(index=['topology','n','seed'],columns='arm',values=metric)
 v={'rows':len(df),'expected_rows':len(TOPOS)*len(SIZES)*SEEDS*len(ARMS),'training_births_equal':bool(piv('training_births').nunique(axis=1).eq(1).all()),'training_edge_updates_equal':bool(piv('training_edge_updates').nunique(axis=1).eq(1).all()),'adaptive_update_totals_equal':bool((piv('probe_adaptive_updates')['LOCAL_ADAPTIVE']==piv('probe_adaptive_updates')['SHUFFLED_ADAPTIVE']).all()),'adaptive_memory_mass_equal':bool(np.allclose(df[df.arm=='LOCAL_ADAPTIVE'].edge_memory_excess.values,df[df.arm=='SHUFFLED_ADAPTIVE'].edge_memory_excess.values)),'local_and_shuffled_fixed_memory_mass_equal':bool(np.allclose(df[df.arm=='LOCAL_FIXED'].training_memory_mass.values,df[df.arm=='SHUFFLED_FIXED'].training_memory_mass.values)),'mean_degree_by_topology_size':{f'{t}_{n}':float(df[(df.topology==t)&(df.n==n)].mean_degree.mean()) for t in TOPOS for n in SIZES}}
 v['mean_degree_max_deviation_from_6']=max(abs(x-6) for x in v['mean_degree_by_topology_size'].values()); v['all_checks_pass']=v['rows']==v['expected_rows'] and v['training_births_equal'] and v['training_edge_updates_equal'] and v['adaptive_update_totals_equal'] and v['adaptive_memory_mass_equal'] and v['local_and_shuffled_fixed_memory_mass_equal'] and v['mean_degree_max_deviation_from_6']<.15
 pairs=[('LOCAL_FIXED','SHUFFLED_FIXED'),('LOCAL_DECAY','SHUFFLED_DECAY'),('LOCAL_ADAPTIVE','SHUFFLED_ADAPTIVE'),('LOCAL_ADAPTIVE','STATIC'),('SHUFFLED_ADAPTIVE','STATIC'),('LOCAL_FIXED','STATIC')]; metrics=['phase2_mean_lcc','phase2_final_lcc','phase2_births','phase2_mean_occupancy']; comps={f'{x}_minus_{y}':{m:paired(df,x,y,m) for m in metrics} for x,y in pairs}
 subs={f'{t}_{n}':{f'{x}_minus_{y}':paired(df,x,y,'phase2_mean_lcc',{'topology':t,'n':n}) for x,y in pairs[:3]} for t in TOPOS for n in SIZES}
 means={arm:{m:float(df[df.arm==arm][m].mean()) for m in ['phase1_mean_lcc','phase2_mean_lcc','phase2_final_lcc','phase2_births','phase2_mean_occupancy','edge_memory_excess']} for arm in ARMS}
 s={'experiment':'OMEGA_PLEC_GRAPH_006','status':'completed exploratory simulation; design fixed before run but not independently preregistered','design':{'topologies':list(TOPOS),'sizes':list(SIZES),'seeds_per_topology_size':SEEDS,'base_graphs':len(TOPOS)*len(SIZES)*SEEDS,'arms':list(ARMS),'arm_runs':len(df),'training_steps':TRAIN,'probe_steps_per_phase':PROBE,'washout_steps':WASHOUT,'phases':2,'ttl':TTL,'base_birth_probability':PB,'reinforcement_increment':INC,'decay_factor_per_step':DECAY,'feedback_gamma':GAMMA,'primary_metric':'mean largest connected component fraction during phase 2','primary_comparison':'LOCAL_ADAPTIVE minus SHUFFLED_ADAPTIVE'},'validation':v,'arm_means':means,'primary_comparison':comps['LOCAL_ADAPTIVE_minus_SHUFFLED_ADAPTIVE'],'comparisons':comps,'topology_size_subgroups':subs}
 df.to_csv(a.csv,index=False); open(a.summary,'w',encoding='utf-8').write(json.dumps(s,ensure_ascii=False,indent=2)); print(json.dumps({'validation':v,'primary_comparison':s['primary_comparison']},ensure_ascii=False,indent=2))
 if not v['all_checks_pass']: raise SystemExit('Validation failed')
if __name__=='__main__': main()

#!/usr/bin/env python3
"""Ω Dynamic Binary Graph Formation, Reorganization & Prediction 005.
Standard-library-only deterministic experiment.
"""
import random, statistics
from collections import defaultdict

N, T = 40, 120
CANDIDATES = [(i,j) for i in range(N) for j in range(i+1,N)
              if min(j-i,N-(j-i)) <= 4]

def transition(state, edges, intervention=None, next_t=None):
    adj=[[] for _ in range(N)]
    for i,j in edges:
        adj[i].append(j); adj[j].append(i)
    nxt=[state[i] ^ (sum(state[j] for j in adj[i]) % 2) for i in range(N)]
    if intervention and next_t == intervention[0]:
        nxt[intervention[1]] ^= 1
    return nxt

def simulate(seed, intervention=None):
    rng=random.Random(seed)
    state=[rng.randrange(2) for _ in range(N)]
    edges={tuple(sorted((i,(i+1)%N))) for i in range(N)}
    histories={e:[] for e in CANDIDATES}
    states=[state[:]]; edge_series=[set(edges)]
    for t in range(T-1):
        nxt=transition(state,edges,intervention,t+1)
        new_edges=set()
        for i,j in CANDIDATES:
            h=(histories[(i,j)]+[int(nxt[i]==nxt[j])])[-4:]
            was=(i,j) in edges
            if len(h)==4 and (sum(h)>=3 or (sum(h)==2 and was)):
                new_edges.add((i,j))
            histories[(i,j)]=h
        state,edges=nxt,new_edges
        states.append(state[:]); edge_series.append(set(edges))
    return states,edge_series

def edge_examples(runs):
    rows=[]
    for states,edge_series in runs:
        hist={e:[] for e in CANDIDATES}
        for t in range(1,T):
            previous_edges=edge_series[t-1]
            for i,j in CANDIDATES:
                h=(hist[(i,j)]+[int(states[t-1][i]==states[t-1][j])])[-4:]
                hist[(i,j)]=h
                if len(h)==4:
                    rows.append((int((i,j) in previous_edges),sum(h),
                                 int((i,j) in edge_series[t])))
    return rows

def components_count(edges):
    adj=[[] for _ in range(N)]
    for i,j in edges: adj[i].append(j);adj[j].append(i)
    seen=set(); count=0
    for root in range(N):
        if root not in seen:
            count+=1; seen.add(root); stack=[root]
            while stack:
                u=stack.pop()
                for v in adj[u]:
                    if v not in seen:
                        seen.add(v);stack.append(v)
    return count

def node_examples(runs):
    rows=[]
    for states,edge_series in runs:
        for t in range(T-1):
            adj=[[] for _ in range(N)]
            for i,j in edge_series[t]: adj[i].append(j);adj[j].append(i)
            for i in range(N):
                parity=sum(states[t][j] for j in adj[i])%2
                rows.append((states[t][i],parity,states[t+1][i]))
    return rows

def metrics(rows,predict):
    tp=fp=tn=fn=0
    for w,a,y in rows:
        p=predict(w,a)
        if p and y: tp+=1
        elif p: fp+=1
        elif y: fn+=1
        else: tn+=1
    acc=(tp+tn)/len(rows)
    precision=tp/(tp+fp) if tp+fp else 0
    recall=tp/(tp+fn) if tp+fn else 0
    f1=2*precision*recall/(precision+recall) if precision+recall else 0
    return acc,precision,recall,f1

def main():
    train=[simulate(s) for s in range(100,120)]
    test=[simulate(s) for s in range(1000,1030)]
    counts=defaultdict(lambda:[0,0])
    for was,agree,target in edge_examples(train):
        counts[(was,agree)][target]+=1
    edge_rule={k:int(v[1]>v[0]) for k,v in counts.items()}
    test_edges=edge_examples(test)
    learned=metrics(test_edges,lambda w,a:edge_rule.get((w,a),0))
    persistence=metrics(test_edges,lambda w,a:w)

    nc=defaultdict(lambda:[0,0])
    for center,parity,target in node_examples(train):
        nc[(center,parity)][target]+=1
    node_rule={k:int(v[1]>v[0]) for k,v in nc.items()}
    test_nodes=node_examples(test)
    node_accuracy=sum(node_rule[(c,p)]==y for c,p,y in test_nodes)/len(test_nodes)

    comp_counts=[]; edge_counts=[]; churn=[]; comp_changes=0
    for states,edge_series in test:
        cs=[components_count(e) for e in edge_series]
        comp_counts.extend(cs); edge_counts.extend(map(len,edge_series))
        churn.extend(len(edge_series[t]^edge_series[t-1]) for t in range(1,T))
        comp_changes+=sum(cs[t]!=cs[t-1] for t in range(1,T))

    effects=[]
    for seed in range(2000,2020):
        node=seed%N; base=simulate(seed); pert=simulate(seed,(40,node))
        bs,be=base; ps,pe=pert
        state_diff=[sum(a!=b for a,b in zip(bs[t],ps[t])) for t in range(40,T)]
        edge_diff=[len(be[t]^pe[t]) for t in range(40,T)]
        effects.append((state_diff,edge_diff))
    state_diffs=[v for sd,ed in effects for v in sd]
    edge_diffs=[v for sd,ed in effects for v in ed]

    print("train_trajectories",len(train),"test_trajectories",len(test))
    print("edge_examples_train",len(edge_examples(train)),"edge_examples_test",len(test_edges))
    print("edge_rule_states",len(edge_rule))
    print("edge_learned_accuracy_precision_recall_f1",learned)
    print("edge_persistence_accuracy_precision_recall_f1",persistence)
    print("node_rule",node_rule,"node_test_accuracy",node_accuracy)
    print("mean_components",statistics.mean(comp_counts),"min_components",min(comp_counts),"max_components",max(comp_counts))
    print("mean_edges",statistics.mean(edge_counts),"min_edges",min(edge_counts),"max_edges",max(edge_counts))
    print("mean_edge_churn_per_step",statistics.mean(churn))
    print("component_count_change_steps",comp_changes)
    print("intervention_trials",len(effects))
    print("mean_state_differences_after_intervention",statistics.mean(state_diffs))
    print("max_state_differences_after_intervention",max(state_diffs))
    print("mean_edge_differences_after_intervention",statistics.mean(edge_diffs))
    print("max_edge_differences_after_intervention",max(edge_diffs))
    print("fraction_steps_with_state_effect",sum(v>0 for v in state_diffs)/len(state_diffs))
    print("fraction_steps_with_edge_effect",sum(v>0 for v in edge_diffs)/len(edge_diffs))

if __name__=="__main__": main()

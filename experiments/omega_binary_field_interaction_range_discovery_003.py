#!/usr/bin/env python3
"""Ω Binary Field Interaction-Range Discovery 003."""
from random import Random
N=128; STEPS=100
TRAIN_SEEDS=range(100,108); VALIDATION_SEEDS=range(500,508); TEST_SEEDS=range(1000,1020)
TRUE_RADIUS=2; TRUE_RULE=2533975088

def transition(state,rule,radius):
    out=[]; n=len(state)
    for i in range(n):
        context=0
        for offset in range(-radius,radius+1):
            context=(context<<1)|state[(i+offset)%n]
        out.append((rule>>context)&1)
    return out

def make_trajectory(seed):
    rng=Random(seed); states=[[rng.randrange(2) for _ in range(N)]]
    for _ in range(STEPS-1): states.append(transition(states[-1],TRUE_RULE,TRUE_RADIUS))
    return states

def examples(states,radius):
    result=[]
    for t in range(len(states)-1):
        for i,target in enumerate(states[t+1]):
            context=0
            for offset in range(-radius,radius+1):
                context=(context<<1)|states[t][(i+offset)%N]
            result.append((context,target))
    return result

def infer_rule(data,radius):
    counts=[[0,0] for _ in range(1<<(2*radius+1))]
    for context,target in data: counts[context][target]+=1
    rule=sum(1<<k for k,row in enumerate(counts) if row[1]>row[0])
    return rule,sum(bool(sum(row)) for row in counts)

def score(rule,data):
    return sum(((rule>>context)&1)==target for context,target in data)/len(data)

def dataset(seeds,radius):
    return [e for seed in seeds for e in examples(make_trajectory(seed),radius)]

def main():
    train={r:dataset(TRAIN_SEEDS,r) for r in (0,1,2)}
    validation={r:dataset(VALIDATION_SEEDS,r) for r in (0,1,2)}
    test={r:dataset(TEST_SEEDS,r) for r in (0,1,2)}
    models={r:infer_rule(train[r],r) for r in (0,1,2)}
    vs={r:score(models[r][0],validation[r]) for r in (0,1,2)}
    selected=max(vs,key=vs.get)
    ts={r:score(models[r][0],test[r]) for r in (0,1,2)}
    st=train[selected]; labels=[y for _,y in st]; Random(999).shuffle(labels)
    shuffled=[(st[i][0],labels[i]) for i in range(len(st))]
    nr,_=infer_rule(shuffled,selected)
    print("hidden_radius",TRUE_RADIUS,"hidden_rule",TRUE_RULE)
    print("train_trajectories",len(TRAIN_SEEDS),"validation_trajectories",len(VALIDATION_SEEDS),"test_trajectories",len(TEST_SEEDS))
    print("train_examples",len(train[0]),"test_examples",len(test[0]))
    for r in (0,1,2):
        print(f"radius_{r}_coverage",models[r][1],f"validation",vs[r],f"test",ts[r])
    print("selected_radius",selected,"rule_recovered",models[selected][0]==TRUE_RULE)
    print("negative_control_accuracy",score(nr,test[selected]))

if __name__=="__main__": main()

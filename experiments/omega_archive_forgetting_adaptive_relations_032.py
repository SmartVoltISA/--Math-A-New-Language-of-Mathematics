"""Ω-032: Archive vs forgetting vs adaptive relational memory.

Three regimes: baseline mapping, temporary changed mapping, return to baseline.
All models receive identical source/target events and predict before updating.
Synthetic experiment; no physical-time claim.
"""
import numpy as np

def run(seed, n=8, regime_len=1800, noise=0.08, decay=0.985,
        adaptive_lr=0.18, prune=0.015):
    rng=np.random.default_rng(seed)
    p0=np.roll(np.arange(n),1); p1=np.roll(np.arange(n),3)
    T=3*regime_len
    src=rng.integers(0,n,size=T)
    regime=np.repeat(np.arange(3),regime_len)
    target=np.empty(T,dtype=int)
    for t,s in enumerate(src):
        p=p0 if regime[t] in (0,2) else p1
        target[t]=p[s] if rng.random()>=noise else rng.integers(0,n)
    archive=np.zeros((n,n)); forgetting=np.zeros((n,n))
    adaptive=np.zeros((n,n)); relation=np.zeros((n,n))
    correct={k:[] for k in ("archive","forgetting","adaptive")}
    for s,y in zip(src,target):
        preds={
            "archive":int(np.argmax(archive[s])) if archive[s].sum() else -1,
            "forgetting":int(np.argmax(forgetting[s])) if forgetting[s].sum() else -1,
            "adaptive":int(np.argmax(adaptive[s]+relation[s])) if (adaptive[s]+relation[s]).sum() else -1
        }
        for k,p in preds.items(): correct[k].append(p==y)
        archive[s,y]+=1
        forgetting*=decay; forgetting[s,y]+=1
        adaptive*=decay; adaptive[s,y]+=1
        relation[s]*=(1-adaptive_lr*0.25)
        relation[s,y]+=adaptive_lr
        relation[s,relation[s]<prune]=0
        total=relation[s].sum()
        if total>1: relation[s]/=total
    return {k:np.asarray(v,dtype=float) for k,v in correct.items()}

def recovery_latency(a, start, window=100, target=0.90, max_len=1800):
    for offset in range(0,max_len-window+1,20):
        if a[start+offset:start+offset+window].mean()>=target:
            return offset
    return None

def main():
    names=("archive","forgetting","adaptive")
    all_runs=[run(3200+i) for i in range(60)]
    for name in names:
        arr=np.stack([r[name] for r in all_runs])
        steady=[arr[:,1800-600:1800].mean(),
                arr[:,3600-600:3600].mean(),
                arr[:,5400-600:5400].mean()]
        l1=[recovery_latency(r[name],1800) for r in all_runs]
        l2=[recovery_latency(r[name],3600) for r in all_runs]
        print(name, "steady_regimes", [round(float(x),4) for x in steady],
              "overall", round(float(arr.mean()),4),
              "recovery_switch1", sum(x is not None for x in l1), "/60",
              "mean_steps_switch1", None if not any(x is not None for x in l1) else round(float(np.mean([x for x in l1 if x is not None])),1),
              "recovery_switch2", sum(x is not None for x in l2), "/60",
              "mean_steps_switch2", round(float(np.mean([x for x in l2 if x is not None])),1))

if __name__=="__main__":
    main()

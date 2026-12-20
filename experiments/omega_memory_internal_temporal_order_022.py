import numpy as np
import pandas as pd

T = 500
SEEDS = 200
NOISE = 0.03

def simulate(seed, mode, rho=0.95):
    rng = np.random.default_rng(seed)
    x, m = 0.2, 0.2
    xs, ms = [], []
    for t in range(T):
        if mode.startswith("change"):
            forcing = 0.25*np.sin(2*np.pi*t/80) + 0.08*np.sin(2*np.pi*t/17)
            xn = 0.82*x + 0.18*forcing + rng.normal(0, NOISE)
        else:
            xn = x
        if mode.endswith("memory"):
            mn = rho*m + (1-rho)*x
        else:
            mn = m
        x, m = xn, mn
        xs.append(x); ms.append(m)
    return np.asarray(xs), np.asarray(ms)

def r2(y, p):
    return 1 - np.sum((y-p)**2)/np.sum((y-y.mean())**2)

def main():
    rows=[]
    modes=["change_memory","change_no_memory","frozen_memory","frozen_no_memory"]
    for mode in modes:
        for seed in range(SEEDS):
            x,m=simulate(seed,mode)
            rows.append({
                "mode":mode,
                "state_variance":np.var(x),
                "memory_variance":np.var(m),
                "state_change_rate":np.mean(np.abs(np.diff(x))>1e-6),
                "memory_change_rate":np.mean(np.abs(np.diff(m))>1e-6),
                "mean_abs_state_step":np.mean(np.abs(np.diff(x))),
                "mean_abs_memory_step":np.mean(np.abs(np.diff(m))),
                "state_memory_corr":np.corrcoef(x,m)[0,1] if np.std(m)>1e-10 else np.nan
            })
    print("FOUR_CASES")
    print(pd.DataFrame(rows).groupby("mode").mean(numeric_only=True).round(6).to_string())

    print("\nMEMORY_RETENTION_SWEEP")
    out=[]
    for rho in [0.0,0.5,0.8,0.95,0.99,1.0]:
        def batch(seeds):
            return np.vstack([np.array(list(zip(*simulate(s,"change_memory",rho)))) for s in seeds])
        # Build supervised samples: current state, memory -> next state.
        def samples(seeds):
            allrows=[]
            for s in seeds:
                x,m=0.2,0.2
                rng=np.random.default_rng(s)
                for t in range(800):
                    forcing=0.25*np.sin(2*np.pi*t/80)+0.08*np.sin(2*np.pi*t/17)
                    xn=0.82*x+0.18*forcing+rng.normal(0,NOISE)
                    mn=rho*m+(1-rho)*x
                    allrows.append((x,m,xn))
                    x,m=xn,mn
            return np.asarray(allrows)
        tr=samples(range(70)); te=samples(range(70,100))
        ytr,yte=tr[:,2],te[:,2]
        b1=np.linalg.lstsq(np.c_[np.ones(len(tr)),tr[:,0]],ytr,rcond=None)[0]
        b2=np.linalg.lstsq(np.c_[np.ones(len(tr)),tr[:,0],tr[:,1]],ytr,rcond=None)[0]
        out.append((rho,r2(yte,np.c_[np.ones(len(te)),te[:,0]]@b1),
                    r2(yte,np.c_[np.ones(len(te)),te[:,0],te[:,1]]@b2),
                    np.var(te[:,1]),np.corrcoef(te[:,0],te[:,1])[0,1]))
    print(pd.DataFrame(out,columns=["rho","R2_state_only","R2_state_plus_memory","memory_variance","state_memory_corr"]).round(6).to_string(index=False))

if __name__=="__main__":
    main()

import numpy as np
import pandas as pd

N, T, SEEDS = 6, 700, 60
NOISE = 0.025

def simulate(seed, memory_on, adapt_on, coupling_on=True, rate_scale=1.0):
    rng = np.random.default_rng(seed)
    phase = rng.uniform(0, 2*np.pi, N)
    omega = rng.uniform(0.018, 0.045, N) * rate_scale
    W0 = rng.normal(0, 0.08, (N, N))
    W = (W0 + W0.T) / 2
    np.fill_diagonal(W, 0)
    memory = np.zeros(N)
    states, memories, weights = [], [], []

    for t in range(T):
        x = np.sin(phase)
        if memory_on:
            memory = 0.94 * memory + 0.06 * x
        else:
            memory = np.zeros(N)

        drive = x + (0.7 * memory if memory_on and coupling_on else 0)
        coupling = W @ drive
        phase = phase + omega + 0.015 * coupling + rng.normal(0, NOISE, N)

        if adapt_on:
            W = 0.999 * W + 0.001 * np.outer(x, memory if memory_on else x)
            np.fill_diagonal(W, 0)

        states.append(x.copy())
        memories.append(memory.copy())
        weights.append(W.copy())

    return np.asarray(states), np.asarray(memories), np.asarray(weights)

def make_pairs(states, memories, seed, include_memory, n_pairs=3000):
    rng = np.random.default_rng(seed)
    a = rng.integers(0, len(states), n_pairs)
    b = rng.integers(0, len(states), n_pairs)
    mask = a != b
    a, b = a[mask], b[mask]
    xa = states[b] - states[a]
    if include_memory:
        xa = np.c_[xa, memories[b] - memories[a]]
    y = (b > a).astype(float)
    p = rng.permutation(len(y))
    tr, te = p[:1800], p[1800:]
    mu, sd = xa[tr].mean(0), xa[tr].std(0) + 1e-8
    A = np.c_[np.ones(len(tr)), (xa[tr]-mu)/sd]
    B = np.c_[np.ones(len(te)), (xa[te]-mu)/sd]
    beta = np.linalg.lstsq(A, y[tr], rcond=None)[0]
    return float(np.mean((B@beta >= .5) == y[te]))

def run_condition(name, mem, adapt, rate=1.0):
    acc_state, acc_both, acc_shuffle = [], [], []
    for s in range(SEEDS):
        x,m,w=simulate(9000+s,mem,adapt,rate_scale=rate)
        acc_state.append(make_pairs(x,m,100+s,False))
        acc_both.append(make_pairs(x,m,200+s,True))
        sh=m.copy()
        np.random.default_rng(300+s).shuffle(sh,axis=0)
        acc_shuffle.append(make_pairs(x,sh,400+s,True))
    return {
        "condition":name,
        "state_only":np.mean(acc_state),
        "state_plus_memory":np.mean(acc_both),
        "shuffled_memory":np.mean(acc_shuffle),
        "combined_sd":np.std(acc_both)
    }

def main():
    rows=[]
    conditions=[
        ("neither",False,False),
        ("memory_only",True,False),
        ("adaptive_relations_only",False,True),
        ("memory_and_adaptive_relations",True,True)
    ]
    for name,mem,adapt in conditions:
        rows.append(run_condition(name,mem,adapt))
    print("FACTORIAL")
    print(pd.DataFrame(rows).round(4).to_string(index=False))

    print("\nRATE ROBUSTNESS (memory + adaptive relations)")
    rate_rows=[]
    for rate in (0.5,1.0,2.0):
        r=run_condition(f"rate_{rate}",True,True,rate)
        rate_rows.append(r)
    print(pd.DataFrame(rate_rows).round(4).to_string(index=False))

if __name__=="__main__":
    main()

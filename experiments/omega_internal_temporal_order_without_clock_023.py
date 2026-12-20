import numpy as np
import pandas as pd

N, T, SEEDS = 6, 600, 40
NOISE = 0.03

def simulate(seed, mode):
    rng = np.random.default_rng(seed)
    phase = rng.uniform(0, 2*np.pi, N)
    omega = rng.uniform(0.018, 0.045, N)
    W = rng.normal(0, 0.08, (N, N))
    W = (W + W.T) / 2
    np.fill_diagonal(W, 0)
    memory = np.zeros(N)
    states, memories = [], []

    for t in range(T):
        x = np.sin(phase)
        if mode == "memory":
            memory = 0.94 * memory + 0.06 * x
            coupling = W @ (x + 0.7 * memory)
            W = 0.999 * W + 0.001 * np.outer(x, memory)
            np.fill_diagonal(W, 0)
        elif mode == "no_memory":
            memory = np.zeros(N)
            coupling = W @ x
        elif mode == "frozen_memory":
            if t == 0:
                memory = x.copy()
            coupling = W @ (x + 0.7 * memory)
        else:
            raise ValueError(mode)
        phase = phase + omega + coupling * 0.015
        states.append(x.copy())
        memories.append(memory.copy())

    return np.asarray(states), np.asarray(memories)

def pair_dataset(states, memory, feature, seed, n_pairs=2500):
    rng = np.random.default_rng(seed)
    a = rng.integers(0, len(states), n_pairs)
    b = rng.integers(0, len(states), n_pairs)
    keep = a != b
    a, b = a[keep], b[keep]
    source = memory if feature == "memory" else states if feature == "state" else np.concatenate([states, memory], axis=1)
    X = source[b] - source[a]
    y = (b > a).astype(float)
    order = rng.permutation(len(y))
    train, test = order[:1500], order[1500:]
    mean = X[train].mean(axis=0)
    scale = X[train].std(axis=0) + 1e-8
    A = np.c_[np.ones(len(train)), (X[train] - mean) / scale]
    B = np.c_[np.ones(len(test)), (X[test] - mean) / scale]
    beta = np.linalg.lstsq(A, y[train], rcond=None)[0]
    return float(np.mean((B @ beta >= 0.5) == y[test]))

def main():
    rows = []
    for mode in ("memory", "no_memory", "frozen_memory"):
        scores = {name: [] for name in ("state", "memory", "both", "shuffled_memory")}
        for seed in range(SEEDS):
            states, memory = simulate(1000 + seed, mode)
            shuffled = memory.copy()
            np.random.default_rng(700 + seed).shuffle(shuffled, axis=0)
            scores["state"].append(pair_dataset(states, memory, "state", 100 + seed))
            scores["memory"].append(pair_dataset(states, memory, "memory", 200 + seed))
            scores["both"].append(pair_dataset(states, memory, "both", 300 + seed))
            scores["shuffled_memory"].append(pair_dataset(states, shuffled, "memory", 400 + seed))
        for feature, values in scores.items():
            rows.append({"system": mode, "features": feature,
                         "mean_direction_accuracy": np.mean(values),
                         "sd_across_seeds": np.std(values)})
    result = pd.DataFrame(rows)
    print(result.round(4).to_string(index=False))
    result.to_csv("omega_023_results.csv", index=False)

if __name__ == "__main__":
    main()

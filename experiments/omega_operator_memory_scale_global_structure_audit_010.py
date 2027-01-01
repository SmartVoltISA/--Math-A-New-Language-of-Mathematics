#!/usr/bin/env python3
"""Ω-Operator Audit 010. Dependencies: numpy, networkx."""
import json
import numpy as np
import networkx as nx

N = 60
STEPS = 140
SEEDS = range(10)


def make_graph(seed):
    return nx.barabasi_albert_graph(N, 2, seed=seed)


def features(G, x, memory, mode):
    n = len(x)
    one = np.array([np.mean([x[j] for j in G.neighbors(i)])
                    if G.degree(i) else x[i] for i in range(n)])
    cols = [x, one]
    if mode in ("scale2", "multi"):
        two = []
        for i in range(n):
            nodes = set()
            for j in G.neighbors(i):
                nodes.update(G.neighbors(j))
            nodes.discard(i)
            two.append(np.mean(x[list(nodes)]) if nodes else one[i])
        cols.append(np.asarray(two))
    if mode in ("memory", "multi"):
        cols.append(memory)
    F = np.column_stack(cols)
    sd = F.std(axis=0)
    sd[sd < 1e-9] = 1.0
    return (F - F.mean(axis=0)) / sd


def attempt_swap(G, F, rng, random_mode=False, attempts=8):
    edges = list(G.edges())
    for _ in range(attempts):
        k, l = rng.choice(len(edges), 2, replace=False)
        u, v = edges[k]
        a, b = edges[l]
        if len({u, v, a, b}) < 4:
            continue
        opts = [((u, a), (v, b)), ((u, b), (v, a))]
        opts = [tuple(tuple(sorted(e)) for e in pair) for pair in opts]
        if random_mode:
            opts = [opts[int(rng.integers(2))]]
        old = float(np.sum((F[u] - F[v]) ** 2) +
                    np.sum((F[a] - F[b]) ** 2))
        best, best_score = None, old
        for e1, e2 in opts:
            if G.has_edge(*e1) or G.has_edge(*e2):
                continue
            G.remove_edge(u, v)
            G.remove_edge(a, b)
            G.add_edge(*e1)
            G.add_edge(*e2)
            ok = nx.is_connected(G)
            score = float(np.sum((F[e1[0]] - F[e1[1]]) ** 2) +
                          np.sum((F[e2[0]] - F[e2[1]]) ** 2))
            G.remove_edge(*e1)
            G.remove_edge(*e2)
            G.add_edge(u, v)
            G.add_edge(a, b)
            if ok and score < best_score - 1e-10:
                best, best_score = (e1, e2), score
        if best is not None:
            G.remove_edge(u, v)
            G.remove_edge(a, b)
            G.add_edge(*best[0])
            G.add_edge(*best[1])
            return True
    return False


def spectral(G):
    A = nx.to_numpy_array(G)
    L = np.diag(A.sum(axis=1)) - A
    vals = np.linalg.eigvalsh(L)
    return float(vals[1]), float(vals[-1]), float(vals[1] / vals[-1])


def metrics(G, x, swaps):
    edges = list(G.edges())
    boundary = float(np.mean([x[u] * x[v] < 0 for u, v in edges]))
    p = float(np.mean(x > 0))
    entropy = 0.0 if p in (0.0, 1.0) else float(
        -(p * np.log2(p) + (1-p) * np.log2(1-p)))
    l2, lmax, ratio = spectral(G)
    return {"boundary": boundary, "entropy": entropy,
            "variance": float(np.var(x)), "rewires": int(swaps),
            "lambda2": l2, "lambda_ratio": ratio,
            "connected": bool(nx.is_connected(G)),
            "degree_sequence": sorted(dict(G.degree()).values())}


def run_adaptive(seed, mode, tau=20):
    G = make_graph(seed)
    rng = np.random.default_rng(seed + 30000)
    x = np.random.default_rng(seed + 40000).normal(0, 0.15, N)
    memory = x.copy()
    swaps = 0
    for _ in range(STEPS):
        F = features(G, x, memory, mode)
        swaps += int(attempt_swap(G, F, rng))
        A = nx.to_numpy_array(G)
        deg = A.sum(axis=1)
        L = np.diag(deg) - A
        x -= (0.08 / max(1, int(deg.max()))) * (L @ x)
        local = np.array([np.mean([x[j] for j in G.neighbors(i)])
                          if G.degree(i) else x[i] for i in range(N)])
        memory = (1 - 1/tau) * memory + (1/tau) * local
    return metrics(G, x, swaps)


def run_no_rewire(seed):
    G = make_graph(seed)
    x = np.random.default_rng(seed + 40000).normal(0, 0.15, N)
    A = nx.to_numpy_array(G)
    deg = A.sum(axis=1)
    L = np.diag(deg) - A
    for _ in range(STEPS):
        x -= (0.08 / max(1, int(deg.max()))) * (L @ x)
    return metrics(G, x, 0)


def run_random_matched(seed, target):
    G = make_graph(seed)
    if target:
        nx.connected_double_edge_swap(G, nswap=int(target), seed=int(seed + 900))
    x = np.random.default_rng(seed + 40000).normal(0, 0.15, N)
    A = nx.to_numpy_array(G)
    deg = A.sum(axis=1)
    L = np.diag(deg) - A
    for _ in range(STEPS):
        x -= (0.08 / max(1, int(deg.max()))) * (L @ x)
    return metrics(G, x, target)


def bootstrap_ci(values, seed=1010, draws=20000):
    rng = np.random.default_rng(seed)
    v = np.asarray(values, dtype=float)
    idx = rng.integers(0, len(v), size=(draws, len(v)))
    return [float(z) for z in np.quantile(v[idx].mean(axis=1), [0.025, 0.975])]


def signflip(values, seed=321, draws=50000):
    rng = np.random.default_rng(seed)
    v = np.asarray(values, dtype=float)
    signs = rng.choice([-1.0, 1.0], size=(draws, len(v)))
    obs = abs(float(v.mean()))
    return float((1 + np.sum(np.abs((signs * v).mean(axis=1)) >= obs)) / (draws + 1))


def main():
    modes = ("current", "memory", "scale2", "multi")
    adaptive = {m: [run_adaptive(s, m) for s in SEEDS] for m in modes}
    fixed = [run_no_rewire(s) for s in SEEDS]
    matched = {}
    for mode in modes:
        matched[mode] = [run_random_matched(s, adaptive[mode][i]["rewires"])
                         for i, s in enumerate(SEEDS)]

    tau_sweep = {
        str(tau): [run_adaptive(s, "memory", tau=tau) for s in SEEDS]
        for tau in (5, 20, 60)
    }
    contrasts = {}
    for control, control_rows in (
        ("random_matched_count", matched["current"]),
        ("no_rewire", fixed),
    ):
        diff = np.array([adaptive["current"][i]["boundary"] -
                         control_rows[i]["boundary"] for i in range(len(SEEDS))])
        contrasts[control] = {
            "mean_difference": float(diff.mean()),
            "bootstrap_95_ci": bootstrap_ci(diff),
            "signflip_p": signflip(diff),
        }

    output = {
        "status": "EXECUTED_EXPLORATORY",
        "graph": "Barabasi-Albert n=60, m=2",
        "steps": STEPS,
        "seeds": len(SEEDS),
        "adaptive": adaptive,
        "no_rewire": fixed,
        "random_matched_count": matched,
        "memory_tau_sweep": tau_sweep,
        "paired_contrasts_current": contrasts,
        "limitations": [
            "small exploratory seed count",
            "random matched swaps occur before diffusion; adaptive swaps are interleaved",
            "degree sequence is preserved but temporal schedule is not matched",
            "synthetic graph family only",
        ],
    }
    print(json.dumps(output, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()

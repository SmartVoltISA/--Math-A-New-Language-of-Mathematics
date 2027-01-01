#!/usr/bin/env python3
"""Reproduce Ω-Operator Audit 009. Requires NumPy."""
import json
import numpy as np


def make_graph(seed, n=60, m0=3, m=2):
    rng = np.random.default_rng(seed)
    edges = {(u, v) for u in range(m0) for v in range(u + 1, m0)}
    degree = np.zeros(n, dtype=int)
    for u, v in edges:
        degree[u] += 1
        degree[v] += 1
    for new in range(m0, n):
        p = degree[:new].astype(float)
        p /= p.sum()
        for target in rng.choice(new, size=m, replace=False, p=p):
            target = int(target)
            edges.add((min(new, target), max(new, target)))
            degree[new] += 1
            degree[target] += 1
    return edges


def adjacency(n, edges):
    adj = [set() for _ in range(n)]
    for u, v in edges:
        adj[u].add(v)
        adj[v].add(u)
    return adj


def is_connected(n, edges):
    adj = adjacency(n, edges)
    seen, stack = {0}, [0]
    while stack:
        u = stack.pop()
        for v in adj[u]:
            if v not in seen:
                seen.add(v)
                stack.append(v)
    return len(seen) == n


def features(n, edges, x, memory):
    adj = adjacency(n, edges)
    one = np.array([
        np.mean([x[j] for j in ns]) if ns else x[i]
        for i, ns in enumerate(adj)
    ])
    two = []
    for i, ns in enumerate(adj):
        neighbourhood = set()
        for j in ns:
            neighbourhood.update(adj[j])
        neighbourhood.discard(i)
        two.append(np.mean([x[j] for j in neighbourhood])
                   if neighbourhood else one[i])
    matrix = np.column_stack((x, one, np.asarray(two), memory))
    mean, std = matrix.mean(axis=0), matrix.std(axis=0)
    std[std < 1e-8] = 1.0
    return (matrix - mean) / std, adj


def attempt_rewire(edges, feature, rng):
    edge_list = list(edges)
    n = feature.shape[0]
    for _ in range(5):
        k, ell = rng.choice(len(edge_list), size=2, replace=False)
        u, v = edge_list[k]
        a, b = edge_list[ell]
        if len({u, v, a, b}) < 4:
            continue
        options = [
            ((min(u, a), max(u, a)), (min(v, b), max(v, b))),
            ((min(u, b), max(u, b)), (min(v, a), max(v, a))),
        ]
        current = np.sum((feature[u] - feature[v]) ** 2) + np.sum(
            (feature[a] - feature[b]) ** 2)
        best_edges, best_score = None, current
        for e1, e2 in options:
            if e1 in edges or e2 in edges:
                continue
            candidate = edges.copy()
            candidate.remove(edge_list[k])
            candidate.remove(edge_list[ell])
            candidate.add(e1)
            candidate.add(e2)
            if not is_connected(n, candidate):
                continue
            score = np.sum((feature[e1[0]] - feature[e1[1]]) ** 2) + np.sum(
                (feature[e2[0]] - feature[e2[1]]) ** 2)
            if score < best_score - 1e-9:
                best_edges, best_score = candidate, score
        if best_edges is not None:
            edges.clear()
            edges.update(best_edges)
            return True
    return False


def run(seed, mode, steps=180):
    n = 60
    edges = make_graph(seed, n=n)
    rng = np.random.default_rng(seed + 50000)
    x = np.random.default_rng(seed + 60000).normal(0.0, 0.15, n)
    memory = x.copy()
    initial_degree = np.zeros(n, dtype=int)
    for u, v in edges:
        initial_degree[u] += 1
        initial_degree[v] += 1
    alpha = 0.08 / int(initial_degree.max())
    successes = 0

    for _ in range(steps):
        feature, adj = features(n, edges, x, memory)
        if mode == "current":
            feature = feature[:, [0]]
        elif mode == "memory":
            feature = feature[:, [0, 3]]
        elif mode != "multiscale" and mode != "frozen":
            raise ValueError(mode)

        if mode != "frozen":
            successes += int(attempt_rewire(edges, feature, rng))

        edge_array = np.asarray(list(edges), dtype=int)
        i, j = edge_array.T
        flux = x[j] - x[i]
        divergence = np.zeros(n)
        np.add.at(divergence, i, flux)
        np.add.at(divergence, j, -flux)
        x += alpha * divergence

        adj = adjacency(n, edges)
        local = np.array([
            np.mean([x[j] for j in ns]) if ns else x[i]
            for i, ns in enumerate(adj)
        ])
        memory = 0.9 * memory + 0.1 * local

    edge_array = np.asarray(list(edges), dtype=int)
    i, j = edge_array.T
    positive_fraction = float(np.mean(x > 0))
    if positive_fraction in (0.0, 1.0):
        entropy = 0.0
    else:
        entropy = float(-positive_fraction * np.log2(positive_fraction)
                        -(1-positive_fraction) * np.log2(1-positive_fraction))
    degree_final = np.zeros(n, dtype=int)
    for u, v in edges:
        degree_final[u] += 1
        degree_final[v] += 1
    return {
        "boundary_fraction": float(np.mean(x[i] * x[j] < 0)),
        "variance": float(np.var(x)),
        "sign_entropy": entropy,
        "rewires": successes,
        "connected": is_connected(n, edges),
        "edges": len(edges),
        "degree_sequence_preserved": bool(np.array_equal(
            np.sort(degree_final), np.sort(initial_degree))),
    }


def main():
    modes = ("current", "memory", "multiscale", "frozen")
    raw = {mode: [run(seed, mode) for seed in range(20)] for mode in modes}
    summary = {}
    for mode, rows in raw.items():
        summary[mode] = {
            key: float(np.mean([row[key] for row in rows]))
            for key in ("boundary_fraction", "variance", "sign_entropy", "rewires")
        }
        summary[mode]["all_connected"] = all(row["connected"] for row in rows)
        summary[mode]["degree_sequence_preserved_all"] = all(
            row["degree_sequence_preserved"] for row in rows)

    contrasts = {}
    for mode in ("current", "memory", "multiscale"):
        diff = np.asarray([a["boundary_fraction"] - b["boundary_fraction"]
                           for a, b in zip(raw[mode], raw["frozen"])])
        rng = np.random.default_rng(900)
        idx = rng.integers(0, len(diff), size=(20000, len(diff)))
        ci = np.quantile(diff[idx].mean(axis=1), [0.025, 0.975])
        rng = np.random.default_rng(321)
        signs = rng.choice((-1.0, 1.0), size=(50000, len(diff)))
        p = (1 + np.count_nonzero(
            np.abs((signs * diff).mean(axis=1)) >= abs(diff.mean()))) / 50001
        contrasts[mode + " - frozen"] = {
            "mean_difference": float(diff.mean()),
            "bootstrap_95_ci": [float(ci[0]), float(ci[1])],
            "signflip_p": float(p),
        }

    print(json.dumps({
        "status": "EXECUTED_EXPLORATORY",
        "vertices": 60, "edges": 117, "seeds": 20, "steps": 180,
        "memory_update": "m(t+1)=0.9*m(t)+0.1*one_hop_mean(t+1)",
        "summary": summary,
        "paired_contrasts_vs_frozen": contrasts,
        "limitations": [
            "synthetic preferential-attachment graphs only",
            "no clean matched-count random-rewiring null",
            "multiscale features did not outperform current-only on primary endpoint",
        ],
    }, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()

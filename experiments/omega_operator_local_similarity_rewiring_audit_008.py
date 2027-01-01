#!/usr/bin/env python3
"""Reproduce Ω-Operator Local-Similarity Rewiring Audit 008 (NumPy only)."""
import json
import numpy as np


def ba_graph(seed, n=80, m0=3, m=2):
    rng = np.random.default_rng(seed)
    edges = set()
    for u in range(m0):
        for v in range(u + 1, m0):
            edges.add((u, v))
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


def is_connected(n, edges):
    adj = [[] for _ in range(n)]
    for u, v in edges:
        adj[u].append(v)
        adj[v].append(u)
    seen = {0}
    stack = [0]
    while stack:
        u = stack.pop()
        for v in adj[u]:
            if v not in seen:
                seen.add(v)
                stack.append(v)
    return len(seen) == n


def local_features(n, edges, x):
    neighbour_sum = np.zeros(n)
    degree = np.zeros(n)
    for u, v in edges:
        neighbour_sum[u] += x[v]
        neighbour_sum[v] += x[u]
        degree[u] += 1
        degree[v] += 1
    neighbour_mean = neighbour_sum / np.maximum(degree, 1)
    return np.column_stack((x, neighbour_mean))


def try_similarity_rewire(edges, x, rng, n=80, attempts=12):
    edge_list = list(edges)
    features = local_features(n, edges, x)
    for _ in range(attempts):
        k, ell = rng.choice(len(edge_list), size=2, replace=False)
        u, v = edge_list[k]
        a, b = edge_list[ell]
        if len({u, v, a, b}) < 4:
            continue
        old_cost = (np.sum((features[u] - features[v]) ** 2)
                    + np.sum((features[a] - features[b]) ** 2))
        candidates = (
            ((min(u, a), max(u, a)), (min(v, b), max(v, b))),
            ((min(u, b), max(u, b)), (min(v, a), max(v, a))),
        )
        best_edges = None
        best_cost = old_cost
        for e1, e2 in candidates:
            if e1 in edges or e2 in edges:
                continue
            trial = edges.copy()
            trial.remove(edge_list[k])
            trial.remove(edge_list[ell])
            trial.add(e1)
            trial.add(e2)
            if not is_connected(n, trial):
                continue
            cost = (np.sum((features[e1[0]] - features[e1[1]]) ** 2)
                    + np.sum((features[e2[0]] - features[e2[1]]) ** 2))
            if cost < best_cost - 1e-12:
                best_cost = cost
                best_edges = trial
        if best_edges is not None:
            edges.clear()
            edges.update(best_edges)
            return True
    return False


def try_random_rewire(edges, rng, n=80, attempts=12):
    edge_list = list(edges)
    for _ in range(attempts):
        k, ell = rng.choice(len(edge_list), size=2, replace=False)
        u, v = edge_list[k]
        a, b = edge_list[ell]
        if len({u, v, a, b}) < 4:
            continue
        if rng.random() < 0.5:
            e1 = tuple(sorted((u, a)))
            e2 = tuple(sorted((v, b)))
        else:
            e1 = tuple(sorted((u, b)))
            e2 = tuple(sorted((v, a)))
        if e1 in edges or e2 in edges:
            continue
        trial = edges.copy()
        trial.remove(edge_list[k])
        trial.remove(edge_list[ell])
        trial.add(e1)
        trial.add(e2)
        if is_connected(n, trial):
            edges.clear()
            edges.update(trial)
            return True
    return False


def run(seed, arm, target_rewires=None, steps=300):
    n = 80
    edges = ba_graph(seed, n=n)
    rng = np.random.default_rng(seed + 50000)
    x = np.random.default_rng(seed + 60000).normal(0.0, 0.15, n)
    degree = np.zeros(n, dtype=int)
    for u, v in edges:
        degree[u] += 1
        degree[v] += 1
    alpha = 0.08 / int(degree.max())
    successful = 0

    for _ in range(steps):
        if arm == "local_similarity":
            successful += int(try_similarity_rewire(edges, x, rng, n=n))
        elif arm == "random_matched":
            if successful < target_rewires:
                successful += int(try_random_rewire(edges, rng, n=n))
        elif arm != "frozen":
            raise ValueError(arm)

        edge_array = np.asarray(sorted(edges), dtype=int)
        i, j = edge_array.T
        flux = x[j] - x[i]
        divergence = np.zeros(n)
        np.add.at(divergence, i, flux)
        np.add.at(divergence, j, -flux)
        x += alpha * divergence

    edge_array = np.asarray(sorted(edges), dtype=int)
    i, j = edge_array.T
    return {
        "boundary_fraction": float(np.mean(x[i] * x[j] < 0.0)),
        "successful_rewires": successful,
        "connected": is_connected(n, edges),
        "edge_count": len(edges),
        "degree_sequence": sorted([sum(u == node or v == node
                                       for u, v in edges) for node in range(n)]),
    }


def bootstrap_ci(values, nboot=20000, seed=808):
    values = np.asarray(values, dtype=float)
    rng = np.random.default_rng(seed)
    indices = rng.integers(0, len(values), size=(nboot, len(values)))
    means = values[indices].mean(axis=1)
    return [float(np.quantile(means, 0.025)),
            float(np.quantile(means, 0.975))]


def signflip_p(values, nperm=50000, seed=321):
    values = np.asarray(values, dtype=float)
    observed = abs(float(values.mean()))
    rng = np.random.default_rng(seed)
    signs = rng.choice(np.array([-1.0, 1.0]), size=(nperm, len(values)))
    null = np.abs((signs * values).mean(axis=1))
    return float((1 + np.count_nonzero(null >= observed)) / (nperm + 1))


def main():
    seeds = range(30)
    local = [run(seed, "local_similarity") for seed in seeds]
    random_matched = [
        run(seed, "random_matched",
            target_rewires=local[seed]["successful_rewires"])
        for seed in seeds
    ]
    frozen = [run(seed, "frozen") for seed in seeds]

    arms = {
        "local_similarity": local,
        "random_matched": random_matched,
        "frozen": frozen,
    }
    summary = {}
    for name, rows in arms.items():
        vals = np.asarray([r["boundary_fraction"] for r in rows])
        summary[name] = {
            "mean_boundary_fraction": float(vals.mean()),
            "sd_boundary_fraction": float(vals.std(ddof=1)),
            "mean_successful_rewires": float(np.mean(
                [r["successful_rewires"] for r in rows])),
            "all_connected": bool(all(r["connected"] for r in rows)),
            "edge_counts": sorted(set(r["edge_count"] for r in rows)),
        }

    contrasts = {}
    a = np.asarray([r["boundary_fraction"] for r in local])
    for name, rows in (("random_matched", random_matched), ("frozen", frozen)):
        b = np.asarray([r["boundary_fraction"] for r in rows])
        diff = a - b
        contrasts[name] = {
            "mean_paired_difference": float(diff.mean()),
            "bootstrap_95_ci": bootstrap_ci(diff),
            "signflip_p": signflip_p(diff),
        }

    # Confirm exact degree-sequence preservation in every arm and seed.
    degree_preserved = True
    for seed in seeds:
        base = ba_graph(seed)
        base_deg = sorted([sum(u == node or v == node for u, v in base)
                           for node in range(80)])
        for name in arms:
            # Edge swaps preserve endpoint degrees by construction; check
            # returned degree sequence by replaying the corresponding run.
            # The run result contains the sorted final degree sequence.
            rows = arms[name]
            degree_preserved &= rows[seed]["degree_sequence"] == base_deg

    print(json.dumps({
        "status": "EXECUTED_EXPLORATORY",
        "graph": "Barabasi-Albert, n=80, initial clique=3, attachments=2",
        "seeds": 30,
        "steps": 300,
        "local_feature": ["node_state", "one_hop_neighbour_mean"],
        "candidate_edge_pairs_per_step": 12,
        "successful_swap_count_matched_random_control": True,
        "summary": summary,
        "paired_contrasts": contrasts,
        "degree_sequence_preserved": bool(degree_preserved),
        "limitations": [
            "one graph family and graph size",
            "local similarity objective is explicitly built into the rule",
            "finite-horizon synthetic experiment",
            "not preregistered confirmatory evidence",
        ],
    }, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()

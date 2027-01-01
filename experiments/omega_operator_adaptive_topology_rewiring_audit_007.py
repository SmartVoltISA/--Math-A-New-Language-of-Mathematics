#!/usr/bin/env python3
"""Reproduce Ω-Operator Adaptive Topology Rewiring Audit 007 (NumPy only)."""
import json
import numpy as np


def make_ba(seed, n=80, m0=3, m=2):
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
        targets = rng.choice(new, size=m, replace=False, p=p)
        for target in targets:
            target = int(target)
            edges.add((min(new, target), max(new, target)))
            degree[new] += 1
            degree[target] += 1
    return edges


def component_count(n, edges):
    adj = [[] for _ in range(n)]
    for u, v in edges:
        adj[u].append(v)
        adj[v].append(u)
    seen = set()
    count = 0
    for start in range(n):
        if start in seen:
            continue
        count += 1
        seen.add(start)
        queue = [start]
        for node in queue:
            for nxt in adj[node]:
                if nxt not in seen:
                    seen.add(nxt)
                    queue.append(nxt)
    return count


def aligned_swap(edges, x, rng, n=80):
    cross = [e for e in edges if x[e[0]] * x[e[1]] < 0.0]
    if len(cross) < 2:
        return False
    rng.shuffle(cross)
    for idx in range(min(30, len(cross))):
        u, v = cross[idx]
        if x[u] < 0:
            u, v = v, u
        for jdx in range(idx + 1, min(len(cross), idx + 20)):
            a, b = cross[jdx]
            if x[a] < 0:
                a, b = b, a
            if len({u, v, a, b}) < 4:
                continue
            new1 = tuple(sorted((u, a)))
            new2 = tuple(sorted((v, b)))
            if new1 in edges or new2 in edges:
                continue
            old1, old2 = cross[idx], cross[jdx]
            proposal = edges.copy()
            proposal.remove(old1)
            proposal.remove(old2)
            proposal.add(new1)
            proposal.add(new2)
            if component_count(n, proposal) == 1:
                edges.clear()
                edges.update(proposal)
                return True
    return False


def random_degree_preserving_swap(edges, rng, n=80, attempts=50):
    edge_list = list(edges)
    for _ in range(attempts):
        k, l = rng.choice(len(edge_list), size=2, replace=False)
        u, v = edge_list[int(k)]
        a, b = edge_list[int(l)]
        if len({u, v, a, b}) < 4:
            continue
        if rng.random() < 0.5:
            new1, new2 = tuple(sorted((u, a))), tuple(sorted((v, b)))
        else:
            new1, new2 = tuple(sorted((u, b))), tuple(sorted((v, a)))
        if new1 in edges or new2 in edges:
            continue
        proposal = edges.copy()
        proposal.remove(edge_list[int(k)])
        proposal.remove(edge_list[int(l)])
        proposal.add(new1)
        proposal.add(new2)
        if component_count(n, proposal) == 1:
            edges.clear()
            edges.update(proposal)
            return True
    return False


def simulate(seed, arm, schedule=None, steps=300, n=80):
    edges = make_ba(seed, n=n)
    rng = np.random.default_rng(seed + 80000)
    x = np.random.default_rng(seed + 90000).normal(0.0, 0.15, n)
    initial_degree = np.zeros(n, dtype=int)
    for u, v in edges:
        initial_degree[u] += 1
        initial_degree[v] += 1
    alpha = 0.08 / int(initial_degree.max())
    successful = 0
    actual_schedule = []

    for t in range(steps):
        if arm == "aligned":
            changed = aligned_swap(edges, x, rng, n=n)
            actual_schedule.append(bool(changed))
            successful += int(changed)
        elif arm == "random_matched":
            changed = bool(schedule[t])
            if changed:
                successful += int(random_degree_preserving_swap(edges, rng, n=n))
        elif arm != "frozen":
            raise ValueError(arm)

        edge_array = np.asarray(sorted(edges), dtype=int)
        ei, ej = edge_array.T
        flux = x[ej] - x[ei]  # unit conductance on every edge
        divergence = np.zeros(n)
        np.add.at(divergence, ei, flux)
        np.add.at(divergence, ej, -flux)
        x += alpha * divergence

    edge_array = np.asarray(sorted(edges), dtype=int)
    ei, ej = edge_array.T
    final_degree = np.zeros(n, dtype=int)
    for u, v in edges:
        final_degree[u] += 1
        final_degree[v] += 1
    return {
        "boundary_fraction": float(np.mean(x[ei] * x[ej] < 0.0)),
        "successful_swaps": successful,
        "components": component_count(n, edges),
        "edge_count": len(edges),
        "degree_preserved": bool(np.array_equal(initial_degree, final_degree)),
        "schedule": actual_schedule,
    }


def bootstrap_ci(values, nboot=20000, seed=707):
    values = np.asarray(values, dtype=float)
    rng = np.random.default_rng(seed)
    idx = rng.integers(0, len(values), size=(nboot, len(values)))
    means = values[idx].mean(axis=1)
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
    aligned, matched, frozen = [], [], []
    for seed in seeds:
        a = simulate(seed, "aligned")
        m = simulate(seed, "random_matched", schedule=a["schedule"])
        f = simulate(seed, "frozen")
        aligned.append(a)
        matched.append(m)
        frozen.append(f)

    summaries = {}
    for name, rows in (("aligned", aligned),
                       ("random_matched", matched),
                       ("frozen", frozen)):
        values = np.asarray([r["boundary_fraction"] for r in rows])
        summaries[name] = {
            "mean_boundary_fraction": float(values.mean()),
            "sd_boundary_fraction": float(values.std(ddof=1)),
            "mean_successful_swaps": float(np.mean(
                [r["successful_swaps"] for r in rows])),
            "all_connected": bool(all(r["components"] == 1 for r in rows)),
            "all_degree_preserved": bool(all(r["degree_preserved"] for r in rows)),
            "edge_counts": sorted(set(r["edge_count"] for r in rows)),
        }

    contrasts = {}
    a = np.asarray([r["boundary_fraction"] for r in aligned])
    for name, rows in (("random_matched", matched), ("frozen", frozen)):
        b = np.asarray([r["boundary_fraction"] for r in rows])
        diff = a - b
        contrasts[name] = {
            "mean_paired_difference": float(diff.mean()),
            "bootstrap_95_ci": bootstrap_ci(diff),
            "signflip_p": signflip_p(diff),
        }

    output = {
        "status": "EXECUTED_EXPLORATORY",
        "graph": "connected Barabasi-Albert, n=80, initial clique=3, m=2",
        "seeds": 30,
        "steps": 300,
        "conductance": 1.0,
        "rewiring": "degree-preserving double-edge swap; connectivity checked",
        "random_control": "same per-seed successful-swap step schedule as aligned arm",
        "summaries": summaries,
        "paired_contrasts": contrasts,
        "invariants": {
            "edge_count_initial": 157,
            "degree_sequence_preserved_in_aligned": summaries["aligned"]["all_degree_preserved"],
            "all_runs_connected": all(summaries[k]["all_connected"] for k in summaries),
        },
        "limitations": [
            "single graph family and graph size",
            "sign-based boundary and explicit same-sign reconnection rule",
            "higher-order graph properties are not constrained",
            "synthetic finite-horizon experiment only",
        ],
    }
    print(json.dumps(output, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()

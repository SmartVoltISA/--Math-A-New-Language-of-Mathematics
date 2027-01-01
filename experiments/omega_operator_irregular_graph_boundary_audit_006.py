#!/usr/bin/env python3
"""Reproduce Ω-Operator Irregular-Graph Boundary Audit 006 (NumPy only)."""
import json
import numpy as np


def preferential_attachment_graph(seed, n=80, attach=2):
    rng = np.random.default_rng(seed)
    edges = [(0, 1), (0, 2), (1, 2)]
    degree = np.zeros(n, dtype=int)
    degree[:3] = 2
    for new in range(3, n):
        p = degree[:new].astype(float)
        p /= p.sum()
        targets = rng.choice(new, size=attach, replace=False, p=p)
        for target in targets:
            target = int(target)
            edges.append((min(new, target), max(new, target)))
            degree[new] += 1
            degree[target] += 1
    return np.asarray(edges, dtype=int), degree


def run_one(seed, arm, wb, steps=300, n=80):
    edges, degree = preferential_attachment_graph(seed, n=n)
    ei, ej = edges.T
    m = len(edges)
    rng = np.random.default_rng(seed + 100000)
    x = np.random.default_rng(seed).normal(0.0, 0.15, n)

    strata = {}
    for edge_index, (u, v) in enumerate(edges):
        key = tuple(sorted((int(degree[u]), int(degree[v]))))
        strata.setdefault(key, []).append(edge_index)
    strata = [np.asarray(indices, dtype=int) for indices in strata.values()]

    alpha = 0.08 / int(degree.max())
    snapshots = {}
    for step in range(1, steps + 1):
        cut = (x[ei] * x[ej]) < 0.0
        if arm == "aligned":
            selected = cut
        elif arm == "none":
            selected = np.zeros(m, dtype=bool)
        elif arm == "degree_pair_matched":
            selected = np.zeros(m, dtype=bool)
            for indices in strata:
                count = int(np.count_nonzero(cut[indices]))
                if count:
                    selected[rng.choice(indices, size=count, replace=False)] = True
        else:
            raise ValueError(f"unknown arm: {arm}")

        weights = np.where(selected, wb, 1.0)
        flux = weights * (x[ej] - x[ei])
        divergence = np.zeros(n)
        np.add.at(divergence, ei, flux)
        np.add.at(divergence, ej, -flux)
        x += alpha * divergence
        if step in (50, 100, 200, steps):
            snapshots[step] = float(np.mean((x[ei] * x[ej]) < 0.0))

    return {
        "final_boundary_fraction": snapshots[steps],
        "snapshots": snapshots,
        "n_vertices": n,
        "n_edges": m,
        "max_degree": int(degree.max()),
        "degree_min": int(degree.min()),
        "degree_max": int(degree.max()),
    }


def bootstrap_ci(values, nboot=20000, seed=606):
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
    weights = (0.12, 0.5, 1.0)
    arms = ("aligned", "degree_pair_matched", "none")
    raw = {}
    summary = []
    for wb in weights:
        for arm in arms:
            rows = [run_one(seed, arm, wb) for seed in seeds]
            raw[(wb, arm)] = rows
            vals = np.asarray([r["final_boundary_fraction"] for r in rows])
            summary.append({
                "weight": wb,
                "arm": arm,
                "mean_final_boundary_fraction": float(vals.mean()),
                "sd_final_boundary_fraction": float(vals.std(ddof=1)),
                "mean_max_degree": float(np.mean([r["max_degree"] for r in rows])),
            })

    contrasts = []
    for control in ("degree_pair_matched", "none"):
        aligned = np.asarray([r["final_boundary_fraction"]
                              for r in raw[(0.12, "aligned")]])
        baseline = np.asarray([r["final_boundary_fraction"]
                               for r in raw[(0.12, control)]])
        diff = aligned - baseline
        contrasts.append({
            "contrast": f"aligned - {control}",
            "mean_paired_difference": float(diff.mean()),
            "bootstrap_95_ci": bootstrap_ci(diff),
            "signflip_p": signflip_p(diff),
        })

    output = {
        "status": "EXECUTED_EXPLORATORY",
        "graph": "connected Barabasi-Albert preferential attachment",
        "vertices": 80,
        "initial_clique": 3,
        "attachments_per_new_vertex": 2,
        "seeds": 30,
        "steps": 300,
        "conductances": list(weights),
        "arms": list(arms),
        "summary": summary,
        "paired_contrasts_at_wb_0_12": contrasts,
        "null_definition": "same selected-edge count within each exact unordered endpoint-degree pair class at each step",
        "limitations": [
            "single irregular graph family",
            "degree-pair matching does not preserve vertex identities or neighbourhood overlap",
            "fixed graph topology; no rewiring tested",
            "synthetic finite-horizon result only",
        ],
    }
    print(json.dumps(output, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()

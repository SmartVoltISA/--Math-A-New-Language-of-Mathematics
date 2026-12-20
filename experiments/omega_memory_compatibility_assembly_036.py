#!/usr/bin/env python3
"""Ω-036: Compatibility-constrained assembly of remembered graph modules.

Synthetic experiment. No hidden target labels are passed to the reconstruction
methods. The three-module partition is supplied to all methods as an explicit
structural prior; this is a limitation, not a discovered property.
"""
import json
import numpy as np

N = 12
GROUPS = [tuple(range(i, i + 4)) for i in (0, 4, 8)]
WITHIN = {g: [(i, j) for i in g for j in g if i < j] for g in GROUPS}
ALL_EDGES = [edge for g in GROUPS for edge in WITHIN[g]]
EDGE_INDEX = {edge: k for k, edge in enumerate(ALL_EDGES)}
SEEDS = 500
NOISE = 0.02
COVERAGES = (0.15, 0.30, 0.50)


def make_templates(seed):
    rng = np.random.default_rng(seed)
    a = np.zeros((N, N), dtype=int)
    b = np.zeros((N, N), dtype=int)
    for edges in WITHIN.values():
        for i, j in edges:
            a[i, j] = a[j, i] = rng.integers(0, 2)
            b[i, j] = b[j, i] = rng.integers(0, 2)
    return a, b


def make_target(a, b, scenario, rng):
    target = np.zeros((N, N), dtype=int)
    sources = {
        "allA": (0, 0, 0),
        "allB": (1, 1, 1),
        "falseA": (1, 1, 1),
        "module_hybrid": (0, 1, 0),
    }.get(scenario)
    if sources is not None:
        for k, group in enumerate(GROUPS):
            template = a if sources[k] == 0 else b
            for i, j in WITHIN[group]:
                target[i, j] = target[j, i] = template[i, j]
    elif scenario == "edge_hybrid":
        for group in GROUPS:
            for i, j in WITHIN[group]:
                template = a if rng.random() < 0.5 else b
                target[i, j] = target[j, i] = template[i, j]
    else:
        raise ValueError(scenario)
    return target


def trial(seed, scenario, coverage):
    rng = np.random.default_rng(seed + 500000)
    a, b = make_templates(seed)
    target = make_target(a, b, scenario, rng)

    n_observed = max(1, round(coverage * len(ALL_EDGES)))
    observed_indices = set(rng.choice(len(ALL_EDGES), n_observed, replace=False))
    observed = {}
    for z, (i, j) in enumerate(ALL_EDGES):
        if z in observed_indices:
            value = int(target[i, j])
            if rng.random() < NOISE:
                value = 1 - value
            observed[(i, j)] = value

    prior = int(np.mean(list(observed.values())) >= 0.5)
    baseline = np.full(len(ALL_EDGES), prior, dtype=int)
    edgewise = baseline.copy()
    compatible = baseline.copy()
    whole = baseline.copy()

    # The whole-episode method uses a context cue. In falseA the cue points to A
    # even though the target is B. For other conditions the cue is correct for
    # the named episode; hybrid conditions use A as a fixed default cue.
    chosen = a if scenario in ("allA", "falseA", "module_hybrid", "edge_hybrid") else b

    for z, (i, j) in enumerate(ALL_EDGES):
        if (i, j) in observed:
            value = observed[(i, j)]
            baseline[z] = edgewise[z] = compatible[z] = whole[z] = value
            continue

        whole[z] = chosen[i, j]

        # Ω-035-style local edge selection: compare A/B agreement with observed
        # edges incident to either endpoint of the unknown edge.
        local = [
            (u, v, value)
            for (u, v), value in observed.items()
            if u in (i, j) or v in (i, j)
        ]
        scores = [
            np.mean([template[u, v] == value for u, v, value in local])
            if local else 0.5
            for template in (a, b)
        ]
        if abs(scores[0] - scores[1]) > 1e-9:
            edgewise[z] = (a if scores[0] > scores[1] else b)[i, j]

    # Compatibility-constrained method: choose one stored template per module,
    # based only on observed edges within that module. Require >=2 observations
    # and a non-tied score; otherwise abstain to the observation-derived prior.
    for group in GROUPS:
        module_edges = WITHIN[group]
        local = [
            (i, j, observed[(i, j)])
            for i, j in module_edges if (i, j) in observed
        ]
        score_a = np.mean([a[i, j] == value for i, j, value in local]) if local else 0.5
        score_b = np.mean([b[i, j] == value for i, j, value in local]) if local else 0.5
        if len(local) >= 2 and abs(score_a - score_b) > 1e-9:
            template = a if score_a > score_b else b
            for i, j in module_edges:
                if (i, j) not in observed:
                    compatible[EDGE_INDEX[(i, j)]] = template[i, j]

    truth = np.array([target[i, j] for i, j in ALL_EDGES])
    predictions = {
        "baseline": baseline,
        "whole": whole,
        "edgewise": edgewise,
        "compatibility": compatible,
    }
    return {
        name: float(np.mean(prediction == truth))
        for name, prediction in predictions.items()
    }


def aggregate(scenario, coverage):
    rows = [trial(seed, scenario, coverage) for seed in range(SEEDS)]
    return {
        name: round(float(np.mean([row[name] for row in rows])), 4)
        for name in rows[0]
    }


def main():
    result = {
        "experiment": "OMEGA-036",
        "parameters": {
            "nodes": N,
            "modules": len(GROUPS),
            "variable_undirected_edges": len(ALL_EDGES),
            "seeds_per_condition": SEEDS,
            "observation_noise": NOISE,
            "coverage": list(COVERAGES),
            "module_partition": "supplied structural prior; not inferred",
        },
        "conditions": {},
    }
    for coverage in COVERAGES:
        result["conditions"][str(coverage)] = {}
        for scenario in ("allA", "allB", "module_hybrid", "falseA", "edge_hybrid"):
            result["conditions"][str(coverage)][scenario] = aggregate(scenario, coverage)
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()

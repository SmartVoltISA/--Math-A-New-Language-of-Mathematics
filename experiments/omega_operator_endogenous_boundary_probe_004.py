#!/usr/bin/env python3
"""Reproduce Ω endogenous sign-boundary probe 004. Requires NumPy."""
import json
from itertools import product
import numpy as np


def grid_edges(dimension, side):
    coords = list(product(range(side), repeat=dimension))
    index = {c: i for i, c in enumerate(coords)}
    edges = []
    for c in coords:
        for axis in range(dimension):
            nxt = list(c)
            nxt[axis] = (nxt[axis] + 1) % side
            edges.append((index[c], index[tuple(nxt)]))
    return np.asarray(edges, dtype=int), np.asarray(coords, dtype=int)


def run_one(dimension, side, seed, arm, steps=500):
    edges, coords = grid_edges(dimension, side)
    n = len(coords)
    ei, ej = edges[:, 0], edges[:, 1]
    rng = np.random.default_rng(seed)
    x = rng.normal(0.0, 0.15, n)
    initial = x[ei] * x[ej] < 0
    diffusion = 0.8 / (2 * dimension)

    for _ in range(steps):
        boundary = x[ei] * x[ej] < 0
        if arm == "aligned":
            selected = boundary
        elif arm == "shuffled":
            selected = np.zeros(len(edges), dtype=bool)
            count = int(boundary.sum())
            if count:
                selected[rng.choice(len(edges), size=count, replace=False)] = True
        elif arm == "none":
            selected = np.zeros(len(edges), dtype=bool)
        else:
            raise ValueError(arm)

        weights = np.where(selected, 0.12, 1.0)
        flux = weights * (x[ej] - x[ei])
        divergence = np.zeros(n)
        np.add.at(divergence, ei, flux)
        np.add.at(divergence, ej, -flux)
        x += 0.04 * (diffusion * divergence + x - x**3)

    final = x[ei] * x[ej] < 0
    union = int(np.sum(initial | final))
    return {
        "final_boundary_edges": int(final.sum()),
        "boundary_fraction": float(final.mean()),
        "initial_final_jaccard": (
            int(np.sum(initial & final)) / union if union else 1.0
        ),
        "mean_absolute_state": float(np.mean(np.abs(x))),
    }


def main():
    settings = ((2, 8), (3, 4), (4, 3))
    arms = ("aligned", "shuffled", "none")
    results = []
    for dimension, side in settings:
        for arm in arms:
            runs = [run_one(dimension, side, seed, arm)
                    for seed in range(100)]
            keys = ("final_boundary_edges", "boundary_fraction",
                    "initial_final_jaccard", "mean_absolute_state")
            results.append({
                "dimension": f"{dimension}D",
                "side": side,
                "nodes": side ** dimension,
                "edges": side ** dimension * dimension,
                "arm": arm,
                "means": {k: float(np.mean([r[k] for r in runs])) for k in keys},
                "stds": {k: float(np.std([r[k] for r in runs])) for k in keys},
            })
    print(json.dumps({"status": "PASS", "results": results}, indent=2))


if __name__ == "__main__":
    main()

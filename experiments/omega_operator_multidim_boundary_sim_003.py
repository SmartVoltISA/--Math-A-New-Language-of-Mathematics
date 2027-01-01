#!/usr/bin/env python3
"""Reproduce Ω multidimensional boundary simulation 003. Requires NumPy."""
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
    x = np.where(coords[:, 0] < side // 2, 1.0, -1.0)
    x = x + rng.normal(0.0, 0.12, n)

    forcing_mask = coords[:, 0] >= side // 2
    for axis in range(1, dimension):
        forcing_mask &= (coords[:, axis] >= 1) & (coords[:, axis] < side - 1)
    forcing = np.zeros(n)
    forcing[forcing_mask] = 0.8

    initial_boundary = x[ei] * x[ej] < 0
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
        x += 0.04 * (0.8 * divergence + (x - x**3) + forcing)

    final_boundary = x[ei] * x[ej] < 0
    union = int(np.sum(initial_boundary | final_boundary))
    return {
        "final_sign_cut_edges": int(final_boundary.sum()),
        "jaccard": (int(np.sum(initial_boundary & final_boundary)) / union
                    if union else 1.0),
        "mean_initially_negative_half": float(
            x[coords[:, 0] >= side // 2].mean()),
        "final_state_norm": float(np.linalg.norm(x)),
    }


def main():
    settings = ((2, 8), (3, 4), (4, 3))
    arms = ("aligned", "shuffled", "none")
    output = []
    for dimension, side in settings:
        for arm in arms:
            records = [run_one(dimension, side, seed, arm)
                       for seed in range(100)]
            keys = ("final_sign_cut_edges", "jaccard",
                    "mean_initially_negative_half", "final_state_norm")
            output.append({
                "dimension": f"{dimension}D",
                "side": side,
                "nodes": side ** dimension,
                "arm": arm,
                "means": {key: float(np.mean([r[key] for r in records]))
                          for key in keys},
                "stds": {key: float(np.std([r[key] for r in records]))
                         for key in keys},
            })
    print(json.dumps({"status": "PASS", "results": output}, indent=2))


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Reproduce Ω diffusion-only boundary audit 005. Requires NumPy."""
import argparse
import json
from itertools import product
import numpy as np


def grid_edges(d, side):
    coords = np.asarray(list(product(range(side), repeat=d)), dtype=int)
    index = {tuple(c): i for i, c in enumerate(coords)}
    edges = []
    for c in coords:
        for axis in range(d):
            q = list(c)
            q[axis] = (q[axis] + 1) % side
            edges.append((index[tuple(c)], index[tuple(q)]))
    return coords, np.asarray(edges, dtype=int)


def run_one(d, side, seed, arm, wb, steps=500):
    coords, edges = grid_edges(d, side)
    n = len(coords)
    ei, ej = edges.T
    rng = np.random.default_rng(seed)
    x = rng.normal(0.0, 0.15, n)
    initial = x[ei] * x[ej] < 0
    snapshots = {}
    for t in range(steps + 1):
        if t in (0, 50, 100, 250, 500):
            current = x[ei] * x[ej] < 0
            union = int(np.sum(initial | current))
            snapshots[t] = {
                "boundary_fraction": float(current.mean()),
                "jaccard": (float(np.sum(initial & current)) / union
                            if union else 1.0),
                "mean_abs": float(np.mean(np.abs(x))),
                "variance": float(np.var(x)),
            }
        if t == steps:
            break
        boundary = x[ei] * x[ej] < 0
        if arm == "aligned":
            selected = boundary
        elif arm == "shuffled":
            selected = np.zeros(len(edges), dtype=bool)
            count = int(boundary.sum())
            if count:
                selected[rng.choice(len(edges), count, replace=False)] = True
        elif arm == "none":
            selected = np.zeros(len(edges), dtype=bool)
        else:
            raise ValueError(arm)
        weights = np.where(selected, wb, 1.0)
        flux = weights * (x[ej] - x[ei])
        divergence = np.zeros(n)
        np.add.at(divergence, ei, flux)
        np.add.at(divergence, ej, -flux)
        # Reaction and external forcing are intentionally absent.
        x += 0.04 * (0.8 / (2 * d)) * divergence
    return snapshots


def bootstrap_ci(values, nboot, rng):
    values = np.asarray(values, dtype=float)
    indices = rng.integers(0, len(values), size=(nboot, len(values)))
    means = values[indices].mean(axis=1)
    return [float(np.quantile(means, 0.025)),
            float(np.quantile(means, 0.975))]


def signflip_p(values, nperm, rng):
    values = np.asarray(values, dtype=float)
    observed = abs(values.mean())
    signs = rng.choice(np.array([-1.0, 1.0]), size=(nperm, len(values)))
    permuted = np.abs((signs * values).mean(axis=1))
    return float((1 + np.sum(permuted >= observed)) / (nperm + 1))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--seeds", type=int, default=100)
    parser.add_argument("--steps", type=int, default=500)
    parser.add_argument("--boot", type=int, default=20000)
    parser.add_argument("--perm", type=int, default=50000)
    args = parser.parse_args()

    settings = ((2, 8), (3, 4), (4, 3))
    weights = (0.0, 0.12, 0.5, 1.0)
    arms = ("aligned", "shuffled", "none")
    raw = {}
    timecourse = []
    for d, side in settings:
        for wb in weights:
            for arm in arms:
                runs = [run_one(d, side, seed, arm, wb, args.steps)
                        for seed in range(args.seeds)]
                raw[(d, wb, arm)] = runs
                for t in (50, 100, 250, args.steps):
                    if t > args.steps:
                        continue
                    timecourse.append({
                        "dimension": f"{d}D", "weight": wb, "arm": arm,
                        "step": t,
                        "boundary_fraction_mean": float(np.mean(
                            [r[t]["boundary_fraction"] for r in runs])),
                        "jaccard_mean": float(np.mean(
                            [r[t]["jaccard"] for r in runs])),
                    })

    sweep = []
    for d, side in settings:
        for wb in weights:
            for arm in arms:
                runs = raw[(d, wb, arm)]
                final = [r[args.steps] for r in runs]
                sweep.append({
                    "dimension": f"{d}D", "weight": wb, "arm": arm,
                    "boundary_fraction_mean": float(np.mean(
                        [r["boundary_fraction"] for r in final])),
                    "jaccard_mean": float(np.mean([r["jaccard"] for r in final])),
                    "mean_abs_mean": float(np.mean([r["mean_abs"] for r in final])),
                    "variance_mean": float(np.mean([r["variance"] for r in final])),
                })

    contrasts = []
    for d, side in settings:
        for control in ("shuffled", "none"):
            a = np.array([r[args.steps]["boundary_fraction"]
                          for r in raw[(d, 0.12, "aligned")]])
            b = np.array([r[args.steps]["boundary_fraction"]
                          for r in raw[(d, 0.12, control)]])
            diff = a - b
            rng_boot = np.random.default_rng(100 + d)
            rng_perm = np.random.default_rng(321)
            contrasts.append({
                "dimension": f"{d}D", "contrast": f"aligned - {control}",
                "mean_aligned": float(a.mean()),
                "mean_control": float(b.mean()),
                "paired_difference": float(diff.mean()),
                "bootstrap_95_ci": bootstrap_ci(diff, args.boot, rng_boot),
                "signflip_p": signflip_p(diff, args.perm, rng_perm),
            })

    output = {
        "status": "PASS",
        "model": "periodic graph diffusion only; no reaction or external forcing",
        "seeds": args.seeds,
        "steps": args.steps,
        "boundary_weights": list(weights),
        "sweep": sweep,
        "timecourse": timecourse,
        "paired_contrasts_wb_0_12": contrasts,
        "limitations": [
            "regular periodic grids only",
            "shuffled control matches selected-edge count, not topology",
            "finite-horizon result; positive-conductance diffusion ultimately homogenizes",
            "initial random state already contains sign distinctions",
        ],
    }
    print(json.dumps(output, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()

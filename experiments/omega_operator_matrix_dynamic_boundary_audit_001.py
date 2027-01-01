#!/usr/bin/env python3
"""Reproduce Ω operator matrix and dynamic-boundary audit 001. Requires NumPy."""
from itertools import product
import json
import numpy as np


def incidence(dimension, side=3):
    coords = list(product(range(side), repeat=dimension))
    index = {c: i for i, c in enumerate(coords)}
    edges = []
    for c in coords:
        u = index[c]
        for axis in range(dimension):
            nxt = list(c)
            nxt[axis] = (nxt[axis] + 1) % side
            edges.append((u, index[tuple(nxt)]))
    B = np.zeros((len(edges), len(coords)))
    for k, (u, v) in enumerate(edges):
        B[k, u], B[k, v] = -1.0, 1.0
    return coords, edges, B


def matrix_audit():
    out = []
    for d in (2, 3, 4):
        coords, edges, B = incidence(d)
        n, m = B.shape[1], B.shape[0]
        O = np.block([[np.zeros((n, n)), B.T], [B, np.zeros((m, m))]])
        rank_b = int(np.linalg.matrix_rank(B, tol=1e-9))
        rank_o = int(np.linalg.matrix_rank(O, tol=1e-8))
        nullity = O.shape[0] - rank_o
        rng = np.random.default_rng(100 + d)
        Q, _ = np.linalg.qr(rng.normal(size=(n, n)))
        T = np.block([[Q, np.zeros((n, m))], [np.zeros((m, n)), np.eye(m)]])
        Op = T.T @ O @ T
        spectral_error = float(np.max(np.abs(
            np.sort(np.linalg.eigvalsh(O)) -
            np.sort(np.linalg.eigvalsh(Op))
        )))
        labels = np.array([c[0] % 2 for c in coords])
        P = np.zeros((n, len(np.unique(labels))))
        for j, label in enumerate(np.unique(labels)):
            P[labels == label, j] = 1.0
        Lc = P.T @ (B.T @ B) @ P
        coarse_zero_modes = int(np.sum(np.abs(np.linalg.eigvalsh(Lc)) < 1e-8))
        assert rank_b == n - 1
        assert rank_o == 2 * (n - 1)
        assert nullity == m - n + 2
        assert np.linalg.matrix_rank(Op, tol=1e-8) == rank_o
        assert spectral_error < 1e-10
        assert coarse_zero_modes == 1
        out.append({
            "dimension": f"{d}D", "nodes": n, "edges": m,
            "rank_B": rank_b, "rank_O": rank_o, "nullity_O": nullity,
            "cycle_space_dimension": m - n + 1,
            "basis_spectrum_max_difference": spectral_error,
            "coarse_zero_modes": coarse_zero_modes,
        })
    return out


def simulate(seed, arm, steps=800):
    n = 80
    rng = np.random.default_rng(seed)
    x = np.ones(n)
    x[n // 2:] = -1.0
    x += rng.normal(0.0, 0.12, n)
    forcing = np.zeros(n)
    forcing[45:65] = 0.8
    i = np.arange(n)
    j = (i + 1) % n
    initial = x[i] * x[j] < 0
    previous = None
    changed = 0
    for _ in range(steps):
        boundary = x[i] * x[j] < 0
        if previous is not None and not np.array_equal(boundary, previous):
            changed += 1
        previous = boundary.copy()
        if arm == "aligned":
            damped = boundary
        elif arm == "shuffled":
            damped = np.zeros(n, dtype=bool)
            count = int(boundary.sum())
            if count:
                damped[rng.choice(n, size=count, replace=False)] = True
        elif arm == "none":
            damped = np.zeros(n, dtype=bool)
        else:
            raise ValueError(arm)
        weights = np.where(damped, 0.12, 1.0)
        edge_flux = weights * (x[j] - x[i])
        divergence = edge_flux - np.roll(edge_flux, 1)
        x += 0.04 * (0.8 * divergence + (x - x**3) + forcing)
    final = x[i] * x[j] < 0
    union = int(np.sum(initial | final))
    return {
        "seed": seed, "arm": arm,
        "final_boundary_edges": int(final.sum()),
        "boundary_jaccard_initial_final": (
            int(np.sum(initial & final)) / union if union else 1.0
        ),
        "boundary_change_steps": changed,
        "mean_driven_region": float(x[45:65].mean()),
        "mean_right_region": float(x[40:].mean()),
        "final_state_norm": float(np.linalg.norm(x)),
    }


def boundary_audit():
    arms = ("aligned", "shuffled", "none")
    rows = [simulate(seed, arm) for seed in range(100) for arm in arms]
    summary = {}
    for arm in arms:
        subset = [r for r in rows if r["arm"] == arm]
        keys = ("final_boundary_edges", "boundary_jaccard_initial_final",
                "boundary_change_steps", "mean_driven_region",
                "mean_right_region", "final_state_norm")
        summary[arm] = {k: float(np.mean([r[k] for r in subset])) for k in keys}
    return summary


def main():
    result = {
        "status": "PASS",
        "matrix_audit": matrix_audit(),
        "boundary_audit_means": boundary_audit(),
        "scope": "finite graph calculation and exploratory synthetic toy model",
    }
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()

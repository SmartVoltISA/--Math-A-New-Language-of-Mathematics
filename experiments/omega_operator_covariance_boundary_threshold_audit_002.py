#!/usr/bin/env python3
"""Reproduce Ω operator covariance and boundary-threshold audit 002. NumPy required."""
import json
import numpy as np


def incidence(d, side=3):
    coords = list(np.ndindex(*(side for _ in range(d))))
    index = {c: i for i, c in enumerate(coords)}
    edges = []
    for c in coords:
        for axis in range(d):
            q = list(c)
            q[axis] = (q[axis] + 1) % side
            edges.append((index[c], index[tuple(q)]))
    B = np.zeros((len(edges), len(coords)))
    for k, (u, v) in enumerate(edges):
        B[k, u], B[k, v] = -1.0, 1.0
    return B


def covariance_audit():
    rows = []
    for d in (2, 3, 4):
        B = incidence(d)
        n, m = B.shape[1], B.shape[0]
        O = np.block([[np.zeros((n, n)), B.T], [B, np.zeros((m, m))]])
        scales = np.geomspace(0.4, 2.5, n + m)
        S = np.diag(scales)
        Op = np.diag(1.0 / scales) @ O @ S
        eig0 = np.sort(np.linalg.eigvals(O).real)
        eig1 = np.sort(np.linalg.eigvals(Op).real)
        error = float(np.max(np.abs(eig0 - eig1)))
        rank0 = int(np.linalg.matrix_rank(O, tol=1e-8))
        rank1 = int(np.linalg.matrix_rank(Op, tol=1e-8))
        assert rank0 == rank1 == 2 * (n - 1)
        assert error < 1e-10
        rows.append({"dimension": f"{d}D", "rank_before": rank0,
                     "rank_after": rank1, "nullity": n + m - rank0,
                     "max_spectral_difference": error})
    return rows


def simulate(seed, mode, threshold=1.5, steps=800):
    n = 80
    rng = np.random.default_rng(seed)
    x = np.ones(n)
    x[n // 2:] = -1.0
    x += rng.normal(0.0, 0.12, n)
    forcing = np.zeros(n)
    forcing[45:65] = 0.8
    i = np.arange(n)
    j = (i + 1) % n
    initial_boundary = x[i] * x[j] < 0
    previous_sign = initial_boundary.copy()

    for _ in range(steps):
        sign = x[i] * x[j] < 0
        gradient = np.abs(x[j] - x[i])
        if mode == "sign":
            selected = sign
        elif mode == "gradient":
            selected = gradient > threshold
        elif mode == "lagged":
            selected = previous_sign.copy()
        elif mode == "shuffled":
            selected = np.zeros(n, dtype=bool)
            count = int(sign.sum())
            if count:
                selected[rng.choice(n, size=count, replace=False)] = True
        elif mode == "none":
            selected = np.zeros(n, dtype=bool)
        else:
            raise ValueError(mode)
        previous_sign = sign.copy()
        weights = np.where(selected, 0.12, 1.0)
        flux = weights * (x[j] - x[i])
        divergence = flux - np.roll(flux, 1)
        x += 0.04 * (0.8 * divergence + (x - x**3) + forcing)

    final_boundary = x[i] * x[j] < 0
    union = int(np.sum(initial_boundary | final_boundary))
    return {
        "final_sign_boundary_edges": int(final_boundary.sum()),
        "jaccard": (int(np.sum(initial_boundary & final_boundary)) / union
                    if union else 1.0),
        "right_half_mean": float(x[40:].mean()),
        "selected_gradient_edges": int(np.sum(np.abs(x[j] - x[i]) > threshold))
            if mode == "gradient" else None,
    }


def threshold_audit():
    thresholds = (0.2, 0.5, 0.8, 1.2, 1.5, 1.6, 1.7, 1.8, 1.9, 2.2)
    rows = []
    for threshold in thresholds:
        results = [simulate(seed, "gradient", threshold) for seed in range(100)]
        rows.append({
            "threshold": threshold,
            "mean_final_sign_boundary_edges": float(np.mean(
                [r["final_sign_boundary_edges"] for r in results])),
            "mean_right_half_state": float(np.mean(
                [r["right_half_mean"] for r in results])),
            "mean_selected_gradient_edges": float(np.mean(
                [r["selected_gradient_edges"] for r in results])),
        })
    return rows


def rule_comparison():
    specs = (("sign", 0.0), ("lagged", 0.0), ("gradient", 1.5),
             ("gradient", 1.9), ("shuffled", 0.0), ("none", 0.0))
    rows = []
    for mode, threshold in specs:
        results = [simulate(seed, mode, threshold) for seed in range(100)]
        rows.append({
            "rule": mode if mode != "gradient" else f"gradient_{threshold}",
            "mean_final_sign_boundary_edges": float(np.mean(
                [r["final_sign_boundary_edges"] for r in results])),
            "mean_jaccard": float(np.mean([r["jaccard"] for r in results])),
            "mean_right_half_state": float(np.mean(
                [r["right_half_mean"] for r in results])),
        })
    return rows


def main():
    print(json.dumps({
        "status": "PASS",
        "covariance_audit": covariance_audit(),
        "threshold_sweep": threshold_audit(),
        "boundary_rule_comparison": rule_comparison(),
        "scope": "finite matrix calculation and exploratory synthetic model",
    }, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()

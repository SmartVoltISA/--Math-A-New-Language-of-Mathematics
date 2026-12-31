#!/usr/bin/env python3
"""Ω-GEOMETRY Observer v1.2: heterogeneous noisy observers and cost-aware design.

Each observer measures the orthogonal projection of x in R^4 onto a 3D
hyperplane. Noise is independent, zero-mean, isotropic within an observer,
with standard deviation sigma. Costs are positive arbitrary units.
"""
from __future__ import annotations
from dataclasses import dataclass
from typing import Sequence
import itertools
import math
import numpy as np

@dataclass(frozen=True)
class Observer:
    normal: tuple[float, float, float, float]
    sigma: float = 1.0
    cost: float = 1.0
    name: str = "observer"

    def validated_normal(self) -> np.ndarray:
        n = np.asarray(self.normal, dtype=float)
        if n.shape != (4,) or not np.all(np.isfinite(n)):
            raise ValueError("normal must contain four finite values")
        norm = float(np.linalg.norm(n))
        if norm <= 1e-12:
            raise ValueError("normal must be nonzero")
        if not math.isfinite(self.sigma) or self.sigma <= 0:
            raise ValueError("sigma must be finite and positive")
        if not math.isfinite(self.cost) or self.cost <= 0:
            raise ValueError("cost must be finite and positive")
        return n / norm

def projection_basis(normal: Sequence[float]) -> np.ndarray:
    """Return a 3x4 orthonormal row basis perpendicular to normal."""
    n = np.asarray(normal, dtype=float)
    if n.shape != (4,) or not np.all(np.isfinite(n)):
        raise ValueError("normal must contain four finite values")
    norm = np.linalg.norm(n)
    if norm <= 1e-12:
        raise ValueError("normal must be nonzero")
    n = n / norm
    _, _, vh = np.linalg.svd(n.reshape(1, 4), full_matrices=True)
    return vh[1:, :]

def information_matrix(observers: Sequence[Observer]) -> np.ndarray:
    """F = sum_i P_i^T P_i / sigma_i^2."""
    F = np.zeros((4, 4), dtype=float)
    for obs in observers:
        n = obs.validated_normal()
        P = projection_basis(n)
        F += (P.T @ P) / (obs.sigma ** 2)
    return (F + F.T) * 0.5

def diagnostics(observers: Sequence[Observer], tol: float = 1e-10) -> dict:
    if not observers:
        return {"rank": 0, "eigenvalues": [0.0]*4, "sigma": [0.0]*4,
                "lambda_min": 0.0, "condition": math.inf, "cost": 0.0}
    eig = np.maximum(np.linalg.eigvalsh(information_matrix(observers)), 0.0)[::-1]
    svals = np.sqrt(eig)
    threshold = max(float(svals[0]), 1.0) * tol
    rank = int(np.sum(svals > threshold))
    condition = float(svals[0] / svals[-1]) if rank == 4 else math.inf
    return {"rank": rank, "eigenvalues": eig.tolist(), "sigma": svals.tolist(),
            "lambda_min": float(eig[-1]), "condition": condition,
            "cost": float(sum(o.cost for o in observers))}

def measure(x: Sequence[float], obs: Observer, noise: Sequence[float] | None = None) -> np.ndarray:
    x = np.asarray(x, dtype=float)
    if x.shape != (4,):
        raise ValueError("x must have four coordinates")
    P = projection_basis(obs.validated_normal())
    e = np.zeros(3) if noise is None else np.asarray(noise, dtype=float)
    if e.shape != (3,):
        raise ValueError("noise must have three coordinates")
    return P @ x + e

def reconstruct(observers: Sequence[Observer], measurements: Sequence[Sequence[float]]) -> np.ndarray:
    if len(observers) != len(measurements) or not observers:
        raise ValueError("provide one measurement per observer")
    blocks, values = [], []
    for obs, y in zip(observers, measurements):
        if obs.sigma <= 0 or not math.isfinite(obs.sigma):
            raise ValueError("sigma must be finite and positive")
        P = projection_basis(obs.validated_normal())
        y = np.asarray(y, dtype=float)
        if y.shape != (3,):
            raise ValueError("each measurement must have three coordinates")
        blocks.append(P / obs.sigma)
        values.append(y / obs.sigma)
    A, b = np.vstack(blocks), np.concatenate(values)
    if np.linalg.matrix_rank(A) < 4:
        raise ValueError("system is not identifiable (rank < 4)")
    xhat, *_ = np.linalg.lstsq(A, b, rcond=None)
    return xhat

def candidate_normals(grid_radius: int = 2) -> list[tuple[int, int, int, int]]:
    if grid_radius < 1:
        raise ValueError("grid_radius must be >= 1")
    vals = []
    for v in itertools.product(range(-grid_radius, grid_radius+1), repeat=4):
        if v == (0, 0, 0, 0):
            continue
        if next(z for z in v if z != 0) < 0:
            continue
        g = 0
        for z in v:
            g = math.gcd(g, abs(z))
        if g == 1:
            vals.append(tuple(v))
    return sorted(vals)

def adaptive_select(initial: Sequence[Observer], grid_radius: int = 2,
                    max_observers: int = 5, budget: float = math.inf,
                    target_lambda_min: float = 1.0,
                    min_relative_gain: float = 1e-9) -> tuple[list[Observer], list[dict]]:
    """Greedily maximize increase in lambda_min(F) per unit cost."""
    chosen = list(initial)
    if max_observers < len(chosen):
        raise ValueError("max_observers is below initial observer count")
    if budget < sum(o.cost for o in chosen):
        raise ValueError("budget is below initial observer cost")
    history = []
    while len(chosen) < max_observers:
        before = diagnostics(chosen)
        if before["lambda_min"] >= target_lambda_min:
            break
        best = None
        for normal in candidate_normals(grid_radius):
            for sigma, cost in ((0.5, 1.0), (1.0, 1.0), (2.0, 1.0),
                                (0.5, 2.0), (1.0, 2.0), (2.0, 2.0)):
                if before["cost"] + cost > budget + 1e-12:
                    continue
                cand = Observer(tuple(float(z) for z in normal), sigma, cost, "candidate")
                after = diagnostics(chosen + [cand])
                gain = after["lambda_min"] - before["lambda_min"]
                score = gain / cost
                key = (score, after["lambda_min"],
                       -after["condition"] if math.isfinite(after["condition"]) else -math.inf,
                       tuple(-z for z in normal), -sigma, -cost)
                if best is None or key > best[0]:
                    best = (key, cand, after, gain, score)
        if best is None:
            history.append({"stop": "budget_or_no_candidates", **before})
            break
        _, cand, after, gain, score = best
        relative = gain / max(before["lambda_min"], 1e-15)
        if gain <= 0 or (before["lambda_min"] > 0 and relative < min_relative_gain):
            history.append({"stop": "insufficient_gain", **before})
            break
        chosen.append(cand)
        history.append({"added_normal": cand.normal, "sigma": cand.sigma,
                        "cost_added": cand.cost, "gain_lambda_min": gain,
                        "gain_per_cost": score, "relative_gain": relative,
                        "rank": after["rank"], "condition": after["condition"],
                        "lambda_min": after["lambda_min"], "total_cost": after["cost"]})
    return chosen, history

def _raises(fn):
    try:
        fn()
    except (ValueError, np.linalg.LinAlgError):
        return True
    return False

def self_test() -> tuple[int, list[str]]:
    passed, failures = 0, []
    def check(name, fn):
        nonlocal passed
        try:
            assert fn()
            passed += 1
        except Exception as exc:
            failures.append(f"{name}: {exc}")
    check("basis shape", lambda: projection_basis((1,2,3,4)).shape == (3,4))
    check("basis orthonormal", lambda: np.allclose(projection_basis((1,2,3,4)) @ projection_basis((1,2,3,4)).T, np.eye(3)))
    check("basis annihilates normal", lambda: np.linalg.norm(projection_basis((1,2,3,4)) @ np.array([1,2,3,4])) < 1e-10)
    check("single observer rank 3", lambda: diagnostics([Observer((1,0,0,0))])["rank"] == 3)
    check("single observer infinite condition", lambda: math.isinf(diagnostics([Observer((1,0,0,0))])["condition"]))
    check("two distinct normals rank 4", lambda: diagnostics([Observer((1,0,0,0)), Observer((0,0,0,1))])["rank"] == 4)
    check("duplicate normals rank 3", lambda: diagnostics([Observer((1,0,0,0)), Observer((1,0,0,0))])["rank"] == 3)
    check("sigma scaling information", lambda: np.isclose(diagnostics([Observer((1,0,0,0), sigma=2)])["sigma"][0], 0.5))
    check("cost sum", lambda: diagnostics([Observer((1,0,0,0), cost=2), Observer((0,0,0,1), cost=3)])["cost"] == 5)
    check("zero normal rejected", lambda: _raises(lambda: Observer((0,0,0,0)).validated_normal()))
    check("negative sigma rejected", lambda: _raises(lambda: Observer((1,0,0,0), sigma=-1).validated_normal()))
    check("zero cost rejected", lambda: _raises(lambda: Observer((1,0,0,0), cost=0).validated_normal()))
    check("measurement dimension", lambda: measure([1,2,3,4], Observer((0,0,0,1))).shape == (3,))
    check("bad measurement noise rejected", lambda: _raises(lambda: measure([1,2,3,4], Observer((0,0,0,1)), [1,2])))
    check("exact reconstruction", lambda: np.linalg.norm(reconstruct([Observer((1,0,0,0)), Observer((0,0,0,1))], [measure([1,2,3,4], Observer((1,0,0,0))), measure([1,2,3,4], Observer((0,0,0,1)))]) - [1,2,3,4]) < 1e-10)
    check("rank deficient reconstruction rejected", lambda: _raises(lambda: reconstruct([Observer((1,0,0,0))], [np.zeros(3)])))
    check("grid excludes zero", lambda: (0,0,0,0) not in candidate_normals(1))
    check("grid canonical sign", lambda: all(next(z for z in n if z) > 0 for n in candidate_normals(1)))
    check("grid primitive", lambda: all(math.gcd(math.gcd(math.gcd(abs(n[0]),abs(n[1])),abs(n[2])),abs(n[3])) == 1 for n in candidate_normals(2)))
    check("adaptive completes rank", lambda: diagnostics(adaptive_select([Observer((1,0,0,0))], max_observers=3, budget=3)[0])["rank"] == 4)
    check("adaptive respects budget", lambda: diagnostics(adaptive_select([Observer((1,0,0,0), cost=1)], max_observers=5, budget=2.5)[0])["cost"] <= 2.5 + 1e-12)
    check("adaptive reaches target", lambda: diagnostics(adaptive_select([Observer((1,0,0,0))], max_observers=4, budget=4, target_lambda_min=0.1)[0])["lambda_min"] >= 0.1)
    check("adaptive max count", lambda: len(adaptive_select([Observer((1,0,0,0))], max_observers=2, budget=5)[0]) <= 2)
    check("higher noise lower information", lambda: diagnostics([Observer((1,0,0,0), sigma=2)])["lambda_min"] <= diagnostics([Observer((1,0,0,0), sigma=1)])["lambda_min"])
    check("WLS finite output", lambda: np.all(np.isfinite(reconstruct([Observer((1,0,0,0)), Observer((0,0,0,1))], [np.ones(3), np.ones(3)]))))
    check("invalid x rejected", lambda: _raises(lambda: measure([1,2,3], Observer((1,0,0,0)))))
    check("invalid grid rejected", lambda: _raises(lambda: candidate_normals(0)))
    check("budget below initial rejected", lambda: _raises(lambda: adaptive_select([Observer((1,0,0,0), cost=2)], budget=1)))
    return passed, failures

def demo() -> dict:
    initial = [Observer((1,0,0,0), 1.0, 1.0, "initial")]
    selected, history = adaptive_select(initial, grid_radius=2, max_observers=4,
                                        budget=5.0, target_lambda_min=0.5)
    x = np.array([1.25, -2.0, 0.75, 3.5])
    ys = [measure(x, o, [0.001, -0.002, 0.0015]) for o in selected]
    estimate = reconstruct(selected, ys)
    return {"selected": selected, "history": history, "before": diagnostics(initial),
            "after": diagnostics(selected), "x": x, "estimate": estimate,
            "error": float(np.linalg.norm(estimate-x))}

if __name__ == "__main__":
    passed, failures = self_test()
    print(f"tests: {passed} passed, {len(failures)} failed")
    for failure in failures: print(failure)
    result = demo()
    print("before:", result["before"])
    print("after:", result["after"])
    print("selected:", [(o.normal, o.sigma, o.cost) for o in result["selected"]])
    print("reconstruction_error:", result["error"])

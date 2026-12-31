import itertools
import numpy as np


def basis_from_normal(normal):
    n = np.asarray(normal, dtype=float)
    if n.shape != (4,) or not np.all(np.isfinite(n)) or np.linalg.norm(n) == 0:
        raise ValueError("normal must be a finite nonzero 4-vector")
    n = n / np.linalg.norm(n)
    _, _, vh = np.linalg.svd(n.reshape(1, 4), full_matrices=True)
    return vh[1:, :]


def make_observer(normal, cov, name=""):
    cov = np.asarray(cov, dtype=float)
    if cov.shape != (3, 3) or not np.allclose(cov, cov.T, atol=1e-10):
        raise ValueError("covariance must be symmetric 3x3")
    if not np.all(np.isfinite(cov)):
        raise ValueError("covariance must be finite")
    np.linalg.cholesky(cov)
    return {"P": basis_from_normal(normal), "cov": cov, "name": name}


def design(observers, ids=None):
    ids = list(range(len(observers))) if ids is None else list(ids)
    return np.vstack([
        np.linalg.solve(np.linalg.cholesky(observers[i]["cov"]), observers[i]["P"])
        for i in ids
    ])


def fit(observers, ys, ids):
    A, b = [], []
    for i in ids:
        L = np.linalg.cholesky(observers[i]["cov"])
        A.append(np.linalg.solve(L, observers[i]["P"]))
        b.append(np.linalg.solve(L, ys[i]))
    A, b = np.vstack(A), np.concatenate(b)
    if np.linalg.matrix_rank(A, tol=1e-9) < 4:
        raise ValueError("rank-deficient retained observers")
    x = np.linalg.lstsq(A, b, rcond=None)[0]
    residual = b - A @ x
    return x, float(residual @ residual), A


def detector(observers, ys, max_faults=2, penalty=12.0,
             margin_required=3.0, fault_threshold=11.345):
    """Compare healthy/one-/two-fault subsets; abstain when evidence is weak."""
    if len(observers) != len(ys) or not observers:
        return {"status": "INSUFFICIENT_EVIDENCE", "reason": "invalid observation set"}
    n = len(observers)
    candidates = []
    for k in range(min(max_faults, n) + 1):
        for excluded in itertools.combinations(range(n), k):
            kept = [i for i in range(n) if i not in excluded]
            try:
                x, score, A = fit(observers, ys, kept)
            except (ValueError, np.linalg.LinAlgError):
                continue
            total = score + penalty * k
            excluded_res = {}
            for j in excluded:
                r = np.asarray(ys[j]) - observers[j]["P"] @ x
                S = observers[j]["cov"] + observers[j]["P"] @ np.linalg.solve(
                    A.T @ A, observers[j]["P"].T
                )
                excluded_res[j] = float(r @ np.linalg.solve(S, r))
            candidates.append({
                "excluded": excluded, "x": x, "score": score,
                "total": total, "excluded_res": excluded_res,
                "rank": int(np.linalg.matrix_rank(A))
            })
    if not candidates:
        return {"status": "INSUFFICIENT_EVIDENCE",
                "reason": "no full-rank retained subset", "candidates": []}
    candidates.sort(key=lambda c: (c["total"], len(c["excluded"]), c["excluded"]))
    best = candidates[0]
    second = candidates[1] if len(candidates) > 1 else None
    gap = float("inf") if second is None else second["total"] - best["total"]
    if best["excluded"]:
        if gap < margin_required or any(
            v < fault_threshold for v in best["excluded_res"].values()
        ):
            return {"status": "INSUFFICIENT_EVIDENCE",
                    "reason": "fault hypothesis not sufficiently separated",
                    "best": best, "margin": gap, "candidates": candidates}
        return {"status": "FAULT_ISOLATED", "excluded": best["excluded"],
                "x": best["x"], "margin": gap, "best": best,
                "candidates": candidates}
    return {"status": "HEALTHY", "x": best["x"], "margin": gap,
            "best": best, "candidates": candidates}


def simulate(seed=20270106, trials=600, n=6):
    rng = np.random.default_rng(seed)
    clean_fp = single_ok = single_n = double_ok = double_n = abstain_clean = 0
    for _ in range(trials):
        normals = rng.normal(size=(n, 4))
        observers = []
        for i, normal in enumerate(normals):
            M = rng.normal(size=(3, 3))
            cov = M @ M.T * 0.025 + np.eye(3) * 0.08
            observers.append(make_observer(normal, cov, f"o{i}"))
        if any(np.linalg.matrix_rank(
            design(observers, [j for j in range(n) if j not in ex]), tol=1e-9
        ) < 4 for ex in itertools.combinations(range(n), 2)):
            continue
        x = rng.normal(size=4)
        ys = [o["P"] @ x + rng.multivariate_normal(np.zeros(3), o["cov"])
              for o in observers]
        clean = detector(observers, ys)
        clean_fp += clean["status"] == "FAULT_ISOLATED"
        abstain_clean += clean["status"] == "INSUFFICIENT_EVIDENCE"
        ys1 = [y.copy() for y in ys]
        j = int(rng.integers(n))
        ys1[j] += rng.normal(size=3) * 2.5
        out1 = detector(observers, ys1)
        single_n += 1
        single_ok += out1["status"] == "FAULT_ISOLATED" and out1.get("excluded") == (j,)
        ys2 = [y.copy() for y in ys]
        pair = tuple(sorted(rng.choice(n, 2, replace=False).tolist()))
        for q in pair:
            ys2[q] += rng.normal(size=3) * 2.5
        out2 = detector(observers, ys2)
        double_n += 1
        double_ok += out2["status"] == "FAULT_ISOLATED" and out2.get("excluded") == pair
    return {
        "eligible_geometry_trials": single_n,
        "clean_false_isolation": int(clean_fp),
        "clean_abstentions": int(abstain_clean),
        "single_fault_exact_isolation": int(single_ok),
        "single_fault_trials": single_n,
        "double_fault_exact_isolation": int(double_ok),
        "double_fault_trials": double_n
    }


def self_tests():
    normals = np.vstack([np.eye(4), [[1, 1, 1, 1], [1, -1, 1, -1]]])[:6]
    observers = [make_observer(v, np.eye(3) * 0.01, f"o{i}")
                 for i, v in enumerate(normals)]
    x = np.array([0.4, -1.2, 2.0, 0.7])
    ys = [o["P"] @ x for o in observers]
    assert detector(observers, ys)["status"] == "HEALTHY"
    ys1 = [y.copy() for y in ys]
    ys1[2] += np.array([2., -2., 3.])
    d1 = detector(observers, ys1)
    assert d1["status"] == "FAULT_ISOLATED" and d1["excluded"] == (2,)
    ys2 = [y.copy() for y in ys]
    ys2[1] += np.array([2., -2., 3.])
    ys2[4] += np.array([-3., 2., 2.])
    d2 = detector(observers, ys2)
    assert d2["status"] == "FAULT_ISOLATED" and d2["excluded"] == (1, 4)
    repeated = [observers[0]] * 3
    assert detector(repeated, [ys[0]] * 3)["status"] == "INSUFFICIENT_EVIDENCE"
    xnew = np.array([-2., 0.5, 1.3, 2.2])
    ynew = [o["P"] @ xnew for o in observers]
    dc = detector(observers, ynew)
    assert dc["status"] == "HEALTHY" and np.linalg.norm(dc["x"] - xnew) < 1e-8
    return 5


if __name__ == "__main__":
    print("SELF_TESTS", self_tests())
    print("MONTE_CARLO", simulate())

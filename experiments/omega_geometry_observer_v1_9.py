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
    if cov.shape != (3, 3) or not np.all(np.isfinite(cov)):
        raise ValueError("covariance must be finite 3x3")
    if not np.allclose(cov, cov.T, atol=1e-10):
        raise ValueError("covariance must be symmetric")
    np.linalg.cholesky(cov)
    return {"P": basis_from_normal(normal), "cov": cov, "name": name}


def fit(observers, ys, ids):
    aa, bb = [], []
    for i in ids:
        L = np.linalg.cholesky(observers[i]["cov"])
        aa.append(np.linalg.solve(L, observers[i]["P"]))
        bb.append(np.linalg.solve(L, np.asarray(ys[i], dtype=float)))
    A, b = np.vstack(aa), np.concatenate(bb)
    if np.linalg.matrix_rank(A, tol=1e-9) < 4:
        raise ValueError("rank deficient retained observers")
    x = np.linalg.lstsq(A, b, rcond=None)[0]
    return x, float(np.linalg.norm(b - A @ x) ** 2), A


def detector(observers, ys, max_faults=3, penalty=12.0,
             margin_required=3.0, fault_threshold=11.345,
             adequacy_threshold=25.0):
    """Bounded subset detector with explicit model-boundary warning."""
    n = len(observers)
    if n != len(ys) or n < 3:
        return {"status": "INSUFFICIENT_EVIDENCE", "reason": "invalid observation count"}
    candidates = []
    for k in range(min(max_faults, n - 2) + 1):
        for excluded in itertools.combinations(range(n), k):
            kept = [i for i in range(n) if i not in excluded]
            try:
                x, score, A = fit(observers, ys, kept)
            except (ValueError, np.linalg.LinAlgError):
                continue
            excluded_res = {}
            for j in excluded:
                r = np.asarray(ys[j], dtype=float) - observers[j]["P"] @ x
                S = observers[j]["cov"] + observers[j]["P"] @ np.linalg.solve(
                    A.T @ A, observers[j]["P"].T)
                excluded_res[j] = float(r @ np.linalg.solve(S, r))
            candidates.append({
                "excluded": excluded, "x": x, "score": score,
                "total": score + penalty * k,
                "excluded_res": excluded_res,
                "rank": int(np.linalg.matrix_rank(A))
            })
    if not candidates:
        return {"status": "INSUFFICIENT_EVIDENCE", "reason": "no full-rank hypothesis"}
    candidates.sort(key=lambda c: (c["total"], len(c["excluded"]), c["excluded"]))
    best = candidates[0]
    second = candidates[1] if len(candidates) > 1 else None
    gap = float("inf") if second is None else second["total"] - best["total"]
    if best["excluded"] and (gap < margin_required or
        any(v < fault_threshold for v in best["excluded_res"].values())):
        return {"status": "INSUFFICIENT_EVIDENCE",
                "reason": "fault hypothesis not sufficiently separated",
                "best": best, "margin": gap}
    dof = max(1, 3 * (n - len(best["excluded"])) - 4)
    reduced_score = best["score"] / dof
    if reduced_score > adequacy_threshold:
        return {"status": "MODEL_INADEQUATE",
                "reason": "retained observations remain inconsistent",
                "best": best, "reduced_score": reduced_score}
    if len(best["excluded"]) == max_faults:
        return {"status": "FAULT_COUNT_LIMIT_REACHED",
                "reason": "best hypothesis lies at supported fault-count boundary; more faults may be present",
                "best": best, "reduced_score": reduced_score}
    return {"status": "FAULT_ISOLATED" if best["excluded"] else "HEALTHY",
            "excluded": best["excluded"], "best": best,
            "margin": gap, "reduced_score": reduced_score}


def choose_next_observer(existing_normals, candidate_normals):
    """Rank candidate observer orientations by weakest-direction improvement."""
    if not candidate_normals:
        raise ValueError("candidate_normals must not be empty")
    current = np.vstack([basis_from_normal(n) for n in existing_normals])
    ranked = []
    for index, normal in enumerate(candidate_normals):
        A = np.vstack([current, basis_from_normal(normal)])
        singular = np.linalg.svd(A, compute_uv=False)
        smallest = float(singular[-1])
        logdet = float(np.linalg.slogdet(A.T @ A + 1e-9 * np.eye(4))[1])
        ranked.append({"index": index, "min_singular": smallest, "logdet": logdet})
    ranked.sort(key=lambda r: (r["min_singular"], r["logdet"]), reverse=True)
    return {"selected": ranked[0], "ranking": ranked}


def self_tests():
    normals = np.vstack([np.eye(4), [[1, 1, 1, 1], [1, -1, 1, -1], [1, 2, -1, 2]]])
    observers = [make_observer(n, np.eye(3) * 0.02, f"o{i}")
                 for i, n in enumerate(normals)]
    x = np.array([0.4, -1.2, 2.0, 0.7])
    ys = [o["P"] @ x for o in observers]
    assert detector(observers, ys)["status"] == "HEALTHY"
    one = [v.copy() for v in ys]; one[2] += np.array([2., -2., 3.])
    d1 = detector(observers, one)
    assert d1["status"] == "FAULT_ISOLATED" and d1["excluded"] == (2,)
    two = [v.copy() for v in ys]
    two[1] += np.array([2., -2., 3.]); two[4] += np.array([-3., 2., 2.])
    d2 = detector(observers, two)
    assert d2["status"] == "FAULT_ISOLATED" and d2["excluded"] == (1, 4)
    three = [v.copy() for v in ys]
    for j in (0, 2, 5): three[j] += np.array([2., -2., 3.])
    assert detector(observers, three)["status"] == "FAULT_COUNT_LIMIT_REACHED"
    repeated = [observers[0]] * 3
    assert detector(repeated, [ys[0]] * 3)["status"] == "INSUFFICIENT_EVIDENCE"
    rng = np.random.default_rng(44)
    existing = [rng.normal(size=4) for _ in range(3)]
    pool = [rng.normal(size=4) for _ in range(40)]
    choice = choose_next_observer(existing, pool)
    A0 = np.vstack([basis_from_normal(n) for n in existing])
    A1 = np.vstack([A0, basis_from_normal(pool[choice["selected"]["index"]])])
    assert np.linalg.svd(A1, compute_uv=False)[-1] > np.linalg.svd(A0, compute_uv=False)[-1]
    assert len(choice["ranking"]) == 40
    return 6


if __name__ == "__main__":
    print("SELF_TESTS", self_tests())

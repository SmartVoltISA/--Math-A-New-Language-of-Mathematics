import numpy as np


def basis_from_normal(normal):
    n = np.asarray(normal, dtype=float)
    if n.shape != (4,) or not np.all(np.isfinite(n)) or np.linalg.norm(n) == 0:
        raise ValueError("normal must be finite nonzero 4-vector")
    n = n / np.linalg.norm(n)
    _, _, vh = np.linalg.svd(n.reshape(1, 4), full_matrices=True)
    return vh[1:, :]


def make_observer(normal, cov, name=""):
    cov = np.asarray(cov, dtype=float)
    if cov.shape != (3, 3) or not np.allclose(cov, cov.T, atol=1e-10):
        raise ValueError("covariance must be symmetric 3x3")
    np.linalg.cholesky(cov)
    return {"P": basis_from_normal(normal), "cov": cov, "name": name}


def fit(observers, y, ids):
    aa, bb = [], []
    for i in ids:
        L = np.linalg.cholesky(observers[i]["cov"])
        aa.append(np.linalg.solve(L, observers[i]["P"]))
        bb.append(np.linalg.solve(L, y[i]))
    A, b = np.vstack(aa), np.concatenate(bb)
    if np.linalg.matrix_rank(A, tol=1e-9) < 4:
        raise ValueError("rank deficient")
    x = np.linalg.lstsq(A, b, rcond=None)[0]
    C = np.linalg.inv(A.T @ A)
    return x, C


def temporal_observer(observers, measurements, window=8, threshold=11.345,
                      persistence=0.65):
    """Leave-one-observer-out temporal diagnostics; never auto-removes an observer."""
    n, T = len(observers), len(measurements)
    if n < 3 or T == 0 or any(len(row) != n for row in measurements):
        return {"status": "INSUFFICIENT_EVIDENCE", "reason": "invalid sequence"}
    residuals = np.full((n, T), np.nan)
    states = []
    for t, y in enumerate(measurements):
        try:
            x, _ = fit(observers, y, list(range(n)))
            states.append(x)
        except (ValueError, np.linalg.LinAlgError):
            states.append(None)
        for i in range(n):
            try:
                xloo, Cloo = fit(observers, y, [j for j in range(n) if j != i])
                r = np.asarray(y[i]) - observers[i]["P"] @ xloo
                S = observers[i]["cov"] + observers[i]["P"] @ Cloo @ observers[i]["P"].T
                residuals[i, t] = float(r @ np.linalg.solve(S, r))
            except (ValueError, np.linalg.LinAlgError):
                pass
    reports = []
    for i in range(n):
        valid = residuals[i][np.isfinite(residuals[i])]
        if len(valid) < max(3, min(window, T) // 2):
            reports.append({"observer": i, "status": "INSUFFICIENT_EVIDENCE",
                            "valid": len(valid)})
            continue
        tail = valid[-window:]
        exceed = float(np.mean(tail > threshold))
        full_exceed = float(np.mean(valid > threshold))
        recent = float(np.median(tail))
        early = float(np.median(valid[:max(1, len(valid) // 3)]))
        drift = recent > max(threshold, early * 2.5)
        persistent = exceed >= persistence
        if persistent and drift:
            status = "PERSISTENT_DRIFT"
        elif persistent:
            status = "PERSISTENT_BIAS_OR_FAULT"
        elif np.max(valid) > threshold and full_exceed < persistence:
            status = "TRANSIENT_OUTLIER"
        else:
            status = "NO_FAULT_EVIDENCE"
        reports.append({"observer": i, "status": status,
                        "exceed_fraction": exceed,
                        "recent_median_d2": recent,
                        "early_median_d2": early})
    valid_states = [s for s in states if s is not None]
    changes = [float(np.linalg.norm(b-a))
               for a, b in zip(valid_states, valid_states[1:])]
    state_change = bool(changes and max(changes) > 1.0)
    faulted = [r["observer"] for r in reports if r["status"] in
               ("PERSISTENT_DRIFT", "PERSISTENT_BIAS_OR_FAULT")]
    return {"status": "FAULT_EVIDENCE" if faulted else "OBSERVATION_CONSISTENT",
            "fault_candidates": faulted, "observers": reports,
            "state_change_detected": state_change,
            "state_estimates": states, "loo_d2": residuals.tolist(),
            "note": "Common-mode sensor bias may be observationally equivalent to a real state change without an external reference."}


def campaign(seed=20270107, trials=160, T=24):
    rng = np.random.default_rng(seed)
    counts = {"clean_false_fault": 0, "transient_detected": 0,
              "drift_detected": 0, "state_change_detected": 0}
    for _ in range(trials):
        n = 6
        obs = []
        for i, normal in enumerate(rng.normal(size=(n, 4))):
            M = rng.normal(size=(3, 3))
            cov = M @ M.T * 0.003 + np.eye(3) * 0.02
            obs.append(make_observer(normal, cov, f"o{i}"))
        x0 = rng.normal(size=4)
        seq = []
        for _t in range(T):
            xt = x0 + rng.normal(size=4) * 0.015
            seq.append([o["P"] @ xt + rng.multivariate_normal(np.zeros(3), o["cov"])
                        for o in obs])
        clean = temporal_observer(obs, seq)
        counts["clean_false_fault"] += bool(clean["fault_candidates"])
        trans = [[v.copy() for v in row] for row in seq]
        j, k = int(rng.integers(n)), int(rng.integers(T))
        trans[k][j] += rng.normal(size=3) * 3.0
        rt = temporal_observer(obs, trans)
        counts["transient_detected"] += any(
            r["observer"] == j and r["status"] == "TRANSIENT_OUTLIER"
            for r in rt["observers"])
        drift = [[v.copy() for v in row] for row in seq]
        j2 = int(rng.integers(n))
        direction = rng.normal(size=3); direction /= np.linalg.norm(direction)
        for t in range(T):
            drift[t][j2] += direction * (0.10 * t)
        rd = temporal_observer(obs, drift)
        counts["drift_detected"] += j2 in rd["fault_candidates"]
        changed = []
        dx = rng.normal(size=4) * 1.5
        for t, row in enumerate(seq):
            add = dx if t >= T // 2 else np.zeros(4)
            changed.append([row[i] + obs[i]["P"] @ add for i in range(n)])
        rc = temporal_observer(obs, changed)
        counts["state_change_detected"] += rc["state_change_detected"] and not rc["fault_candidates"]
    return {k: int(v) for k, v in counts.items()} | {"trials": trials}


def self_tests():
    normals = np.vstack([np.eye(4), [[1, 1, 1, 1], [1, -1, 1, -1]]])[:6]
    obs = [make_observer(v, np.eye(3) * 0.02, f"o{i}")
           for i, v in enumerate(normals)]
    rng = np.random.default_rng(77)
    seq = []
    for t in range(20):
        x = np.array([0.1*t, np.sin(t/5), 0.2, -0.1])
        seq.append([o["P"] @ x + rng.multivariate_normal(np.zeros(3), o["cov"])
                    for o in obs])
    assert temporal_observer(obs, seq)["status"] == "OBSERVATION_CONSISTENT"
    trans = [[v.copy() for v in row] for row in seq]
    trans[10][2] += np.array([4., -3., 3.])
    assert temporal_observer(obs, trans)["observers"][2]["status"] == "TRANSIENT_OUTLIER"
    drift = [[v.copy() for v in row] for row in seq]
    for t in range(20):
        drift[t][4] += np.array([0.12*t, 0, 0])
    assert 4 in temporal_observer(obs, drift)["fault_candidates"]
    dx = np.array([2., -1., 1., 0.5])
    common = [[row[i] + (obs[i]["P"] @ dx if t >= 10 else 0)
               for i in range(6)] for t, row in enumerate(seq)]
    rc = temporal_observer(obs, common)
    assert not rc["fault_candidates"] and rc["state_change_detected"]
    return 4


if __name__ == "__main__":
    print("SELF_TESTS", self_tests())
    print("CAMPAIGN", campaign())

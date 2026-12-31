import numpy as np
from omega_geometry_observer_v1_8 import make_observer, temporal_observer


def campaign(seed=20270108, trials=160, T=24):
    rng = np.random.default_rng(seed)
    counts = {
        "clean_false_fault": 0,
        "transient_detected": 0,
        "drift_detected": 0,
        "shared_state_change_detected": 0,
        "single_channel_missing_processed": 0,
        "sparse_timestamp_valid": 0,
    }
    for _ in range(trials):
        n = 6
        observers = []
        for i, normal in enumerate(rng.normal(size=(n, 4))):
            M = rng.normal(size=(3, 3))
            cov = M @ M.T * 0.003 + np.eye(3) * 0.02
            observers.append(make_observer(normal, cov, f"o{i}"))
        x0 = rng.normal(size=4)
        seq = []
        for _t in range(T):
            xt = x0 + rng.normal(size=4) * 0.015
            seq.append([
                o["P"] @ xt + rng.multivariate_normal(np.zeros(3), o["cov"])
                for o in observers
            ])

        clean = temporal_observer(observers, seq)
        counts["clean_false_fault"] += bool(clean["fault_candidates"])

        transient = [[v.copy() for v in row] for row in seq]
        j, k = int(rng.integers(n)), int(rng.integers(T))
        transient[k][j] += rng.normal(size=3) * 3.0
        rt = temporal_observer(observers, transient)
        counts["transient_detected"] += any(
            r["observer"] == j and r["status"] == "TRANSIENT_OUTLIER"
            for r in rt["observers"]
        )

        drift = [[v.copy() for v in row] for row in seq]
        j2 = int(rng.integers(n))
        direction = rng.normal(size=3)
        direction /= np.linalg.norm(direction)
        for t in range(T):
            drift[t][j2] += direction * (0.10 * t)
        rd = temporal_observer(observers, drift)
        counts["drift_detected"] += j2 in rd["fault_candidates"]

        dx = rng.normal(size=4) * 1.5
        changed = [
            [row[i] + (observers[i]["P"] @ dx if t >= T // 2 else 0)
             for i in range(n)]
            for t, row in enumerate(seq)
        ]
        rc = temporal_observer(observers, changed)
        counts["shared_state_change_detected"] += (
            rc["state_change_detected"] and not rc["fault_candidates"]
        )

        missing = [[v.copy() for v in row] for row in seq]
        missing[int(rng.integers(T))][int(rng.integers(n))] = None
        rm = temporal_observer(observers, missing)
        counts["single_channel_missing_processed"] += (
            rm["status"] != "INSUFFICIENT_EVIDENCE"
            and sum(s is not None for s in rm["state_estimates"]) == T
        )

        indices = list(range(0, T, 4))
        sparse = temporal_observer(
            observers, [seq[i] for i in indices], timestamps=indices
        )
        counts["sparse_timestamp_valid"] += (
            sparse["status"] != "INSUFFICIENT_EVIDENCE"
            and len(sparse["timestamps"]) == len(indices)
        )

    return {k: int(v) for k, v in counts.items()} | {"trials": trials}


if __name__ == "__main__":
    print("CAMPAIGN", campaign())

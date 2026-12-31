import itertools
import numpy as np
from omega_geometry_observer_v1_9 import make_observer, detector, fit, basis_from_normal, choose_next_observer


def campaign(trials=200, seed=20270109):
    rng = np.random.default_rng(seed)
    counts = {"clean_nonhealthy": 0, "one_exact": 0, "two_exact": 0,
              "three_boundary": 0, "four_boundary": 0,
              "four_false_isolation": 0, "four_model_inadequate": 0}
    eligible = 0
    for _ in range(trials):
        n = 7
        observers = []
        for i, normal in enumerate(rng.normal(size=(n, 4))):
            M = rng.normal(size=(3, 3))
            cov = M @ M.T * 0.003 + np.eye(3) * 0.02
            observers.append(make_observer(normal, cov, f"o{i}"))
        try:
            for excluded in itertools.combinations(range(n), 3):
                fit(observers, [np.zeros(3)] * n,
                    [i for i in range(n) if i not in excluded])
        except (ValueError, np.linalg.LinAlgError):
            continue
        eligible += 1
        x = rng.normal(size=4)
        ys = [o["P"] @ x + rng.multivariate_normal(np.zeros(3), o["cov"])
              for o in observers]
        clean = detector(observers, ys)
        counts["clean_nonhealthy"] += clean["status"] not in ("HEALTHY", "INSUFFICIENT_EVIDENCE")
        for k, key in ((1, "one_exact"), (2, "two_exact"),
                       (3, "three_boundary"), (4, "four_boundary")):
            trial = [v.copy() for v in ys]
            faulty = tuple(sorted(rng.choice(n, k, replace=False).tolist()))
            for j in faulty:
                trial[j] += rng.normal(size=3) * 2.5
            result = detector(observers, trial)
            if k <= 2:
                counts[key] += result.get("excluded") == faulty
            else:
                counts[key] += result["status"] == "FAULT_COUNT_LIMIT_REACHED"
                if k == 4:
                    counts["four_false_isolation"] += result["status"] == "FAULT_ISOLATED"
                    counts["four_model_inadequate"] += result["status"] == "MODEL_INADEQUATE"
    return {"eligible": eligible, **counts}


def active_selection_campaign(trials=100, candidates_per_trial=60, seed=88):
    rng = np.random.default_rng(seed)
    gains = []
    for _ in range(trials):
        existing = [rng.normal(size=4) for _ in range(3)]
        candidates = [rng.normal(size=4) for _ in range(candidates_per_trial)]
        A0 = np.vstack([basis_from_normal(n) for n in existing])
        before = np.linalg.svd(A0, compute_uv=False)[-1]
        selected = choose_next_observer(existing, candidates)["selected"]["index"]
        A1 = np.vstack([A0, basis_from_normal(candidates[selected])])
        after = np.linalg.svd(A1, compute_uv=False)[-1]
        gains.append(float(after - before))
    return {"trials": trials, "positive_gain": sum(g > 0 for g in gains),
            "mean_gain": float(np.mean(gains)), "min_gain": float(np.min(gains))}


if __name__ == "__main__":
    print("FAULT_CAMPAIGN", campaign())
    print("ACTIVE_SELECTION", active_selection_campaign())

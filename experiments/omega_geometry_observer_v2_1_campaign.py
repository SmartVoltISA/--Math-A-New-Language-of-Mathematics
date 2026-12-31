"""Reproducible paired campaign for Ω Observer v2.1."""
import numpy as np
from omega_geometry_observer_v2_1 import make_observer, select_discriminating_observer, classify_two_models


def campaign(trials=500, pool_size=80, repeats=20, seed=20270111):
    rng = np.random.default_rng(seed)
    totals = {"active_correct": 0, "random_correct": 0,
              "active_separation": 0.0, "random_separation": 0.0,
              "active_wins": 0, "active_h0_false_positive": 0,
              "random_h0_false_positive": 0}
    for _ in range(trials):
        x = rng.normal(size=4)
        direction = rng.normal(size=4)
        direction /= np.linalg.norm(direction)
        delta = rng.uniform(0.6, 1.4)
        candidates = [make_observer(rng.normal(size=4), rng.uniform(.35, .9, 3))
                      for _ in range(pool_size)]
        choice = select_discriminating_observer(candidates, delta * direction)
        active_idx = choice["index"]
        random_idx = int(rng.integers(pool_size))
        active_sep = choice["scores"][active_idx]
        random_sep = choice["scores"][random_idx]
        totals["active_separation"] += active_sep
        totals["random_separation"] += random_sep
        totals["active_wins"] += int(active_sep > random_sep)
        for idx, prefix in ((active_idx, "active"), (random_idx, "random")):
            P, C = candidates[idx]
            mean0 = P @ x
            mean1 = mean0 + P @ (delta * direction)
            for h in (0, 1):
                for _rep in range(repeats):
                    y = (mean0 if h == 0 else mean1) + rng.multivariate_normal(np.zeros(3), C)
                    pred, _ = classify_two_models(y, mean0, mean1, C)
                    totals[prefix + "_correct"] += int(pred == h)
                    if h == 0 and pred == 1:
                        totals[prefix + "_h0_false_positive"] += 1
    denom = trials * 2 * repeats
    null_denom = trials * repeats
    return {
        "seed": seed, "trials": trials, "pool_size": pool_size, "repeats_per_hypothesis": repeats,
        "active_accuracy": totals["active_correct"] / denom,
        "random_accuracy": totals["random_correct"] / denom,
        "accuracy_gain_percentage_points": 100 * (totals["active_correct"] - totals["random_correct"]) / denom,
        "active_mean_separation": totals["active_separation"] / trials,
        "random_mean_separation": totals["random_separation"] / trials,
        "active_beats_random_separation": totals["active_wins"],
        "active_h0_false_positive_rate": totals["active_h0_false_positive"] / null_denom,
        "random_h0_false_positive_rate": totals["random_h0_false_positive"] / null_denom,
    }


if __name__ == "__main__":
    print(campaign())

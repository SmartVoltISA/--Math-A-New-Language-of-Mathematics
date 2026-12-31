"""Paired synthetic campaign comparing active observer selection policies."""
import numpy as np
from omega_geometry_observer_v2_0 import make_observer, select_observer, information_matrix


def campaign(trials=300, seed=20270110, pool_size=60):
    rng = np.random.default_rng(seed)
    policies = ("random", "logdet", "weakest_direction", "trace")
    sums = {p: {"logdet_gain": 0.0, "weakest_gain": 0.0} for p in policies}
    trial_gains = {p: [] for p in policies}
    wins = {p: {"logdet": 0, "weakest": 0} for p in policies}
    for _ in range(trials):
        existing = [make_observer(rng.normal(size=4), rng.uniform(.5, 1.5, 3))
                    for _ in range(2)]
        candidates = [make_observer(rng.normal(size=4), rng.uniform(.5, 1.5, 3))
                      for _ in range(pool_size)]
        choices = {"random": int(rng.integers(pool_size))}
        for p in ("logdet", "weakest_direction", "trace"):
            choices[p] = select_observer(existing, candidates, p)["index"]
        baseline = information_matrix(existing)
        base_ld = np.linalg.slogdet(baseline)[1]
        base_min = np.linalg.eigvalsh(baseline)[0]
        for p, idx in choices.items():
            P, C = candidates[idx]
            J = baseline + P.T @ np.linalg.solve(C, P)
            ld_gain = np.linalg.slogdet(J)[1] - base_ld
            weak_gain = np.linalg.eigvalsh(J)[0] - base_min
            sums[p]["logdet_gain"] += float(ld_gain)
            sums[p]["weakest_gain"] += float(weak_gain)
            trial_gains[p].append((float(ld_gain), float(weak_gain)))
    means = {p: {k: v / trials for k, v in sums[p].items()} for p in policies}
    for p in policies:
        wins[p]["logdet"] = sum(a[0] > b[0] for a, b in zip(trial_gains[p], trial_gains["random"]))
        wins[p]["weakest"] = sum(a[1] > b[1] for a, b in zip(trial_gains[p], trial_gains["random"]))
    return {"seed": seed, "trials": trials, "pool_size": pool_size,
            "mean_gains": means, "wins_over_random": wins}


if __name__ == "__main__":
    print(campaign())

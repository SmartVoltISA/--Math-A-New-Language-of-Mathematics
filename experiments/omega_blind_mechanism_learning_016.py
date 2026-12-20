#!/usr/bin/env python3
"""Ω-016: blind visible-rule learning and hidden-link transition detection."""
import itertools, json
from pathlib import Path
import numpy as np

N, T = 6, 850
BASE, WINDOW, STRIDE = 160, 80, 10
CAL_SEEDS = range(1000, 1200)
TEST_SEEDS = range(2000, 2100)
STABLE_SEEDS = range(3000, 3100)
NOISES = [0.0, 0.01, 0.03]
CHANGE_RANGE = (300, 400)
MAX_PARENTS = 4

def simulate(seed, noise, transition=True):
    rng = np.random.default_rng(seed)
    x = rng.integers(0, 2, (T, N), dtype=np.int8)
    hidden = x[:, 0] ^ x[:, 1]
    visible_parents = []
    base = np.zeros((T, N), dtype=np.int8)
    for target in range(N):
        candidates = [j for j in range(N) if j != target and j not in (0, 1)]
        p = int(rng.choice(candidates))
        q = int(rng.choice([j for j in candidates if j != p]))
        visible_parents.append((p, q))
        base[:, target] = x[:, p] ^ x[:, q]
    change_point = int(rng.integers(*CHANGE_RANGE)) if transition else None
    y = base.copy()
    y[:, 0] ^= hidden
    if transition:
        y[change_point:, 0] ^= hidden[change_point:]
        y[change_point:, 3] ^= hidden[change_point:]
    if noise:
        y ^= (rng.random(y.shape) < noise).astype(np.int8)
    pre_truth = [set(p) | ({0, 1} if i == 0 else set())
                 for i, p in enumerate(visible_parents)]
    post_truth = [set(p) | ({0, 1} if i == 3 else set())
                  for i, p in enumerate(visible_parents)]
    return x, y, change_point, pre_truth, post_truth

def fit_truth_table(x_train, y_train):
    """Exhaustive sparse parent-set search with a majority truth table."""
    best = None
    for k in range(MAX_PARENTS + 1):
        for parents in itertools.combinations(range(N), k):
            keys = np.zeros(len(x_train), dtype=np.int64)
            for bit, parent in enumerate(parents):
                keys |= x_train[:, parent].astype(np.int64) << bit
            counts = np.bincount(keys, minlength=1 << k)
            ones = np.bincount(keys, weights=y_train, minlength=1 << k)
            table = (np.divide(ones, counts, out=np.full(1 << k, 0.5),
                               where=counts > 0) >= 0.5).astype(np.int8)
            error = float(np.mean(table[keys] != y_train))
            candidate = (error, k, parents, table)
            if best is None or (candidate[0], candidate[1]) < (best[0], best[1]):
                best = candidate
    return best

def predict(model, x):
    _, _, parents, table = model
    keys = np.zeros(len(x), dtype=np.int64)
    for bit, parent in enumerate(parents):
        keys |= x[:, parent].astype(np.int64) << bit
    return table[keys]

def first_crossing(rows, threshold):
    for end, score, target in rows:
        if score > threshold:
            return end, score, target
    return None

def run_system(seed, noise, transition=True):
    x, y, change_point, pre_truth, post_truth = simulate(seed, noise, transition)
    models = [fit_truth_table(x[:BASE], y[:BASE, i]) for i in range(N)]
    rows = []
    for end in range(BASE + WINDOW, T + 1, STRIDE):
        errors = [float(np.mean(predict(models[i], x[end-WINDOW:end]) !=
                                 y[end-WINDOW:end, i])) for i in range(N)]
        rows.append((end, max(errors), int(np.argmax(errors))))
    if transition:
        # Refit only after the transition for retrospective structure comparison.
        post_models = [fit_truth_table(x[change_point+80:change_point+240],
                                       y[change_point+80:change_point+240, i])
                       for i in range(N)]
        pre_exact = sum(set(m[2]) == pre_truth[i] for i, m in enumerate(models))
        post_exact = sum(set(m[2]) == post_truth[i] for i, m in enumerate(post_models))
    else:
        pre_exact = post_exact = None
    return change_point, rows, pre_exact, post_exact

def main():
    results = []
    for noise in NOISES:
        calibration_maxima = []
        for seed in CAL_SEEDS:
            _, rows, _, _ = run_system(seed, noise, transition=False)
            calibration_maxima.append(max(row[1] for row in rows))
        threshold = float(np.quantile(calibration_maxima, 0.99))

        transition_runs = []
        for seed in TEST_SEEDS:
            cp, rows, pre_exact, post_exact = run_system(seed, noise, transition=True)
            transition_runs.append((cp, first_crossing(rows, threshold), pre_exact, post_exact))
        stable_hits = []
        for seed in STABLE_SEEDS:
            _, rows, _, _ = run_system(seed, noise, transition=False)
            stable_hits.append(first_crossing(rows, threshold))

        detected = [(cp, hit, pre, post) for cp, hit, pre, post in transition_runs
                    if hit is not None and hit[0] >= cp]
        early = sum(hit is not None and hit[0] < cp for cp, hit, _, _ in transition_runs)
        missed = sum(hit is None for _, hit, _, _ in transition_runs)
        delays = [hit[0] - cp for cp, hit, _, _ in detected]
        results.append({
            "noise": noise, "threshold": threshold,
            "calibration_systems": len(CAL_SEEDS),
            "transition_test_systems": len(TEST_SEEDS),
            "stable_test_systems": len(STABLE_SEEDS),
            "detected_after_change": len(detected),
            "early_detections": early, "missed_transitions": missed,
            "stable_false_alarms": sum(hit is not None for hit in stable_hits),
            "mean_detection_delay": float(np.mean(delays)) if delays else None,
            "median_detection_delay": float(np.median(delays)) if delays else None,
            "pre_transition_exact_parent_sets_mean": float(np.mean([p for _, _, p, _ in detected])),
            "post_transition_exact_parent_sets_mean": float(np.mean([p for _, _, _, p in detected])),
            "pre_transition_all_six_exact_rate": float(np.mean([p == N for _, _, p, _ in detected])),
            "post_transition_all_six_exact_rate": float(np.mean([p == N for _, _, _, p in detected]))
        })
    output = {
        "experiment": "Ω-016",
        "method": "blind sparse Boolean truth-table discovery from observed inputs and outputs",
        "observed_channels": N, "hidden_state_count": 1, "steps": T,
        "baseline_training_steps": BASE, "scan_window": WINDOW, "scan_stride": STRIDE,
        "maximum_candidate_parents": MAX_PARENTS,
        "change_point_range_exclusive": list(CHANGE_RANGE),
        "calibration_seeds": [min(CAL_SEEDS), max(CAL_SEEDS)],
        "transition_test_seeds": [min(TEST_SEEDS), max(TEST_SEEDS)],
        "stable_test_seeds": [min(STABLE_SEEDS), max(STABLE_SEEDS)],
        "noise_levels": NOISES,
        "threshold_rule": "99th percentile of maximum rolling prediction error in independent stable calibration runs",
        "results": results
    }
    Path("OMEGA_016_RESULTS.json").write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps(output, indent=2))

if __name__ == "__main__":
    main()

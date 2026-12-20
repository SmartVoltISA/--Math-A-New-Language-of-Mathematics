#!/usr/bin/env python3
"""Ω-015: detecting a hidden mechanism-link transition from observed outputs."""
import json
from pathlib import Path
import numpy as np

N = 6
T = 600
BASELINE = 100
WINDOW = 60
STRIDE = 10
CAL_SEEDS = range(1000, 1200)
TEST_TRANSITION_SEEDS = range(2000, 2100)
TEST_STABLE_SEEDS = range(3000, 3100)
NOISES = [0.0, 0.01, 0.03]
CP_RANGE = (250, 350)

def simulate(seed, noise, transition, cp=None):
    rng = np.random.default_rng(seed)
    x = rng.integers(0, 2, size=(T, N), dtype=np.int8)
    h = rng.integers(0, 2, size=T, dtype=np.int8)  # hidden and unobserved
    base = np.zeros((T, N), dtype=np.int8)
    base[:, 0] = x[:, 0] ^ x[:, 1]
    base[:, 1] = x[:, 1] ^ x[:, 2]
    base[:, 2] = x[:, 0] ^ x[:, 3]
    base[:, 3] = x[:, 2] ^ x[:, 4]
    base[:, 4] = x[:, 3] ^ x[:, 5]
    base[:, 5] = x[:, 0] ^ x[:, 5]
    links = np.zeros((T, N), dtype=np.int8)
    if transition:
        if cp is None:
            cp = int(rng.integers(*CP_RANGE))
        links[:cp, 0] = 1
        links[cp:, 3] = 1
    else:
        links[:, 0] = 1
    y = base ^ (links * h[:, None])
    if noise:
        y ^= (rng.random(y.shape) < noise).astype(np.int8)
    return y ^ base, cp

def scan(residual):
    baseline = residual[:BASELINE].mean(axis=0)
    rows = []
    for end in range(BASELINE + WINDOW, T + 1, STRIDE):
        current = residual[end-WINDOW:end].mean(axis=0)
        delta = np.abs(current - baseline)
        rows.append((end, float(delta.max()), int(delta.argmax())))
    return rows

def first_crossing(rows, threshold):
    for end, score, target in rows:
        if score > threshold:
            return end, score, target
    return None

def main():
    results = []
    for noise in NOISES:
        calibration_max = []
        for seed in CAL_SEEDS:
            residual, _ = simulate(seed, noise, transition=False)
            calibration_max.append(max(row[1] for row in scan(residual)))
        threshold = float(np.quantile(calibration_max, 0.99))
        transition_detected = early_false = missed = 0
        delays, errors, detected_targets = [], [], []
        for seed in TEST_TRANSITION_SEEDS:
            residual, cp = simulate(seed, noise, transition=True)
            hit = first_crossing(scan(residual), threshold)
            if hit is None:
                missed += 1
                continue
            end, score, target = hit
            if end < cp:
                early_false += 1
                continue
            transition_detected += 1
            delays.append(end - cp)
            errors.append(abs((end - WINDOW // 2) - cp))
            detected_targets.append(target)
        false_alarms = 0
        for seed in TEST_STABLE_SEEDS:
            residual, _ = simulate(seed, noise, transition=False)
            if first_crossing(scan(residual), threshold) is not None:
                false_alarms += 1
        results.append({
            "noise": noise, "threshold": threshold,
            "calibration_systems": len(CAL_SEEDS),
            "transition_test_systems": len(TEST_TRANSITION_SEEDS),
            "stable_test_systems": len(TEST_STABLE_SEEDS),
            "transition_detected_after_change": transition_detected,
            "early_false_detections": early_false, "missed_transitions": missed,
            "stable_false_alarms": false_alarms,
            "stable_false_alarm_rate": false_alarms / len(TEST_STABLE_SEEDS),
            "detection_rate": transition_detected / len(TEST_TRANSITION_SEEDS),
            "mean_detection_delay": float(np.mean(delays)) if delays else None,
            "median_detection_delay": float(np.median(delays)) if delays else None,
            "mean_abs_change_point_error": float(np.mean(errors)) if errors else None,
            "detected_target_counts": {str(k): detected_targets.count(k) for k in sorted(set(detected_targets))}
        })
    output = {
        "experiment": "Ω-015",
        "description": "Detect a hidden influence link moving from observed target 0 to target 3.",
        "observed_nodes": N, "latent_nodes": 1, "steps": T,
        "baseline_window": BASELINE, "detection_window": WINDOW, "stride": STRIDE,
        "calibration_seeds": [min(CAL_SEEDS), max(CAL_SEEDS)],
        "transition_test_seeds": [min(TEST_TRANSITION_SEEDS), max(TEST_TRANSITION_SEEDS)],
        "stable_test_seeds": [min(TEST_STABLE_SEEDS), max(TEST_STABLE_SEEDS)],
        "threshold_rule": "99th percentile of maximum scan deviation in independent no-transition calibration runs",
        "noise_levels": NOISES, "change_point_range": list(CP_RANGE), "results": results
    }
    Path("OMEGA_015_RESULTS.json").write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps(output, indent=2))

if __name__ == "__main__":
    main()

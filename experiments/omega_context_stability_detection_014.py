#!/usr/bin/env python3
"""Ω-014: independent calibration, observable hidden drift, and silent hidden drift."""
import itertools, json
from pathlib import Path
import numpy as np

N, H = 6, 2
PAIRS = 300
DRIFTS = [0.0, 0.05, 0.15, 0.30]
NOISES = [0.0, 0.01, 0.03]
MISSING = 0.05
CAL_SEEDS = range(1000, 1010)
TEST_SEEDS = range(2000, 2020)

def make_system(rng, silent=False):
    parents, tables = [], []
    for target in range(N):
        pool = [j for j in range(N) if j != target]
        k = int(rng.integers(1, 4))
        visible = list(rng.choice(pool, size=k, replace=False))
        hidden = [] if silent or rng.random() >= 0.5 else [int(rng.integers(H))]
        width = k + len(hidden)
        while True:
            table = rng.integers(0, 2, size=1 << width, dtype=np.int8)
            if all(any(table[m] != table[m ^ (1 << b)] for m in range(1 << width) if not (m & (1 << b))) for b in range(width)):
                break
        parents.append((visible, hidden))
        tables.append(table)
    return parents, tables

def evaluate(x, h, parents, tables):
    y = np.zeros(N, dtype=np.int8)
    for i, ((visible, hidden), table) in enumerate(zip(parents, tables)):
        index = 0
        bit = 0
        for j in visible:
            index |= int(x[j]) << bit
            bit += 1
        for j in hidden:
            index |= int(h[j]) << bit
            bit += 1
        y[i] = table[index]
    return y

def measure_pair(a, b, rng, noise):
    aa, bb = a.copy(), b.copy()
    if noise:
        aa ^= (rng.random(N) < noise).astype(np.int8)
        bb ^= (rng.random(N) < noise).astype(np.int8)
    keep = rng.random(N) >= MISSING
    return aa, bb, keep

def collect(seed, drift_probability, noise, silent=False):
    rng = np.random.default_rng(seed)
    parents, tables = make_system(rng, silent=silent)
    truth = {(j, i) for i, (vp, _) in enumerate(parents) for j in vp}
    effect = np.zeros((N, N), dtype=float)
    count = np.zeros((N, N), dtype=int)
    sham = np.zeros(N, dtype=float)
    sham_count = np.zeros(N, dtype=int)
    for _ in range(PAIRS):
        x = rng.integers(0, 2, size=N, dtype=np.int8)
        h = rng.integers(0, 2, size=H, dtype=np.int8)
        y0 = evaluate(x, h, parents, tables)
        hd = h.copy()
        if drift_probability:
            hd ^= (rng.random(H) < drift_probability).astype(np.int8)
        yd = evaluate(x, hd, parents, tables)
        a, b, keep = measure_pair(y0, yd, rng, noise)
        sham[keep] += (a[keep] != b[keep])
        sham_count[keep] += 1
        for j in range(N):
            xi = x.copy()
            xi[j] ^= 1
            yi = evaluate(xi, hd, parents, tables)
            aa, bb, kk = measure_pair(yd, yi, rng, noise)
            for i in range(N):
                if i == j or not kk[i]:
                    continue
                effect[j, i] += (aa[i] != bb[i])
                count[j, i] += 1
    sham_rate = np.divide(sham, sham_count, out=np.zeros(N), where=sham_count > 0)
    effect_rate = np.divide(effect, count, out=np.zeros((N, N)), where=count > 0)
    return truth, effect_rate - sham_rate[None, :], sham_rate

def main():
    null_scores = {noise: [] for noise in NOISES}
    for noise in NOISES:
        for seed in CAL_SEEDS:
            truth, score, _ = collect(seed, 0.0, noise)
            for j, i in itertools.product(range(N), repeat=2):
                if j != i and (j, i) not in truth:
                    null_scores[noise].append(float(score[j, i]))
    thresholds = {noise: float(np.quantile(values, 0.99)) for noise, values in null_scores.items()}
    results = []
    for silent in (False, True):
        for drift in DRIFTS:
            for noise in NOISES:
                scores, labels, sham_values = [], [], []
                tp = fp = fn = 0
                for seed in TEST_SEEDS:
                    truth, score, sham = collect(seed, drift, noise, silent=silent)
                    sham_values.extend(sham.tolist())
                    for j, i in itertools.product(range(N), repeat=2):
                        if j == i:
                            continue
                        label = (j, i) in truth
                        value = float(score[j, i])
                        scores.append(value)
                        labels.append(label)
                        predicted = value > thresholds[noise]
                        if predicted and label: tp += 1
                        elif predicted and not label: fp += 1
                        elif not predicted and label: fn += 1
                y, s = np.asarray(labels, dtype=bool), np.asarray(scores)
                curve = []
                for threshold in np.quantile(s, np.linspace(0, 1, 101)):
                    pred = s > threshold
                    ctp, cfp, cfn = int(np.sum(pred & y)), int(np.sum(pred & ~y)), int(np.sum(~pred & y))
                    precision = ctp / (ctp + cfp) if ctp + cfp else 1.0
                    recall = ctp / (ctp + cfn) if ctp + cfn else 0.0
                    curve.append([float(threshold), precision, recall])
                results.append({
                    "hidden_drift": "silent" if silent else "observable",
                    "drift_probability": drift, "noise": noise,
                    "calibrated_threshold": thresholds[noise],
                    "precision": tp / (tp + fp) if tp + fp else 1.0,
                    "recall": tp / (tp + fn) if tp + fn else 0.0,
                    "tp": tp, "fp": fp, "fn": fn,
                    "mean_sham_disagreement": float(np.mean(sham_values)),
                    "precision_recall_curve": curve
                })
    output = {
        "experiment": "Ω-014",
        "calibration_seed_range": [1000, 1009], "test_seed_range": [2000, 2019],
        "calibration_systems": len(CAL_SEEDS), "test_systems": len(TEST_SEEDS),
        "observed_nodes": N, "latent_nodes": H, "paired_trials_per_system": PAIRS,
        "drift_probabilities": DRIFTS, "measurement_noise": NOISES,
        "missing_observation_rate": MISSING,
        "threshold_rule": "99th percentile of stable-context calibration non-edge scores",
        "score_rule": "intervention disagreement rate minus sham disagreement rate",
        "results": results
    }
    Path("OMEGA_014_RESULTS.json").write_text(json.dumps(output, indent=2) + "\n")
    print("calibrated thresholds:", thresholds)
    for r in results:
        print(r["hidden_drift"], r["drift_probability"], r["noise"],
              "P=", round(r["precision"], 3), "R=", round(r["recall"], 3),
              "TP/FP/FN=", r["tp"], r["fp"], r["fn"],
              "sham=", round(r["mean_sham_disagreement"], 3))

if __name__ == "__main__":
    main()

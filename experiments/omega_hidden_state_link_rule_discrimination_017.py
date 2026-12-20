#!/usr/bin/env python3
"""Ω-017: distinguish hidden-state, hidden-link, and visible-rule changes.

Synthetic binary system. Calibration and test seeds are disjoint.
The evaluation windows are aligned to the known change interval in this
version; blind online change-point localization is explicitly deferred.
"""
import json
from pathlib import Path
import numpy as np

N = 4
T = 1400
CHANGE_POINT = 700
WINDOW = 300
NOISE = 0.01
CAL_SEEDS = range(1000, 1200)
TEST_SEEDS = range(3000, 3400)

def truth_table(rng):
    while True:
        tab = rng.integers(0, 2, 4, dtype=np.int8)
        essential = all(
            any(tab[m] != tab[m ^ (1 << b)]
                for m in range(4) if not (m & (1 << b)))
            for b in range(2)
        )
        if essential:
            return tab

def generate(seed, kind):
    rng = np.random.default_rng(seed)
    x = rng.integers(0, 2, (T, N), dtype=np.int8)
    h = np.zeros(T, dtype=np.int8)
    for t in range(1, T):
        flip_p = 0.03
        if kind == "state" and t >= CHANGE_POINT:
            flip_p = 0.40
        h[t] = h[t-1] ^ int(rng.random() < flip_p)
    parents = [(0, 1), (1, 2), (2, 3), (0, 3)]
    tables = [truth_table(rng) for _ in range(N)]
    changed_tables = [tab.copy() for tab in tables]
    if kind == "rule":
        changed_tables[2] = truth_table(rng)
        while np.array_equal(changed_tables[2], tables[2]):
            changed_tables[2] = truth_table(rng)
    y = np.zeros((T, N), dtype=np.int8)
    for t in range(T):
        for i, (a, b) in enumerate(parents):
            tab = tables[i]
            if kind == "rule" and t >= CHANGE_POINT:
                tab = changed_tables[i]
            idx = int(x[t, a]) | (int(x[t, b]) << 1)
            value = int(tab[idx])
            hidden_link = (i == 0)
            if kind == "link" and t >= CHANGE_POINT:
                hidden_link = (i == 2)
            if hidden_link:
                value ^= int(h[t])
            y[t, i] = value
    y ^= (rng.random(y.shape) < NOISE).astype(np.int8)
    return x, y

def learn_visible_tables(x, y):
    learned = []
    visible_parents = [(0, 1), (1, 2), (2, 3), (0, 3)]
    for i, (a, b) in enumerate(visible_parents):
        idx = x[:, a] | (x[:, b] << 1)
        tab = np.zeros(4, dtype=np.int8)
        for key in range(4):
            vals = y[idx == key, i]
            if len(vals):
                tab[key] = int(np.mean(vals) >= 0.5)
        learned.append(tab)
    return learned

def residuals(x, y, tables):
    visible_parents = [(0, 1), (1, 2), (2, 3), (0, 3)]
    r = np.zeros_like(y)
    for i, (a, b) in enumerate(visible_parents):
        idx = x[:, a] | (x[:, b] << 1)
        r[:, i] = y[:, i] ^ tables[i][idx]
    return r

def autocorrelation(z):
    out = []
    for i in range(N):
        q = z[:, i].astype(float)
        if np.std(q[:-1]) == 0 or np.std(q[1:]) == 0:
            out.append(0.0)
        else:
            v = float(np.corrcoef(q[:-1], q[1:])[0, 1])
            out.append(v if np.isfinite(v) else 0.0)
    return np.asarray(out)

def features(seed, kind):
    x, y = generate(seed, kind)
    tables = learn_visible_tables(x[100:500], y[100:500])
    r = residuals(x, y, tables)
    pre = r[CHANGE_POINT-WINDOW:CHANGE_POINT]
    post = r[CHANGE_POINT:CHANGE_POINT+WINDOW]
    delta_ac = autocorrelation(post) - autocorrelation(pre)
    delta_error = post.mean(axis=0) - pre.mean(axis=0)
    return delta_ac, delta_error

def main():
    cal_ac, cal_error = [], []
    for seed in CAL_SEEDS:
        da, de = features(seed, "stable")
        cal_ac.append(da)
        cal_error.append(de)
    cal_ac = np.asarray(cal_ac)
    cal_error = np.asarray(cal_error)
    threshold_ac = float(np.quantile(np.max(np.abs(cal_ac), axis=1), 0.99))
    threshold_rule = float(np.quantile(np.abs(cal_error[:, 2]), 0.99))

    def classify(da, de):
        a0, a2 = da[0], da[2]
        if a0 < -threshold_ac and a2 > threshold_ac:
            return "link"
        if a0 < -threshold_ac and abs(a2) <= threshold_ac:
            return "state"
        if de[2] > threshold_rule and np.max(np.abs(da)) <= threshold_ac:
            return "rule"
        return "abstain"

    summary = {}
    for kind in ("state", "link", "rule", "stable"):
        labels = []
        for seed in TEST_SEEDS:
            da, de = features(seed, kind)
            labels.append(classify(da, de))
        if kind == "stable":
            summary[kind] = {
                "false_positive_rate": sum(v != "abstain" for v in labels) / len(labels),
                "false_classifications": {q: labels.count(q) for q in ("state", "link", "rule")},
                "abstentions": labels.count("abstain")
            }
        else:
            summary[kind] = {
                "correct": labels.count(kind), "total": len(labels),
                "accuracy": labels.count(kind) / len(labels),
                "confusion": {q: labels.count(q) for q in ("state", "link", "rule", "abstain")}
            }

    output = {
        "experiment": "Ω-017",
        "observed_binary_channels": N, "hidden_binary_state_channels": 1,
        "steps": T, "evaluation_change_point": CHANGE_POINT, "window": WINDOW,
        "measurement_noise": NOISE,
        "calibration_seeds": [min(CAL_SEEDS), max(CAL_SEEDS)],
        "test_seeds": [min(TEST_SEEDS), max(TEST_SEEDS)],
        "calibration_threshold_autocorrelation": threshold_ac,
        "calibration_threshold_rule_residual_channel_2": threshold_rule,
        "results": summary,
        "limitation": "Evaluation windows are aligned to the known change point; online blind localization is not tested."
    }
    Path("OMEGA_017_RESULTS.json").write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps(output, indent=2))

if __name__ == "__main__":
    main()

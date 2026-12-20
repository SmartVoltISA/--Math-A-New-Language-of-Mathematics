"""Ω-033: Compare uniform forgetting, frequency protection, and structural anchors.

Synthetic repeated-regime task. Each policy receives identical observations.
The evaluator's regime labels are not supplied to the learners.
"""
import numpy as np

def run(seed, n=8, regime_length=1600, noise=0.08, decay=0.985):
    rng = np.random.default_rng(seed)
    maps = [np.roll(np.arange(n), 1), np.roll(np.arange(n), 3)]
    regimes = np.repeat([0, 1, 0, 1], regime_length)
    total = len(regimes)
    sources = rng.integers(0, n, total)
    targets = np.empty(total, dtype=int)
    for t, source in enumerate(sources):
        target = maps[regimes[t]][source]
        targets[t] = target if rng.random() >= noise else rng.integers(0, n)

    uniform = np.zeros((n, n))
    frequency = np.zeros((n, n))
    fast = np.zeros((n, n))
    anchors = np.zeros((n, n))
    correct = {name: [] for name in ("uniform", "frequency", "structural")}

    for source, target in zip(sources, targets):
        pu = int(np.argmax(uniform[source])) if uniform[source].sum() else -1
        pf = int(np.argmax(frequency[source])) if frequency[source].sum() else -1
        combined = fast[source] + anchors[source]
        ps = int(np.argmax(combined)) if combined.sum() else -1
        correct["uniform"].append(pu == target)
        correct["frequency"].append(pf == target)
        correct["structural"].append(ps == target)

        uniform *= decay
        uniform[source, target] += 1.0

        frequency *= decay
        frequency[source, target] += 1.0
        winner = int(np.argmax(frequency[source]))
        frequency[source, winner] *= 1.003

        fast *= decay
        fast[source, target] += 1.0
        anchors *= 0.9995
        row = fast[source]
        best = int(np.argmax(row))
        if row.sum() and row[best] / row.sum() > 0.80:
            anchors[source, best] = min(1.0, anchors[source, best] + 0.02)
        for node in range(n):
            nz = np.flatnonzero(anchors[node] > 1e-5)
            if len(nz) > 2:
                keep = nz[np.argsort(anchors[node, nz])[-2:]]
                for edge in set(nz) - set(keep):
                    anchors[node, edge] = 0.0

    accuracy = {k: np.asarray(v, dtype=float) for k, v in correct.items()}
    steady = {k: [float(accuracy[k][r*regime_length+regime_length-400:
                                      (r+1)*regime_length].mean())
                  for r in range(4)] for k in correct}
    latency = {k: [] for k in correct}
    for regime_index in range(1, 4):
        start = regime_index * regime_length
        for name in correct:
            found = None
            for offset in range(0, regime_length-100, 10):
                if accuracy[name][start+offset:start+offset+100].mean() >= 0.90:
                    found = offset
                    break
            latency[name].append(found)
    return steady, latency

def main():
    runs = [run(3300+i) for i in range(60)]
    for name in ("uniform", "frequency", "structural"):
        steady = np.asarray([item[0][name] for item in runs])
        latencies = [v for item in runs for v in item[1][name] if v is not None]
        print(name, {
            "steady_accuracy_by_regime": steady.mean(axis=0).round(4).tolist(),
            "overall_steady_accuracy": float(steady.mean()),
            "mean_recovery_events": float(np.mean(latencies)),
            "recovery_successes": len(latencies),
            "recovery_trials": 180
        })

if __name__ == "__main__":
    main()

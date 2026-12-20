"""Ω-031: Memory as archive versus memory as adaptive relation mechanism.

The same synthetic event stream is supplied to both learners. A causal mapping
changes once at a preregistered point. The archive learner retains cumulative
counts and freezes its relation graph; the adaptive learner uses exponential
decay and updates relations online. Timestamps are not learner inputs.
"""
import numpy as np

N_NODES = 8
N_STEPS = 5000
SHIFT = 2500
NOISE = 0.10
DECAY = 0.02
SEEDS = range(3100, 3150)

def one_run(seed):
    rng = np.random.default_rng(seed)
    old_map = np.roll(np.arange(N_NODES), 1)
    new_map = np.roll(np.arange(N_NODES), 3)
    sources = rng.integers(0, N_NODES, size=N_STEPS)
    targets = np.empty(N_STEPS, dtype=int)

    # One shared event stream and one shared target stream for both learners.
    for t, src in enumerate(sources):
        mapping = old_map if t < SHIFT else new_map
        targets[t] = (mapping[src] if rng.random() >= NOISE
                      else rng.integers(0, N_NODES))

    archive = np.zeros((N_NODES, N_NODES), dtype=float)
    adaptive = np.zeros_like(archive)

    for t in range(SHIFT):
        src, dst = sources[t], targets[t]
        archive[src, dst] += 1.0
        adaptive *= (1.0 - DECAY)
        adaptive[src, dst] += 1.0

    archive_graph = archive / np.maximum(
        archive.sum(axis=1, keepdims=True), 1.0)

    archive_hits, adaptive_hits = [], []
    new_edge_mass = []
    for t in range(SHIFT, N_STEPS):
        src, dst = sources[t], targets[t]
        archive_hits.append(int(np.argmax(archive_graph[src]) == dst))
        adaptive_hits.append(int(np.argmax(adaptive[src]) == dst))

        # Prediction occurs before the current observation updates memory.
        adaptive *= (1.0 - DECAY)
        adaptive[src, dst] += 1.0

        if (t - SHIFT + 1) % 100 == 0:
            graph = adaptive / np.maximum(
                adaptive.sum(axis=1, keepdims=True), 1.0)
            new_edge_mass.append(float(np.mean(
                [graph[i, new_map[i]] for i in range(N_NODES)])))

    return {
        "archive_accuracy": float(np.mean(archive_hits)),
        "adaptive_accuracy": float(np.mean(adaptive_hits)),
        "adaptive_new_edge_mass": new_edge_mass,
    }

def main():
    results = [one_run(seed) for seed in SEEDS]
    archive = np.array([r["archive_accuracy"] for r in results])
    adaptive = np.array([r["adaptive_accuracy"] for r in results])
    edge = np.mean(np.array([r["adaptive_new_edge_mass"] for r in results]), axis=0)

    print(f"runs={len(results)}")
    print(f"pre_shift_expected_accuracy={1-NOISE+NOISE/N_NODES:.6f}")
    print(f"archive_post_accuracy_mean={archive.mean():.6f}")
    print(f"archive_post_accuracy_sd={archive.std(ddof=1):.6f}")
    print(f"adaptive_post_accuracy_mean={adaptive.mean():.6f}")
    print(f"adaptive_post_accuracy_sd={adaptive.std(ddof=1):.6f}")
    for k in (0, 4, 9, 19, 24):
        print(f"adaptive_new_edge_mass_after_{(k+1)*100}_events={edge[k]:.6f}")

if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Ω-005: self-organization from binary activity similarity.

The rewiring mechanism sees only binary activity vectors and graph topology.
Hidden group labels are held back for evaluation only.
Standard library + numpy.
"""
import json
import numpy as np

N = 60
DIM = 16
STEPS = 2500
SEEDS = 20

def cosine(a, b):
    den = np.linalg.norm(a) * np.linalg.norm(b)
    return float(a @ b / den) if den else 0.0

def make_activity(seed, structured=True, flip_probability=0.18):
    rng = np.random.default_rng(seed)
    hidden_groups = np.array([0] * (N // 2) + [1] * (N - N // 2))
    p0 = np.zeros(DIM, dtype=np.uint8)
    p0[:DIM // 2] = 1
    p1 = 1 - p0
    if structured:
        prototypes = [p0 if group == 0 else p1 for group in hidden_groups]
        activity = np.array([
            np.where(rng.random(DIM) < flip_probability, 1 - prototype, prototype)
            for prototype in prototypes
        ], dtype=np.uint8)
    else:
        # Negative control: independent random binary signatures.
        activity = rng.integers(0, 2, (N, DIM), dtype=np.uint8)
    return hidden_groups, activity

def random_graph(seed, p=0.12):
    rng = np.random.default_rng(seed)
    a = np.zeros((N, N), dtype=np.uint8)
    for i in range(N):
        for j in range(i + 1, N):
            if rng.random() < p:
                a[i, j] = a[j, i] = 1
    return a

def rewire(a, activity, steps, seed, adaptive=True):
    rng = np.random.default_rng(seed)
    similarity = np.array([
        [cosine(activity[i], activity[j]) for j in range(N)]
        for i in range(N)
    ])
    a = a.copy()
    for _ in range(steps):
        edges = np.argwhere(np.triu(a, 1))
        nonedges = np.argwhere(np.triu(1 - a - np.eye(N, dtype=np.uint8), 1))
        if len(edges) == 0 or len(nonedges) == 0:
            break
        edge = edges[rng.integers(len(edges))]
        if adaptive:
            scores = similarity[nonedges[:, 0], nonedges[:, 1]]
            k = min(max(1, len(scores) // 20), len(scores))
            candidates = np.argpartition(scores, -k)[-k:]
            new_edge = nonedges[candidates[rng.integers(len(candidates))]]
            if similarity[edge[0], edge[1]] >= similarity[new_edge[0], new_edge[1]]:
                continue
        else:
            new_edge = nonedges[rng.integers(len(nonedges))]
        a[edge[0], edge[1]] = a[edge[1], edge[0]] = 0
        a[new_edge[0], new_edge[1]] = a[new_edge[1], new_edge[0]] = 1
    return a

def spectral_partition(a):
    m = float(a.sum()) / 2
    if m == 0:
        return np.zeros(N, dtype=int)
    degree = a.sum(axis=1).astype(float)
    modularity_matrix = a.astype(float) - np.outer(degree, degree) / (2 * m)
    _, vectors = np.linalg.eigh(modularity_matrix)
    return (vectors[:, -1] >= 0).astype(int)

def accuracy_up_to_swap(predicted, truth):
    return float(max(np.mean(predicted == truth), np.mean(1 - predicted == truth)))

def modularity_for_partition(a, labels):
    m = float(a.sum()) / 2
    if m == 0:
        return 0.0
    degree = a.sum(axis=1).astype(float)
    b = a.astype(float) - np.outer(degree, degree) / (2 * m)
    same = labels[:, None] == labels[None, :]
    return float(b[same].sum() / (2 * m))

def edge_assortativity(a, hidden_groups):
    edges = np.argwhere(np.triu(a, 1))
    if len(edges) == 0:
        return 0.0
    return float(np.mean(hidden_groups[edges[:, 0]] == hidden_groups[edges[:, 1]]))

def damage(a, seed, fraction=0.10):
    rng = np.random.default_rng(seed)
    out = a.copy()
    edges = np.argwhere(np.triu(out, 1))
    count = int(round(len(edges) * fraction))
    if count:
        chosen = edges[rng.choice(len(edges), size=count, replace=False)]
        for i, j in chosen:
            out[i, j] = out[j, i] = 0
    return out

def one_run(seed, structured):
    groups, activity = make_activity(seed, structured)
    initial = random_graph(seed + 100)
    adaptive = rewire(initial, activity, STEPS, seed + 200, True)
    random_control = rewire(initial, activity, STEPS, seed + 200, False)
    damaged = damage(adaptive, seed + 300)
    repaired = rewire(damaged, activity, STEPS // 2, seed + 400, True)
    return {
        "initial_accuracy": accuracy_up_to_swap(spectral_partition(initial), groups),
        "adaptive_accuracy": accuracy_up_to_swap(spectral_partition(adaptive), groups),
        "random_rewire_accuracy": accuracy_up_to_swap(spectral_partition(random_control), groups),
        "initial_hidden_modularity": modularity_for_partition(initial, groups),
        "adaptive_hidden_modularity": modularity_for_partition(adaptive, groups),
        "random_hidden_modularity": modularity_for_partition(random_control, groups),
        "initial_assortativity": edge_assortativity(initial, groups),
        "adaptive_assortativity": edge_assortativity(adaptive, groups),
        "damaged_accuracy": accuracy_up_to_swap(spectral_partition(damaged), groups),
        "repaired_accuracy": accuracy_up_to_swap(spectral_partition(repaired), groups),
        "edges_initial": int(initial.sum() // 2),
        "edges_adaptive": int(adaptive.sum() // 2),
    }

def mean_metric(rows, key):
    return float(np.mean([row[key] for row in rows]))

def main():
    structured = [one_run(seed, True) for seed in range(SEEDS)]
    null = [one_run(seed, False) for seed in range(SEEDS)]
    summary = {
        "structured_signal": {
            key: mean_metric(structured, key) for key in structured[0]
        },
        "no_group_signal_control": {
            key: mean_metric(null, key) for key in null[0]
        },
    }
    checks = {
        "adaptive_beats_initial_on_structured_signal":
            summary["structured_signal"]["adaptive_accuracy"] >
            summary["structured_signal"]["initial_accuracy"] + 0.15,
        "adaptive_beats_random_rewiring_on_structured_signal":
            summary["structured_signal"]["adaptive_accuracy"] >
            summary["structured_signal"]["random_rewire_accuracy"] + 0.15,
        "null_control_does_not_show_comparable_gain":
            summary["no_group_signal_control"]["adaptive_accuracy"] <
            summary["structured_signal"]["adaptive_accuracy"] - 0.15,
        "edge_count_is_conserved":
            all(row["edges_initial"] == row["edges_adaptive"] for row in structured),
        "damage_repair_is_measured":
            "repaired_accuracy" in structured[0],
    }
    result = {
        "audit": "OMEGA_SELF_ORGANIZATION_AUDIT_005",
        "parameters": {
            "nodes": N, "binary_activity_dimensions": DIM,\n            "bit_flip_probability": 0.18,
            "rewiring_steps": STEPS, "independent_seeds": SEEDS,
            "initial_edge_probability": 0.12,
            "damage_fraction": 0.10,
        },
        "mechanism": (
            "Each node carries an actual binary activity signature. The rewiring rule sees only pairwise cosine "
            "as a numeric vector. The rewiring rule sees only pairwise cosine "
            "similarity and current graph edges; hidden group labels are used "
            "only after simulation for evaluation."
        ),
        "summary": summary,
        "checks": checks,
        "status": "PASS" if all(checks.values()) else "FAIL",
        "scope": "synthetic finite model; not proof of universal self-organization",
    }
    print(json.dumps(result, indent=2, ensure_ascii=False))
    if result["status"] != "PASS":
        raise SystemExit(1)

if __name__ == "__main__":
    main()

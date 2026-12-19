#!/usr/bin/env python3
"""Ω-006: endogenous correlation from random binary states and local interaction.

No node labels, prototypes, group labels, or correlated input signals are supplied.
Only random initial bits, random graph topology, local interaction, and optional
Hebbian-like edge memory are used. NumPy is the only dependency.
"""
import json
import numpy as np

N = 48
STEPS = 5000
SEEDS = 40
EDGE_PROBABILITY = 0.12
INITIAL_WEIGHT = 0.20
BETA = 2.2
MEMORY_GAIN = 0.020
MEMORY_DECAY = 0.005
MIN_WEIGHT = 0.01
MAX_WEIGHT = 1.0

def simulate(seed, mode):
    rng = np.random.default_rng(seed)
    upper = np.triu((rng.random((N, N)) < EDGE_PROBABILITY).astype(np.uint8), 1)
    adjacency = upper + upper.T
    state = rng.choice(np.array([-1, 1], dtype=np.int8), N)
    weights = adjacency.astype(float) * INITIAL_WEIGHT

    for _ in range(STEPS):
        i = int(rng.integers(N))
        neighbors = np.flatnonzero(adjacency[i])

        if mode in ("coupled_memory", "coupled_fixed") and len(neighbors):
            field = float(np.dot(weights[i, neighbors], state[neighbors]))
            probability_plus = 1.0 / (1.0 + np.exp(-BETA * field))
            state[i] = 1 if rng.random() < probability_plus else -1
        else:
            # No-interaction null: each node is independently randomized.
            state[i] = 1 if rng.random() < 0.5 else -1

        if mode == "coupled_memory":
            for j in neighbors:
                if state[i] == state[j]:
                    new_weight = min(MAX_WEIGHT, weights[i, j] + MEMORY_GAIN)
                else:
                    new_weight = max(MIN_WEIGHT, weights[i, j] - MEMORY_DECAY)
                weights[i, j] = weights[j, i] = new_weight

    edges = np.argwhere(np.triu(adjacency, 1) > 0)
    if len(edges):
        same_edge_fraction = float(np.mean(state[edges[:, 0]] == state[edges[:, 1]]))
        edge_weights = weights[edges[:, 0], edges[:, 1]]
        mean_edge_weight = float(np.mean(edge_weights))
        mean_same_state_weight = float(np.mean(
            edge_weights[state[edges[:, 0]] == state[edges[:, 1]]]
        )) if np.any(state[edges[:, 0]] == state[edges[:, 1]]) else 0.0
        mean_different_state_weight = float(np.mean(
            edge_weights[state[edges[:, 0]] != state[edges[:, 1]]]
        )) if np.any(state[edges[:, 0]] != state[edges[:, 1]]) else 0.0
    else:
        same_edge_fraction = mean_edge_weight = 0.0
        mean_same_state_weight = mean_different_state_weight = 0.0

    return {
        "absolute_magnetization": float(abs(np.mean(state))),
        "same_state_edge_fraction": same_edge_fraction,
        "mean_edge_weight": mean_edge_weight,
        "mean_same_state_edge_weight": mean_same_state_weight,
        "mean_different_state_edge_weight": mean_different_state_weight,
        "edge_count": int(len(edges)),
    }

def summarize(rows):
    keys = rows[0].keys()
    return {
        key: {
            "mean": float(np.mean([row[key] for row in rows])),
            "std": float(np.std([row[key] for row in rows], ddof=1)),
        }
        for key in keys
    }

def main():
    adaptive = [simulate(seed, "coupled_memory") for seed in range(SEEDS)]
    fixed = [simulate(seed, "coupled_fixed") for seed in range(SEEDS)]
    null = [simulate(seed, "uncoupled") for seed in range(SEEDS)]

    a = summarize(adaptive)
    f = summarize(fixed)
    z = summarize(null)

    checks = {
        "interaction_generates_more_edge_correlation_than_null":
            a["same_state_edge_fraction"]["mean"] >
            z["same_state_edge_fraction"]["mean"] + 0.20,
        "adaptive_memory_beats_fixed_interaction":
            a["same_state_edge_fraction"]["mean"] >
            f["same_state_edge_fraction"]["mean"] + 0.10,
        "adaptive_memory_reinforces_same_state_edges":
            a["mean_same_state_edge_weight"]["mean"] >
            a["mean_different_state_edge_weight"]["mean"],
        "null_remains_near_uncorrelated":
            abs(z["same_state_edge_fraction"]["mean"] - 0.5) < 0.08,
        "edge_count_conserved_within_each_run":
            all(x["edge_count"] == y["edge_count"] == q["edge_count"]
                for x, y, q in zip(adaptive, fixed, null)),
    }

    result = {
        "audit": "OMEGA_ENDOGENOUS_CORRELATION_AUDIT_006",
        "parameters": {
            "nodes": N,
            "steps_per_run": STEPS,
            "independent_seeds_per_condition": SEEDS,
            "initial_edge_probability": EDGE_PROBABILITY,
            "initial_edge_weight": INITIAL_WEIGHT,
            "logistic_beta": BETA,
            "memory_gain": MEMORY_GAIN,
            "memory_decay": MEMORY_DECAY,
            "weight_bounds": [MIN_WEIGHT, MAX_WEIGHT],
        },
        "conditions": {
            "adaptive_memory": a,
            "fixed_interaction_no_memory": f,
            "uncoupled_random_state_null": z,
        },
        "checks": checks,
        "status": "PASS" if all(checks.values()) else "FAIL",
        "scope": "finite synthetic model; not proof of universal self-organization",
    }
    print(json.dumps(result, indent=2, ensure_ascii=False))
    if result["status"] != "PASS":
        raise SystemExit(1)

if __name__ == "__main__":
    main()

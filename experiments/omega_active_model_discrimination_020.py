#!/usr/bin/env python3
"""Ω-020: active discrimination of observationally equivalent causal models.

Candidate A: X -> Y.
Candidate B: U -> X and U -> Y (latent common cause).
Passive observations satisfy X=U and Y=U in both models.
The intervention flips X while holding U fixed across paired branches.
"""
import json
from pathlib import Path
import numpy as np

SEEDS = range(2000, 2200)
N_PASSIVE = 500
N_INTERVENTION = 200
NOISE_LEVELS = [0.0, 0.01, 0.05, 0.10]

def simulate(seed, noise, world):
    rng = np.random.default_rng(seed)
    u = rng.integers(0, 2, N_PASSIVE, dtype=np.int8)
    x = u.copy()
    y = u.copy()
    if noise:
        x ^= (rng.random(N_PASSIVE) < noise).astype(np.int8)
        y ^= (rng.random(N_PASSIVE) < noise).astype(np.int8)

    ui = rng.integers(0, 2, N_INTERVENTION, dtype=np.int8)
    x_base = ui.copy()
    x_do = 1 - x_base
    if world == "causal":
        y_base, y_do = x_base.copy(), x_do.copy()
    elif world == "common_cause":
        y_base, y_do = ui.copy(), ui.copy()
    else:
        raise ValueError(world)
    if noise:
        y_base ^= (rng.random(N_INTERVENTION) < noise).astype(np.int8)
        y_do ^= (rng.random(N_INTERVENTION) < noise).astype(np.int8)
    return float(np.mean(y_base != y_do))

def main():
    results = []
    for noise in NOISE_LEVELS:
        for world in ("causal", "common_cause"):
            effects = [simulate(seed, noise, world) for seed in SEEDS]
            mean = float(np.mean(effects))
            sd = float(np.std(effects, ddof=1))
            selected = "causal" if mean > 0.5 else "common_cause"
            results.append({
                "noise": noise, "true_world": world,
                "mean_paired_output_change": mean,
                "sd_across_seeds": sd,
                "correct_model_selected": selected == world,
                "selected_model": selected,
                "systems": len(SEEDS),
                "intervention_pairs_per_system": N_INTERVENTION
            })

    negative_control = {}
    for noise in NOISE_LEVELS:
        values = []
        for seed in SEEDS:
            rng = np.random.default_rng(seed + 90000)
            u = rng.integers(0, 2, N_INTERVENTION, dtype=np.int8)
            y0, y1 = u.copy(), u.copy()
            if noise:
                y0 ^= (rng.random(N_INTERVENTION) < noise).astype(np.int8)
                y1 ^= (rng.random(N_INTERVENTION) < noise).astype(np.int8)
            values.append(float(np.mean(y0 != y1)))
        negative_control[str(noise)] = float(np.mean(values))

    output = {
        "experiment": "Ω-020",
        "candidate_models": {
            "A": "direct causal model X -> Y",
            "B": "latent common-cause model U -> X and U -> Y"
        },
        "passive_observations": "X=U and Y=U; both models predict identical observational data",
        "intervention": "paired do(X := 1-X), holding latent U fixed across paired branches",
        "decision_rule": "select causal model if mean paired output-change rate > 0.5; otherwise select common-cause model",
        "noise_levels": NOISE_LEVELS,
        "systems_per_condition": len(SEEDS),
        "passive_samples_per_system": N_PASSIVE,
        "intervention_pairs_per_system": N_INTERVENTION,
        "results": results,
        "negative_control_unrelated_intervention_mean_change": negative_control,
        "limitations": [
            "Synthetic binary models with deliberately observationally equivalent construction.",
            "The intervention operator is assumed available and correctly implemented.",
            "This experiment discriminates this candidate pair; it does not discover arbitrary causal graphs.",
            "Noise is independent bit-flip measurement noise."
        ]
    }
    Path("OMEGA_020_RESULTS.json").write_text(json.dumps(output, indent=2) + "\\n")
    print(json.dumps(output, indent=2))

if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Ω-009: adaptive boundary gating around a minimal internal anchor.

The system is given a small coherent seed as an initial condition, but is not
given its semantic label or the identities of matching external nodes.
A similarity-driven permeability gate decides how much external input updates
the internal memory. Evaluation labels are hidden from the controller.
NumPy only.
"""
import json
import numpy as np

NODES = 60
DIM = 4
STEPS = 5000
SEEDS = 30
NOISE = 0.50
GATE_THRESHOLD = 0.72
MEMORY_RATE = 0.005

def cosine(a, b):
    return float(a @ b / (np.linalg.norm(a) * np.linalg.norm(b) + 1e-9))

def run(seed, adaptive=True, coherent_anchor=True):
    rng = np.random.default_rng(seed)
    hidden_family = np.array([0] * 20 + [1] * 20 + [2] * 20)
    rng.shuffle(hidden_family)
    prototypes = np.eye(DIM)[:3]
    signals = prototypes[hidden_family] + rng.normal(0, NOISE, (NODES, DIM))

    # Initial anchor is an explicit initial condition, not a discovered fact.
    # Its semantic family label is never supplied to the update mechanism.
    if coherent_anchor:
        anchor = np.where(hidden_family == 0)[0][:6]
    else:
        anchor = rng.choice(NODES, 6, replace=False)
    memory = signals[anchor].mean(axis=0)

    permeability = np.full(NODES, 0.5)
    for _ in range(STEPS):
        i = int(rng.integers(NODES))
        incoming = signals[i] + rng.normal(0, NOISE, DIM)
        similarity = cosine(memory, incoming)
        if adaptive:
            target = 1.0 / (1.0 + np.exp(-12.0 * (similarity - GATE_THRESHOLD)))
            permeability[i] = 0.90 * permeability[i] + 0.10 * target
            gate = permeability[i]
        else:
            gate = 0.5
        memory = (1.0 - MEMORY_RATE) * memory + MEMORY_RATE * gate * incoming

    alignment = np.array([cosine(memory, p) for p in prototypes])
    # Hidden family labels are used only after the run for evaluation.
    return {
        "target_alignment": float(alignment[0]),
        "other_family_alignment_mean": float(alignment[1:].mean()),
        "target_separation": float(alignment[0] - alignment[1:].mean()),
        "matching_family_gate_mean": float(permeability[hidden_family == 0].mean()),
        "other_family_gate_mean": float(permeability[hidden_family != 0].mean()),
        "gate_selectivity": float(
            permeability[hidden_family == 0].mean() -
            permeability[hidden_family != 0].mean()
        ),
    }

def summarize(adaptive, coherent_anchor):
    rows = [run(seed, adaptive, coherent_anchor) for seed in range(SEEDS)]
    return {
        key: float(np.mean([row[key] for row in rows]))
        for key in rows[0]
    }

def main():
    regimes = {
        "adaptive_gate_coherent_anchor": summarize(True, True),
        "fixed_gate_coherent_anchor": summarize(False, True),
        "adaptive_gate_unstructured_anchor_control": summarize(True, False),
        "fixed_gate_unstructured_anchor_control": summarize(False, False),
    }
    adaptive = regimes["adaptive_gate_coherent_anchor"]
    fixed = regimes["fixed_gate_coherent_anchor"]
    null = regimes["adaptive_gate_unstructured_anchor_control"]
    checks = {
        "adaptive_gate_improves_target_separation":
            adaptive["target_separation"] > fixed["target_separation"] + 0.15,
        "adaptive_gate_is_selective":
            adaptive["gate_selectivity"] > 0.05,
        "unstructured_anchor_has_weaker_separation":
            adaptive["target_separation"] > null["target_separation"] + 0.15,
        "fixed_gate_has_no_gate_selectivity":
            abs(fixed["gate_selectivity"]) < 1e-12,
    }
    result = {
        "audit": "OMEGA_ADAPTIVE_BOUNDARY_GATE_AUDIT_009",
        "parameters": {
            "nodes": NODES, "signal_dimensions": DIM,
            "updates_per_run": STEPS, "independent_seeds": SEEDS,
            "noise_sigma": NOISE, "gate_threshold": GATE_THRESHOLD,
            "memory_rate": MEMORY_RATE, "anchor_size": 6,
        },
        "rule": (
            "Compare incoming signal with internal memory. Adaptive permeability "
            "moves toward a sigmoid of similarity; accepted signal updates memory "
            "in proportion to permeability. Fixed control uses constant permeability "
            "0.5. Hidden family labels are evaluation-only."
        ),
        "regimes": regimes,
        "checks": checks,
        "status": "PASS" if all(checks.values()) else "FAIL",
        "scope": (
            "finite synthetic boundary-control model; initial coherent anchor is "
            "supplied, so boundary and core do not emerge from a blank state"
        ),
    }
    print(json.dumps(result, indent=2, ensure_ascii=False))
    if result["status"] != "PASS":
        raise SystemExit(1)

if __name__ == "__main__":
    main()

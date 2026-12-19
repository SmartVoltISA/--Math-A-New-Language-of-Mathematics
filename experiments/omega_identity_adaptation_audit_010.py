#!/usr/bin/env python3
"""Ω-010: identity retention under environmental change.

Three policies: rigid gate, fully open update, and adaptive candidate memory.
The adaptive policy promotes a novel pattern only after 8 mutually coherent
observations. Includes a random-noise-only negative control.
"""
import json
import numpy as np

DIM = 12
STEPS = 3000
SEEDS = 50
CONFIRMATIONS = 8
SIM_THRESHOLD = 0.65

def prototypes():
    p0 = np.r_[np.ones(DIM // 2), -np.ones(DIM // 2)]
    return p0, -p0

def run(seed, mode, noise_only=False):
    rng = np.random.default_rng(seed)
    p0, p1 = prototypes()
    core = p0.copy()
    candidate = None
    streak = 0
    promotions = 0
    rejected = 0
    phase_alignments = []

    for t in range(STEPS):
        if noise_only:
            target = None
        else:
            target = p0 if t < 1000 or t >= 2000 else p1

        x = rng.normal(0, 1, DIM) if target is None else target + rng.normal(0, 0.65, DIM)
        x = x / (np.linalg.norm(x) + 1e-12)
        similarity = float(x @ (core / (np.linalg.norm(core) + 1e-12)))

        if mode == "rigid":
            if similarity > 0.80:
                core = 0.99 * core + 0.01 * x
            else:
                rejected += 1
        elif mode == "open":
            core = 0.90 * core + 0.10 * x
        elif mode == "adaptive":
            if similarity > SIM_THRESHOLD:
                core = 0.98 * core + 0.02 * x
                candidate = None
                streak = 0
            else:
                if candidate is None:
                    candidate = x.copy()
                    streak = 1
                else:
                    coherence = float(x @ (candidate / (np.linalg.norm(candidate) + 1e-12)))
                    if coherence > SIM_THRESHOLD:
                        candidate = 0.80 * candidate + 0.20 * x
                        streak += 1
                    else:
                        candidate = x.copy()
                        streak = 1
                if streak >= CONFIRMATIONS:
                    core = candidate.copy()
                    candidate = None
                    streak = 0
                    promotions += 1
        else:
            raise ValueError(mode)

        if t in (999, 1999, 2999):
            reference = p1 if t == 1999 else p0
            phase_alignments.append(float(core @ reference / (np.linalg.norm(core) * np.linalg.norm(reference))))

    alignment = float(core @ p0 / (np.linalg.norm(core) * np.linalg.norm(p0)))
    return {
        "alignment_phase_1_p0": phase_alignments[0],
        "alignment_phase_2_p1": phase_alignments[1],
        "alignment_phase_3_p0": phase_alignments[2],
        "final_alignment_to_original": alignment,
        "promotions": promotions,
        "rejected_fraction": rejected / STEPS,
    }

def aggregate(mode, noise_only=False):
    rows = [run(seed, mode, noise_only) for seed in range(SEEDS)]
    return {k: float(np.mean([r[k] for r in rows])) for k in rows[0]}

def main():
    results = {
        "environment_changes_p0_to_p1_to_p0": {
            mode: aggregate(mode) for mode in ("rigid", "open", "adaptive")
        },
        "unstructured_random_noise_control": {
            mode: aggregate(mode, True) for mode in ("rigid", "open", "adaptive")
        },
    }
    checks = {
        "rigid_policy_rejects_novel_environment":
            results["environment_changes_p0_to_p1_to_p0"]["rigid"]["rejected_fraction"] > 0.45,
        "adaptive_policy_promotes_repeated_novel_pattern":
            results["environment_changes_p0_to_p1_to_p0"]["adaptive"]["promotions"] >= 1.0,
        "adaptive_retains_original_after_environment_returns":
            results["environment_changes_p0_to_p1_to_p0"]["adaptive"]["final_alignment_to_original"] > 0.95,
        "adaptive_does_not_promote_unstructured_noise":
            results["unstructured_random_noise_control"]["adaptive"]["promotions"] == 0.0,
    }
    out = {
        "audit": "OMEGA_IDENTITY_ADAPTATION_AUDIT_010",
        "parameters": {
            "dimension": DIM, "steps": STEPS, "seeds": SEEDS,
            "signal_noise_sd": 0.65, "candidate_confirmations": CONFIRMATIONS,
            "candidate_coherence_threshold": SIM_THRESHOLD,
        },
        "adaptive_policy": (
            "Familiar inputs update core slowly. Novel inputs enter candidate memory. "
            "A candidate is promoted only after eight mutually coherent observations. "
            "Random unstructured inputs should not form a stable candidate."
        ),
        "results": results,
        "checks": checks,
        "status": "PASS" if all(checks.values()) else "FAIL",
        "scope": "finite synthetic memory-and-gating model; no universal claim",
    }
    print(json.dumps(out, indent=2, ensure_ascii=False))
    if out["status"] != "PASS":
        raise SystemExit(1)

if __name__ == "__main__":
    main()

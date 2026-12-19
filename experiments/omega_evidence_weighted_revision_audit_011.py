#!/usr/bin/env python3
"""Ω-011: evidence-weighted knowledge revision with transient-noise control."""
import json
import math
import numpy as np

STEPS = 1500
SEEDS = 100
PROMOTION_COUNT = 40
LOG_LR_THRESHOLD = math.log(100)

def environment(t, scenario):
    if scenario == "real_change":
        return 0 if t < 500 or t >= 1000 else 1
    # A brief coherent burst is deliberately not a lasting environmental change.
    return 1 if 700 <= t < 730 else 0

def run(seed, scenario, policy):
    rng = np.random.default_rng(seed)
    core = 0
    candidate = None
    candidate_support = 0
    log_evidence = 0.0
    promotions = 0
    false_promotions = 0
    correct = []

    for t in range(STEPS):
        truth = environment(t, scenario)
        observation = truth if rng.random() < 0.90 else 1 - truth

        if policy == "fixed":
            pass
        elif policy == "naive":
            # Immediate revision on a single contradictory observation.
            if observation != core:
                core = observation
                promotions += 1
                if scenario == "transient_burst" and truth == 0:
                    false_promotions += 1
        elif policy == "evidence_weighted":
            if observation == core:
                if candidate_support:
                    candidate_support = max(0, candidate_support - 1)
                    log_evidence = max(0.0, log_evidence - math.log(9))
                    if candidate_support == 0:
                        candidate = None
                        log_evidence = 0.0
            else:
                if candidate is None:
                    candidate = observation
                    candidate_support = 1
                    log_evidence = math.log(9)
                elif observation == candidate:
                    candidate_support += 1
                    log_evidence += math.log(9)
                else:
                    candidate_support = max(0, candidate_support - 1)
                    log_evidence = max(0.0, log_evidence - math.log(9))
                    if candidate_support == 0:
                        candidate = None
                        log_evidence = 0.0

            if (candidate is not None
                    and candidate_support >= PROMOTION_COUNT
                    and log_evidence >= LOG_LR_THRESHOLD):
                core = candidate
                promotions += 1
                if scenario == "transient_burst" and truth == 0:
                    false_promotions += 1
                candidate = None
                candidate_support = 0
                log_evidence = 0.0

        correct.append(int(core == truth))

    if scenario == "real_change":
        phase_accuracy = [
            float(np.mean(correct[:500])),
            float(np.mean(correct[500:1000])),
            float(np.mean(correct[1000:]))
        ]
    else:
        phase_accuracy = [
            float(np.mean(correct[:700])),
            float(np.mean(correct[700:730])),
            float(np.mean(correct[730:]))
        ]
    return {
        "phase_accuracy": phase_accuracy,
        "promotions": promotions,
        "false_promotions": false_promotions,
    }

def aggregate(scenario, policy):
    rows = [run(seed, scenario, policy) for seed in range(SEEDS)]
    return {
        "phase_accuracy": np.mean([r["phase_accuracy"] for r in rows], axis=0).tolist(),
        "mean_promotions": float(np.mean([r["promotions"] for r in rows])),
        "total_false_promotions": int(sum(r["false_promotions"] for r in rows)),
    }

def main():
    results = {
        scenario: {
            policy: aggregate(scenario, policy)
            for policy in ("fixed", "naive", "evidence_weighted")
        }
        for scenario in ("real_change", "transient_burst")
    }
    adaptive_change = results["real_change"]["evidence_weighted"]
    adaptive_noise = results["transient_burst"]["evidence_weighted"]
    checks = {
        "fixed_memory_fails_during_real_change":
            results["real_change"]["fixed"]["phase_accuracy"][1] < 0.01,
        "naive_policy_has_many_unnecessary_revisions":
            results["transient_burst"]["naive"]["mean_promotions"] > 100,
        "evidence_policy_adapts_to_sustained_change":
            adaptive_change["mean_promotions"] >= 1.5
            and adaptive_change["phase_accuracy"][1] > 0.85,
        "evidence_policy_rejects_short_transient":
            adaptive_noise["total_false_promotions"] == 0
            and adaptive_noise["mean_promotions"] == 0.0,
        "evidence_policy_recovers_original_after_return":
            adaptive_change["phase_accuracy"][2] > 0.85,
    }
    output = {
        "audit": "OMEGA_EVIDENCE_WEIGHTED_REVISION_AUDIT_011",
        "parameters": {
            "steps": STEPS, "seeds_per_condition": SEEDS,
            "observation_accuracy": 0.90,
            "sustained_change_interval": [500, 1000],
            "transient_burst_interval": [700, 730],
            "candidate_support_required": PROMOTION_COUNT,
            "minimum_likelihood_ratio": 100,
        },
        "results": results,
        "checks": checks,
        "status": "PASS" if all(checks.values()) else "FAIL",
        "scope": "finite synthetic evidence-revision model; not a universal claim",
    }
    print(json.dumps(output, indent=2, ensure_ascii=False))
    if output["status"] != "PASS":
        raise SystemExit(1)

if __name__ == "__main__":
    main()

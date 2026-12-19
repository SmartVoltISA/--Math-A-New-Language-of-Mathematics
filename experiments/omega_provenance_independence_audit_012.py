#!/usr/bin/env python3
"""Ω-012: provenance-aware evidence independence audit."""
import json, math
import numpy as np

SEEDS = 5000
REPORTS = 10
OBS_ACCURACY = 0.80
THRESHOLD = math.log(100)
LOG_LR = math.log(OBS_ACCURACY / (1 - OBS_ACCURACY))

def run(seed, scenario, source_model):
    rng = np.random.default_rng(seed)
    truth = 1 if scenario == "sustained_change" else 0
    rounds = 30 if scenario == "sustained_change" else 1
    independent_evidence = 0.0
    naive_evidence = 0.0
    provenance_promoted = False
    naive_promoted = False
    for _ in range(rounds):
        p = OBS_ACCURACY if truth == 1 else 1 - OBS_ACCURACY
        if source_model == "independent":
            reports = (rng.random(REPORTS) < p).astype(int)
            # Each source is an independent observation.
            llrs = np.where(reports == 1, LOG_LR, -LOG_LR)
            independent_evidence += float(llrs.sum())
            naive_evidence += float(llrs.sum())
        elif source_model == "shared_root":
            root_observation = int(rng.random() < p)
            reports = np.repeat(root_observation, REPORTS)
            # Provenance-aware score counts the causal root once.
            root_llr = LOG_LR if root_observation == 1 else -LOG_LR
            independent_evidence += root_llr
            # Naive score incorrectly treats ten copies as ten independent reports.
            naive_evidence += REPORTS * root_llr
        else:
            raise ValueError(source_model)
        provenance_promoted |= independent_evidence >= THRESHOLD
        naive_promoted |= naive_evidence >= THRESHOLD
    return provenance_promoted, naive_promoted

def aggregate(scenario, source_model):
    rows = [run(seed, scenario, source_model) for seed in range(SEEDS)]
    return {
        "provenance_aware_promotion_rate": float(np.mean([x[0] for x in rows])),
        "naive_report_count_promotion_rate": float(np.mean([x[1] for x in rows])),
    }

def main():
    results = {
        scenario: {
            model: aggregate(scenario, model)
            for model in ("independent", "shared_root")
        }
        for scenario in ("sustained_change", "transient_false_signal")
    }
    checks = {
        "independent_sources_detect_sustained_change":
            results["sustained_change"]["independent"]["provenance_aware_promotion_rate"] > 0.95,
        "shared_root_is_not_counted_as_ten_independent_sources":
            results["sustained_change"]["shared_root"]["provenance_aware_promotion_rate"] <
            results["sustained_change"]["independent"]["provenance_aware_promotion_rate"],
        "naive_duplicate_count_inflates_transient_promotions":
            results["transient_false_signal"]["shared_root"]["naive_report_count_promotion_rate"] > 0.10,
        "provenance_aware_rejects_single_shared_root_burst":
            results["transient_false_signal"]["shared_root"]["provenance_aware_promotion_rate"] == 0.0,
        "independent_sources_reject_single_transient_batch":
            results["transient_false_signal"]["independent"]["provenance_aware_promotion_rate"] == 0.0,
    }
    out = {
        "audit": "OMEGA_PROVENANCE_INDEPENDENCE_AUDIT_012",
        "parameters": {
            "seeds_per_condition": SEEDS, "reports_per_round": REPORTS,
            "observation_accuracy": OBS_ACCURACY,
            "likelihood_ratio_threshold": 100,
            "sustained_change_rounds": 30, "transient_signal_rounds": 1,
        },
        "results": results,
        "checks": checks,
        "status": "PASS" if all(checks.values()) else "FAIL",
        "scope": "finite synthetic source-dependence audit; not a general truth detector",
    }
    print(json.dumps(out, indent=2, ensure_ascii=False))
    if out["status"] != "PASS":
        raise SystemExit(1)

if __name__ == "__main__":
    main()

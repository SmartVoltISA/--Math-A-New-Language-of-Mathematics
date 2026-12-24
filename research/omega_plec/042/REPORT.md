# Ω/PLEC 042 — Noisy mechanism discovery and misleading analogies

## Design
- Seed: 42042; 600 synthetic systems; 30 candidate mechanisms/system; 8 truly relevant candidates.
- Conditions: CLEAN, NOISY, AMBIGUOUS, MISLEADING_ANALOGY, CORRELATED_NOISE.
- Policies: SIMILARITY_ONLY, MULTI_EVIDENCE_GATE, RELIABILITY_WEIGHTED, ABSTAIN_IF_UNCERTAIN.
- Similarity is informative but intentionally misleading for four irrelevant candidates per system.
- Evidence channels degrade under noisy/ambiguous conditions; two channels share a common-mode error in CORRELATED_NOISE.
- Ground-truth relevance is used only for scoring, never by policies.
- Abstention uses a heuristic confidence proxy, not calibrated probability.

## Selected results
| Condition | Policy | F1 | False transfer rate | Coverage | Utility |
|---|---|---:|---:|---:|---:|
| CLEAN | SIMILARITY_ONLY | 0.7855 | 0.1940 | 1.000 | 0.0920 |
| CLEAN | MULTI_EVIDENCE_GATE | 0.9251 | 0.0386 | 1.000 | 0.2103 |
| NOISY | SIMILARITY_ONLY | 0.7737 | 0.1999 | 1.000 | 0.0805 |
| NOISY | MULTI_EVIDENCE_GATE | 0.7898 | 0.1002 | 1.000 | 0.1026 |
| AMBIGUOUS | SIMILARITY_ONLY | 0.7631 | 0.2060 | 1.000 | 0.0702 |
| AMBIGUOUS | MULTI_EVIDENCE_GATE | 0.6407 | 0.1883 | 1.000 | -0.0277 |
| MISLEADING_ANALOGY | SIMILARITY_ONLY | 0.7749 | 0.2017 | 1.000 | 0.0814 |
| MISLEADING_ANALOGY | MULTI_EVIDENCE_GATE | 0.8003 | 0.1340 | 1.000 | 0.1071 |
| CORRELATED_NOISE | SIMILARITY_ONLY | 0.7722 | 0.2021 | 1.000 | 0.0788 |
| CORRELATED_NOISE | MULTI_EVIDENCE_GATE | 0.7747 | 0.1217 | 1.000 | 0.0881 |

## Key finding
Multi-evidence gating sharply reduced false transfer in clean and misleading-analogy conditions, but under ambiguous evidence its utility and F1 were worse than similarity-only. No single admission policy dominates all contexts.

The abstention heuristic reduced coverage and often reduced utility; in this version it is not calibrated. It must not be treated as a validated uncertainty mechanism.

## Limitations
- Synthetic evidence generation, not a real-world benchmark.
- Peer agreement is not ground truth and can be fooled by common-mode errors.
- Similarity is deliberately confounded for selected irrelevant candidates.
- Confidence proxy is not calibrated; risk-coverage calibration is required.
- Next: calibrate confidence on separate validation systems and test selective prediction on held-out systems with a target error bound.
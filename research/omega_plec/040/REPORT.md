# Ω/PLEC 040 — Persistent mechanisms and context-dependent recombination

## Design and correction
- Corrected run seed: 40041; 500 systems; 24 reusable mechanisms; 6 tasks; 180 episodes/system.
- First 90 episodes learn/rehearse tasks 0–2; next 90 episodes exercise tasks 3–5, which are recombinations of previously encountered mechanisms.
- Policies: DELETE_OLD, ARCHIVE_INACTIVE, REACTIVATE_BY_CONTEXT, RECOMBINE_LIBRARY, RECOMBINE_WITH_TRANSFER_CHECK.
- Outcomes are synthetic composition utilities with stochastic noise. Success threshold: 0.70.
- Ground-truth task construction is used by the simulator; no claim of real-world learning is made.
- A first draft used 30 episodes while the phase split expected 90+90; it produced no recombination phase and invalid empty contrasts. That draft is discarded. All reported results below are from this corrected 180-episode run.

## Summary
| Policy | Phase | Utility | Success |
|---|---|---:|---:|
| DELETE_OLD | RECOMBINED_TASKS | 0.6610 | 0.1527 |
| ARCHIVE_INACTIVE | RECOMBINED_TASKS | 0.7000 | 0.6040 |
| REACTIVATE_BY_CONTEXT | RECOMBINED_TASKS | 0.8748 | 0.9887 |
| RECOMBINE_LIBRARY | RECOMBINED_TASKS | 0.9648 | 0.9970 |
| RECOMBINE_WITH_TRANSFER_CHECK | RECOMBINED_TASKS | 0.9649 | 0.9968 |

## Paired contrasts vs DELETE_OLD (95% bootstrap CI)
| Policy | Utility difference | 95% CI |
|---|---:|---:|
| ARCHIVE_INACTIVE | +0.0390 | [0.0387, 0.0393] |
| REACTIVATE_BY_CONTEXT | +0.2138 | [0.2132, 0.2144] |
| RECOMBINE_LIBRARY | +0.3038 | [0.3032, 0.3044] |
| RECOMBINE_WITH_TRANSFER_CHECK | +0.3039 | [0.3033, 0.3045] |

## Negative control
- Mean true overlap with learned base-mechanism pool: 0.9369
- Mean shuffled same-size overlap: 0.4077

## Limitations
- The generator deliberately creates tasks that reuse mechanisms; this tests the proposed architecture under a favorable, known transfer structure.
- Policy composition multipliers are explicit simulator assumptions; effect sizes are not empirical laws.
- Similarity-based confidence is a proxy, not calibrated epistemic uncertainty.
- Negative control checks mechanism overlap, not full end-to-end reasoning.
- This is not evidence of human learning or AGI capability. External task benchmarks are required.
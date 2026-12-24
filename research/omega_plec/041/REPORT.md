# Ω/PLEC 041 — Transfer with genuinely novel mechanisms

## Design
- Seed: 41041; 500 synthetic systems; 30 possible mechanisms.
- Three familiar tasks use mechanisms 0–23. Three later tasks recombine familiar mechanisms and introduce two previously unseen mechanisms (24–29).
- 180 episodes/system: 90 familiar rehearsal, 90 novel-composition episodes.
- Policies: DELETE_OLD, ARCHIVE_ONLY, REACTIVATE_KNOWN, COMPOSE_AND_LEARN, COMPOSE_LEARN_WITH_ABSTENTION.
- Novel mechanisms are learnable through repeated exposure only for composition-and-learning policies.
- The simulator's hidden task labels are never read by the policies; they are not used in selection or confidence estimation.
- Success threshold: utility >= 0.70. The confidence proxy is based on mechanism coverage, not calibrated epistemic uncertainty.

## Novel-composition results
| Policy | Utility | Success | Novel mechanism coverage |
|---|---:|---:|---:|
| ARCHIVE_ONLY | 0.1335 | 0.0000 | 0.0000 |
| DELETE_OLD | 0.7835 | 0.9995 | 0.0000 |
| REACTIVATE_KNOWN | 0.8532 | 1.0000 | 0.0000 |
| COMPOSE_AND_LEARN | 0.9328 | 0.9207 | 0.8355 |
| COMPOSE_LEARN_WITH_ABSTENTION | 0.9326 | 0.9198 | 0.8355 |

## Paired differences vs REACTIVATE_KNOWN (95% bootstrap CI)
| Policy | Utility difference | 95% CI |
|---|---:|---:|
| DELETE_OLD | -0.0696 | [-0.0700, -0.0693] |
| ARCHIVE_ONLY | -0.7196 | [-0.7200, -0.7193] |
| COMPOSE_AND_LEARN | +0.0796 | [+0.0787, +0.0805] |
| COMPOSE_LEARN_WITH_ABSTENTION | +0.0794 | [+0.0785, +0.0803] |

## Critical interpretation
The composition-and-learning policies acquired an average 83.55% coverage of the novel mechanisms, while reactivation alone acquired 0%. This is a positive result inside the designed simulator.

However, the abstention policy never abstained in the novel phase: its confidence proxy was too permissive. Therefore this run does NOT validate uncertainty-aware refusal. It only tests exposure-based acquisition and recombination under known task structure.

## Limitations
- The task generator explicitly specifies which mechanisms are familiar and which are new.
- Novel mechanism learning is implemented by a simple exposure accumulator, not autonomous invention or semantic understanding.
- Utility coefficients are simulator assumptions; effect sizes are not empirical laws.
- This is a synthetic transfer mechanism test, not evidence of AGI or human-like learning.
- Next: test noisy/ambiguous mechanism discovery, misleading analogies, and calibrate abstention against actual error.
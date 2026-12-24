# Ω/PLEC 036 — Suppression, trace retention, archive and recovery

## Question
When task A becomes irrelevant during task B, is it better to destroy its relations, keep them active, suppress them from the active horizon, retain a weak trace, or archive them for later retrieval?

## Synthetic design
- 240 paired system seeds × 6 arms = 1,440 runs.
- 48 nodes; 12 task-A edges, 12 task-B edges, 12 novel task-C edges per system.
- A is learned first; B is then trained for 180 steps; A is cued again for up to 100 recovery steps.
- Arms: HARD_DELETE, SUPPRESS_ONLY, WEAK_TRACE, ARCHIVE_MEMORY, KEEP_ACTIVE, RANDOM_TRACE.
- Recovery criterion: at least 80% of A edges cross the active-strength threshold.
- Paired bootstrap: 3,000 resamples over system seeds.

## Main results
| Arm | A recall after return | Steps to 80% recovery | A active during B |
|---|---:|---:|---:|
| HARD_DELETE | 0.9076 | 31.33 | 0.00 |
| SUPPRESS_ONLY | 1.0000 | 1.00 | 0.00 |
| WEAK_TRACE | 0.9337 | 9.42 | 0.00 |
| ARCHIVE_MEMORY | 1.0000 | 1.00 | 0.00 |
| KEEP_ACTIVE | 1.0000 | 1.00 | 1.00 |
| RANDOM_TRACE | 0.9087 | 31.28 | 0.00 |

## Paired contrasts vs HARD_DELETE
| Arm | Metric | Difference | 95% bootstrap CI |
|---|---|---:|---:|
| SUPPRESS_ONLY | A return recall | +0.09236 | [+0.08368, +0.10069] |
| SUPPRESS_ONLY | Recovery steps | -30.325 | [-30.396, -30.254] |
| WEAK_TRACE | A return recall | +0.02604 | [+0.01389, +0.03785] |
| WEAK_TRACE | Recovery steps | -21.908 | [-22.004, -21.816] |
| ARCHIVE_MEMORY | A return recall | +0.09236 | [+0.08403, +0.10069] |
| ARCHIVE_MEMORY | Recovery steps | -30.325 | [-30.400, -30.254] |
| KEEP_ACTIVE | A return recall | +0.09236 | [+0.08403, +0.10069] |
| KEEP_ACTIVE | Recovery steps | -30.325 | [-30.400, -30.254] |

## Interpretation
In this generator, suppressing a relation from the active horizon while preserving its trace, or moving it into a retrievable archive, enables much faster A-return than hard deletion. Weak traces give an intermediate result. Keeping A active also enables immediate return, but it leaves A fully active during B and therefore does not test selective exclusion.

This is a proof-of-mechanism inside a synthetic model, not independent evidence that real cognitive or physical systems use this mechanism. The recovery advantage is partly built into the arm definitions: preserved traces are restored directly, while deleted traces must be relearned.

## Important limitations and next correction
- The B-phase recall metric saturated at 100% under the chosen reinforcement schedule, so it is not used to rank B performance.
- Task-C transfer and false activation under ambiguous/noisy return cues were not adequately tested here.
- The next experiment must equalize restoration cost, impose noisy/partial cues, measure B interference and C false recall, and distinguish retrieval from fresh relearning.
- No canonical Ω/PLEC mechanism should be adopted from this experiment alone.

## Status
036 is an exploratory mechanism test. The supported result is narrow: in this synthetic implementation, preserved-but-suppressed relations are recovered faster than deleted relations. Generalization remains unproven.

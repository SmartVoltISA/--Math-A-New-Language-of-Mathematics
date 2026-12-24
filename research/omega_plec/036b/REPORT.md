# Ω/PLEC 036b — Noisy cue, false activation and transfer

## Question
Can a system restore previously suppressed relations when the return cue is incomplete or noisy, while avoiding activation of irrelevant relations and interference with the current task?

## Model and design
- 240 paired seeds × 3 cue conditions × 5 arms = 3,600 run records.
- 12 learned A relations, 12 B relations, 12 C relations per synthetic system.
- Arms: HARD_DELETE, SUPPRESS_ONLY, WEAK_TRACE, ARCHIVE_MEMORY, RANDOM_TRACE.
- Cue conditions: CLEAN_PARTIAL (8 visible relations, low noise), NOISY_PARTIAL (8 visible relations, moderate noise), AMBIGUOUS (4 visible relations, high noise).
- Retrieval uses a fixed cosine-similarity threshold of 0.30.
- B interference measures retained A relations that cross the threshold under a B cue.
- Cross-task false activation counts B/C relations crossing the A-cue threshold.
- C transfer is a proxy: fraction of stored A relations matching a C cue. It is not a task-success metric.
- Paired bootstrap confidence intervals use system seeds (3,000 resamples).

## A-relation recovery
| Cue | Arm | Mean A recall |
|---|---|---:|
| Clean partial | Suppress only | 0.6587 |
| Clean partial | Archive | 0.6587 |
| Clean partial | Weak trace | 0.2583 |
| Clean partial | Hard delete (relearn cap) | 0.1667 |
| Clean partial | Random trace | 0.1104 |
| Noisy partial | Suppress only | 0.2326 |
| Noisy partial | Archive | 0.2326 |
| Noisy partial | Weak trace | 0.1646 |
| Noisy partial | Hard delete (relearn cap) | 0.1667 |
| Noisy partial | Random trace | 0.1191 |
| Ambiguous | Suppress only | 0.1941 |
| Ambiguous | Archive | 0.1941 |
| Ambiguous | Weak trace | 0.1434 |
| Ambiguous | Hard delete (relearn cap) | 0.1667 |
| Ambiguous | Random trace | 0.1215 |

## Paired contrasts vs hard deletion (A recall; 95% bootstrap CI)
| Cue | Arm | Difference | 95% CI |
|---|---|---:|---:|
| Clean partial | Suppress/archive | +0.4920 | [+0.4743, +0.5097] |
| Clean partial | Weak trace | +0.0917 | [+0.0767, +0.1073] |
| Noisy partial | Suppress/archive | +0.0660 | [+0.0448, +0.0868] |
| Noisy partial | Weak trace | -0.0021 | [-0.0163, +0.0118] |
| Ambiguous | Suppress/archive | +0.0274 | [+0.0080, +0.0476] |
| Ambiguous | Weak trace | -0.0233 | [-0.0361, -0.0097] |

## Interference and false activation
- Under a B cue, retained A traces produced mean A-edge intrusion of 1.40–1.52 edges out of 12 in the suppression/archive/weak-trace arms. Hard deletion produced zero by construction, because no A trace remained.
- Under an A cue, the 24 B/C candidates produced mean cross-task activations of 3.11–3.65 edges. This value was identical across arms because the B/C candidate sets and cue were held constant. It is therefore a property of cue ambiguity in this generator, not evidence that one memory policy is safer.
- The result exposes a real trade-off in the model: preserving relations helps recovery but can permit interference when the cue is misclassified.

## C transfer proxy
The fraction of A traces matching a C cue was approximately 0.12–0.18 for arms retaining A traces. This is only a similarity-based proxy; no useful transfer to a new task has been demonstrated.

## Interpretation
The strongest result is conditional: with a relatively clean partial cue, suppression/archive recover substantially more A relations than hard deletion. As cue quality deteriorates, the advantage shrinks. Weak traces are not consistently better than deletion under noisy or ambiguous cues. Retained traces also intrude under B cues.

Thus the next architectural requirement is not merely preserving information. It is **controlled retrieval**: retain a trace, but require adequate cue confidence and protect the active horizon from cross-task intrusion.

## Limitations
- The synthetic representation uses cosine similarity and hand-set noise levels/thresholds.
- Hard deletion has a fixed two-relation relearning cap during the recovery window; comparisons against it should be interpreted as a mechanism contrast, not a universal benchmark.
- Suppression and archive have identical retrieval access after cue presentation in this implementation; this experiment does not establish a difference between those two mechanisms.
- The cross-task false activation measure is shared across arms by construction.
- C transfer is not task performance.
- No physical, biological, or general cognitive law is established.

## Reproducibility
- 3,600 run records.
- Fixed per-system seeds.
- Deterministic output serialization repeated successfully.
- SHA-256 of raw_runs.csv: 6850f4e01256f2976907686dcb62b052ec47d0beeeda57c6a0a8d45ec61420b5

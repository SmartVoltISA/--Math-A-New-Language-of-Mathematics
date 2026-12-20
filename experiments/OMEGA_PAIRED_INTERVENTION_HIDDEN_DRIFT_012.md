# Ω-012 — Paired Intervention Robustness Under Hidden-State Drift

**Status:** executed locally; deterministic synthetic benchmark.  
**Canonical status:** experimental; Ω-Math v0.9 unchanged.

## Question

How reliable is paired intervention when measurements are noisy, incomplete, hidden variables may change between the paired observations, and the interaction graph changes over time?

## Protocol

- 6 observed binary nodes and 2 latent binary nodes.
- Three independent epochs, each with a newly generated graph and Boolean mechanisms.
- 2,500 random base states per epoch.
- Each observed node is flipped separately to form an intervention branch.
- Stable condition: hidden bits remain fixed between baseline and intervention.
- Drift condition: each hidden bit independently flips with 15% probability before the intervention branch.
- Measurement noise: 2% independent bit flips.
- Missing measurements: 5%.
- The learner marks an observed edge when the paired output difference rate exceeds 8%.
- Deterministic seeds; standard-library implementation.

## Executed results

### Hidden state held fixed

| Epoch | True visible edges | Inferred | TP | FP | FN | Precision | Recall |
|---|---:|---:|---:|---:|---:|---:|---:|
| 0 | 8 | 7 | 7 | 0 | 1 | 100% | 87.50% |
| 1 | 9 | 6 | 6 | 0 | 3 | 100% | 66.67% |
| 2 | 8 | 4 | 4 | 0 | 4 | 100% | 50.00% |

### Hidden state drifts between paired observations

| Epoch | True visible edges | Inferred | TP | FP | FN | Precision | Recall |
|---|---:|---:|---:|---:|---:|---:|---:|
| 0 | 8 | 22 | 7 | 15 | 1 | 31.82% | 87.50% |
| 1 | 9 | 16 | 6 | 10 | 3 | 37.50% | 66.67% |
| 2 | 8 | 10 | 4 | 6 | 4 | 40.00% | 50.00% |

True visible graph symmetric differences between successive epochs: 7 and 15 edges.

## Interpretation

1. Even with hidden state fixed, measurement noise, missingness, and the simple 8% effect threshold caused false negatives. The method did not recover the complete graph.
2. When hidden state drifted between paired measurements, false positives increased sharply. A change in a hidden variable can imitate an effect of the intervened observed variable.
3. The same sensitivity pattern persisted across all three changing graph regimes.
4. The experiment demonstrates a failure mode: paired intervention is not reliable unless the intervention pair is sufficiently controlled or hidden-state drift is measured/modelled.

## Limitations

- Synthetic deterministic Boolean mechanisms.
- The experimenter knows the true graph to score the result.
- The 8% threshold is fixed in advance but not optimized across noise/drift conditions.
- Latent drift is simulated as independent bit flips, not a general hidden dynamical process.
- No confidence intervals or repeated-seed sensitivity sweep are included.
- This experiment does not infer the number or identity of latent variables.

## Decision

**Partial pass:** the experiment detects many real visible dependencies under stable hidden state, but does not recover the full graph.

**Failure under drift:** latent-state changes produce substantial spurious edges. Causal conclusions from paired differences must be qualified when pair stability cannot be established.

## Next falsification step

Run a preregistered parameter sweep over measurement noise, missingness, and latent drift; compare fixed thresholds with uncertainty-aware tests and explicit drift controls. Include shuffled-pair negative controls and report confidence intervals across independent seeds.

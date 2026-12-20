# Ω-010 — Passive Observation, Hidden Variables & Abstention

**Status:** executed locally; deterministic synthetic benchmark.  
**Canonical status:** experimental only; Ω-Math v0.9 unchanged.

## Question

Can a learner infer predictive structure from passive autonomous trajectories when the generator contains unobserved variables, the learner is not told the hidden-variable count, and no per-step active probing is performed? Can it abstain when near-equivalent models disagree?

## Protocol

- Generator: 8 binary state variables, of which only 6 are exposed to the learner; 2 are latent.
- 120 independent trajectories, 80 states each; 9,480 observed transitions.
- Each trajectory begins from an independent random initial state. After initialization, the system evolves autonomously; there is no per-step randomized input.
- Each node has a deterministic Boolean truth table with 1–3 parent variables.
- Learner sees only six observed current-state bits and the next-state bit for each observed target.
- Candidate models use arbitrary truth tables over 0–3 observed inputs.
- Entire trajectories are split into train (80), validation (20), and test (20), avoiding leakage from adjacent time steps.
- Abstention rule: validation accuracy at least 92%, and no near-optimal candidate (within 0.5 percentage points) may disagree with the selected model on held-out predictions.
- The learner is not given the number of latent variables. The generator's hidden count is disclosed only in the audit report after inference.

## Executed results

| Observed target | Decision | Validation accuracy | Held-out accuracy | Inferred observed inputs |
|---|---|---:|---:|---|
| 0 | IDENTIFIED | 100.00% | 100.00% | 1, 2 |
| 1 | IDENTIFIED | 99.75% | 99.75% | none (constant model) |
| 2 | ABSTAIN | 99.68% | 99.24% | 0, 1 (candidate only) |
| 3 | IDENTIFIED | 100.00% | 100.00% | 2 |
| 4 | IDENTIFIED | 100.00% | 100.00% | 3 |
| 5 | IDENTIFIED | 100.00% | 100.00% | 4 |

Summary:
- 5 of 6 targets passed the predictive identification rule.
- 1 of 6 targets abstained because near-best models disagreed on held-out predictions.
- The generator actually contains two latent variables; two observed targets have latent parents.
- Only four targets with no latent parents were identified as such by the audit.
- One target with latent parents was still classified as predictable by a constant rule. This is a key warning: high predictive accuracy does not prove that the true dependency graph has been recovered.

## Interpretation

This experiment shows that passive observations can be sufficient for prediction in some parts of a system, while other parts remain structurally ambiguous. It also demonstrates a useful abstention case: a model can achieve high validation accuracy and still decline to claim identification when near-equivalent models disagree.

It does **not** estimate the true number of hidden variables. The hidden count is unknown to the learner but fixed by the synthetic generator. Inferring latent dimension from observations remains open.

## Limitations

1. The number of observed channels (six) is supplied.
2. Candidate parent sets are limited to observed channels and arity at most three; hidden parents cannot be reconstructed directly.
3. The system is deterministic and synthetic, with independent random initial conditions.
4. The benchmark has no measurement noise or missing values in this version; those should be added after the passive-identifiability baseline is understood.
5. A constant predictor can score highly when autonomous dynamics enter a fixed point or restricted attractor. Prediction accuracy is not equivalent to causal or graph recovery.
6. The abstention rule is a finite-sample heuristic, not a calibrated probability of correctness.

## Decision

**Partial pass:** passive observations support accurate held-out prediction for several observed channels, and the abstention rule rejects one structurally ambiguous target.

**Not proven:** recovery of hidden node count, full graph reconstruction, universal mechanism discovery, or causal identification from passive data.

Do not modify canonical Ω-Math. Preserve this as an experimental result and use the failure cases to design the next test.

## Next test

Introduce controlled variation only after the passive baseline: compare passive trajectories with carefully chosen interventions, and quantify exactly which ambiguities are resolved. Add measurement noise and missingness as separate factors rather than combining them immediately.

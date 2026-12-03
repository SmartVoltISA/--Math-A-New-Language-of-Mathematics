# Ω-0 × Whole–Part × Functional Memory — Combined Audit 001

**Date:** 2026-12-03  
**Status:** Development audit; NOT confirmatory evidence  
**Scope:** Joint exploratory model plus exact-source execution audit  
**No existing preregistered protocol is silently amended by this report.**

## 1. Executive result

The two research lines can be coupled in one explicit toy model:
- infer a graph partition from the current relational structure (normalized-Laplacian Fiedler vector, median split);
- use the partition contrast as macro-level feedback into node-state updates;
- use pair-history memory to influence relation retention/rewiring;
- optionally target crossing edges when rewiring, while preserving edge count, node degrees for each double-edge swap, and graph connectedness.

The 10-seed development run completed 70 arm-runs (7 arms × 10 seeds), 300 updates per arm, with no invalid runs. Every final graph remained connected and retained 120 edges.

**Preliminary signal:** the joint arm had lower perturbation-recovery deviation than the local-only baseline in all 10 seeds. However, its mean improvement over boundary-feedback-only was very small, and it did not outperform the shuffled-memory joint control consistently. The current smoke therefore points to macro/boundary feedback as the dominant visible effect; it does not demonstrate an incremental functional-memory contribution.

This is a small exploratory result, not a confirmatory conclusion or a new Ω-0 law.

## 2. Exact repository source audit

Repository: `SmartVoltISA/--Math-A-New-Language-of-Mathematics`

### Ω-0 runner
- File: `experiments/run_o_zero_confirmatory_001.py`
- Read-back blob SHA: `42271c4a0df1c4f20b9dbd3415710a6a02b08a53`
- Exact-source self-test: PASS.
- Exact-source development smoke: PASS; 75 measurement rows, 0 invalid runs.
- The smoke is non-confirmatory. The full 4-cell × 100-seed × 20-block execution was not run in this audit.

### Whole–Part runner
- File: `experiments/run_whole_part_memory_protocol_002.py`
- Read-back blob SHA: `43c081f1c8ba9a02fbda47c48eabf700a4458a69`
- Exact-source execution audit: FAIL.
- The update loop references undefined names `u`, `v`, `pred`, and `forecast` in the lines constructing `next_agree` and extending the forecast list.
- The self-test also asserts that the withdrawn `pair_agreement_brier` key exists, then asserts that it does not exist. The implementation and test are inconsistent.
- Consequently the stored runner is not a valid execution of Protocol 002. The earlier local 24/24 smoke record does not repair this exact-source failure.
- No full Protocol 002 run was performed.

## 3. Combined model: declared arms

All arms share the same initial graph and node states within each seed. The graph is a connected ring-backbone graph with random shortcuts (N=48, 120 edges). Each arm runs 300 steps; eight nodes are perturbed at step 150.

| Arm | Pair-history | Macro boundary feedback | Boundary-directed rewiring |
|---|---|---|---|
| A local | Off | Off | Off |
| B memory | Aligned | Off | Off |
| C shuffled memory | Shuffled | Off | Off |
| D boundary | Off | On | On |
| E joint | Aligned | On | On |
| F joint-shuffled | Shuffled | On | On |
| G measured-only | Off | Off | Off; boundary is measured |

The endogenous partition is recomputed from the current graph. Macro feedback is derived from the difference between mean node states in the two inferred groups. Pair-history follows exponential decay with coefficient 0.95/0.05. Adaptive edge replacement uses degree-preserving double-edge swaps. A candidate replacement is rolled back if it disconnects the graph.

Primary development metric: mean absolute deviation of the global absolute order parameter from its pre-perturbation baseline over steps 180–299; lower means closer recovery under this operational metric. This metric is not a universal measure of recovery.

## 4. Combined smoke results

- Seeds: 10 (0–9)
- Arms: 7
- Completed arm-runs: 70
- Invalid seeds: 0
- Updates: 300 per arm
- Final edge count: 120 in every run
- Final connectedness: 70/70

Paired seed-level differences in recovery deviation (first arm minus second; negative means the first arm had lower deviation):

| Contrast | Mean difference | Median | Seeds where first arm lower |
|---|---:|---:|---:|
| E joint − A local | -0.10067 | -0.09769 | 10/10 |
| E joint − D boundary | -0.00208 | -0.00416 | 8/10 |
| E joint − F joint-shuffled | -0.00154 | 0.00047 | 4/10 |
| E joint − B memory | -0.12517 | -0.12380 | 10/10 |
| D boundary − A local | -0.09859 | -0.09256 | 10/10 |

These are descriptive paired differences only. No inferential p-values or confidence intervals are claimed from this 10-seed smoke.

## 5. Interpretation

1. The combined model runs and maintains its declared edge-count and connectedness constraints in this smoke.
2. The joint arm is clearly separated from the local-only and memory-only arms on this small sample.
3. The joint arm is almost indistinguishable from boundary-feedback-only on the chosen recovery metric.
4. Aligned memory does not show a reliable advantage over shuffled memory in this smoke (4/10 seeds lower; mean difference is close to zero).
5. Thus the present result does **not** support the claim that functional memory adds a distinct recovery benefit on top of boundary feedback.
6. The stronger apparent contribution is associated with the macro/boundary feedback mechanism. That observation still requires larger, preregistered tests and stronger null controls.

## 6. Limitations and next gates

- This combined model is a new exploratory implementation, not the exact execution of either old runner.
- The 10-seed smoke is underpowered for confirmatory inference.
- The boundary-directed rewiring rule deliberately selects crossing edges and replaces them with within-partition edges; reduced cut fraction is therefore partly built into the intervention and cannot be treated as evidence of spontaneous boundary emergence.
- The chosen Fiedler partition is an operational estimator, not a uniquely real or ontological boundary.
- Memory-shuffle implementation and all update-order details must be frozen and unit-tested before a confirmatory version.
- A clean combined protocol must preregister primary contrasts, seed count, confidence intervals/permutation tests, invalid-run handling, and an independent held-out prediction endpoint if prediction is claimed.
- The existing Whole–Part Protocol 002 runner must be corrected in a new version; do not overwrite its historical source or retroactively treat this combined smoke as Protocol 002 data.
- Ω-0 full confirmatory execution remains pending.

## 7. Decision

**Combined development smoke:** PASS (70/70 arm-runs).  
**Ω-0 exact runner self-test and smoke:** PASS.  
**Whole–Part Protocol 002 exact runner:** FAIL; source defect identified.  
**Combined confirmatory evidence:** NOT ESTABLISHED.  
**Current interpretation:** boundary/macro feedback is the main candidate effect; incremental functional-memory benefit is not demonstrated.

No new primitive, theorem, universal principle, or physical law is admitted.

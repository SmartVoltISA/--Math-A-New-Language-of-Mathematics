# Ω-0 × Whole–Part × Functional Memory — Full Run 001

**Date:** 2026-12-03  
**Status:** Full computational runs completed; interpretation bounded to declared toy models  
**Evidence class:** Reproduced computational experiments / exploratory combined factorial model  
**Repository source references:**  
- Ω-0 runner read-back SHA: `42271c4a0df1c4f20b9dbd3415710a6a02b08a53`  
- Ω-0 protocol read-back SHA: `c9f0318650b5628305882991ec25e9287cceebe9`  
- Whole–Part runner read-back SHA: `43c081f1c8ba9a02fbda47c48eabf700a4458a69`  
- Whole–Part protocol read-back SHA: `52d92c30bce64d23145b41b0cd57d83ff907cf00`

## 1. Executive summary

Two complete computational tracks were run:

1. Ω-0 endogenous-boundary confirmatory design: 4 graph settings × 100 seeds × 20 blocks × 5 conditions = **40,000 condition-block rows**, with **0 invalid runs**.
2. Combined Whole–Part / memory / boundary-feedback factorial model: 100 paired seeds × 7 arms = **700 completed runs**, with **0 invalid runs**.

The combined model shows a large recovery-metric difference for boundary/macro feedback relative to the local-only baseline. Functional memory by itself did not improve the recovery metric; it was worse than local-only in this model. Adding aligned memory to the boundary-feedback arm did not improve recovery relative to boundary feedback alone (paired 95% bootstrap CI crosses zero). Aligned memory did outperform shuffled memory within the boundary-feedback arm.

The Ω-0 experiment shows that a graph-derived partition used directly by a boundary-directed rewiring rule is a more persistent control partition than shuffled or measured-but-unused controls in three of four settings. This result is partly expected by construction: the intervention explicitly selects crossing edges and replaces them with within-partition edges. It demonstrates the control utility of the measured partition under this update rule, not spontaneous boundary emergence or a universal Ω-0 law.

## 2. Execution and source fidelity

The exact GitHub-stored Ω-0 runner and both protocols were fetched and read back using the SHAs above. The stored Ω-0 runner's self-test passed.

For the full Ω-0 run, the algorithm was executed as a faithful local reimplementation of the fetched source logic. Two performance-preserving changes were made:
- use a symmetric partial eigensolver for the two required smallest nonzero Laplacian eigenpairs instead of computing the entire spectrum;
- cache the candidate edge pool between rejected proposals, rebuilding it only after an accepted swap, when the graph actually changes.

The proposal cache preserves the candidate pool and random draws while the graph is unchanged. The eigensolver computes the same requested eigenpairs; eigenvector sign reversal only swaps the two partition labels and leaves the undirected cut and ARI unchanged. This is **not a claim that the exact GitHub file itself was executed as a clean-checkout command**. The source SHA and local execution method are retained here for reproducibility.

The Whole–Part Protocol 002 stored runner was inspected and remains defective: it references undefined `u`, `v`, `pred`, and `forecast`, and its self-test contains contradictory assertions about the withdrawn Brier field. Therefore the 700-run combined model is a separately declared implementation, not execution of that defective stored runner and not a retroactive Protocol 002 result.

## 3. Ω-0 endogenous-boundary experiment

### Design

- Graphs: undirected, unweighted simple connected Erdős–Rényi initial graphs.
- Sizes: N=128 and N=256.
- Expected mean degrees: 8 and 16.
- Replications: 100 seeds per setting (seeds 20261203–20261302).
- Blocks: 20.
- Conditions: A static; B degree-preserving random; C graph-derived boundary; D size-matched shuffled boundary; E boundary measured but unused.
- Partition: normalized-Laplacian Fiedler vector with deterministic median split.
- Update budget: up to 10 successful double-edge swaps per block and 5,000 proposals; B–E matched to the minimum successful count within each seed/block.
- Invariants: edge count and full degree sequence preserved by every accepted double-edge swap.
- Primary endpoint: ARI between the frozen partition at block start and the independently re-estimated partition at block end.

### Execution totals

| Setting | Seeds | Rows | Invalid runs | Eligible seeds (≥10 informative blocks) |
|---|---:|---:|---:|---:|
| N=128, k=8 | 100 | 10,000 | 0 | 4 |
| N=128, k=16 | 100 | 10,000 | 0 | 100 |
| N=256, k=8 | 100 | 10,000 | 0 | 100 |
| N=256, k=16 | 100 | 10,000 | 0 | 100 |
| **Total** | **400** | **40,000** | **0** | **304** |

The sparse N=128, k=8 setting is low-information: 96/100 seeds failed the preregistered threshold of 10 positive-matched blocks. Those seeds remain in the raw data and are not silently replaced. The primary paired inference for this cell is not considered adequately powered.

### Primary results

Mean seed-level ARI difference (C boundary minus control), averaged over positive-matched blocks; 95% paired bootstrap interval; paired sign-flip permutation test. Holm correction covers the six eligible contrasts across the other three graph settings.

| N | k | Contrast | Eligible seeds | Mean ARI difference | 95% bootstrap CI | Holm-adjusted p |
|---:|---:|---|---:|---:|---:|---:|
| 128 | 8 | C − D shuffled | 4 | 0.4499 | [0.3171, 0.5666] | Not inferential |
| 128 | 8 | C − E unused | 4 | 0.4238 | [0.2886, 0.5590] | Not inferential |
| 128 | 16 | C − D shuffled | 100 | 0.4209 | [0.4041, 0.4380] | 0.00006 |
| 128 | 16 | C − E unused | 100 | 0.4099 | [0.3948, 0.4251] | 0.00006 |
| 256 | 8 | C − D shuffled | 100 | 0.4315 | [0.4160, 0.4471] | 0.00006 |
| 256 | 8 | C − E unused | 100 | 0.4076 | [0.3908, 0.4243] | 0.00006 |
| 256 | 16 | C − D shuffled | 100 | 0.3184 | [0.3036, 0.3336] | 0.00006 |
| 256 | 16 | C − E unused | 100 | 0.3235 | [0.3084, 0.3390] | 0.00006 |

### Structural side effects

The boundary-directed arm substantially reduced frozen-cut fraction, as intended by its update rule. Mean component counts in C were:
- N=128, k=8: 1.1295; largest-component fraction 0.9352.
- N=128, k=16: 1.0175; largest-component fraction 0.9912.
- N=256, k=8: 1.1100; largest-component fraction 0.9450.
- N=256, k=16: 1.0000; largest-component fraction 1.0000.

The mean cut fraction in C was 0.0493, 0.1543, 0.0962 and 0.2452 respectively, compared with approximately 0.29–0.36 in the controls. The normalized spectral gap also decreased in C, consistent with the intentionally strengthened partition and, in sparse cases, proximity to fragmentation.

### Ω-0 interpretation

Supported:
- A graph-derived partition can be used as a control variable that produces stronger partition persistence than shuffled or unused partition controls in three adequately informative settings.
- The effect survives the declared edge-count and degree-sequence invariants.
- Sparse N=128, k=8 is not adequately informative under the preregistered matched-budget threshold.

Not supported:
- spontaneous emergence of a boundary;
- boundary causality independent of the explicitly boundary-directed update rule;
- a universal zero/boundary law;
- a new primitive or mathematical theorem.

The result is a bounded control result for this adaptive graph model.

## 4. Combined Whole–Part / memory / boundary-feedback model

### Arms

- A local: local state update, static graph, no macro feedback.
- B memory: pair-history memory in adaptive relation retention/target selection, no macro feedback.
- C shuffled memory: pair-history values shuffled across pairs, no macro feedback.
- D boundary: graph-derived macro feedback and boundary-directed rewiring, no aligned pair-history.
- E joint: macro feedback + boundary-directed rewiring + aligned pair-history memory.
- F joint-shuffled: macro feedback + boundary-directed rewiring + shuffled pair-history.
- G measured-only: boundary measured but excluded from state and relation update.

Shared conditions: N=48; connected ring-backbone initial graph with 24 random shortcuts; 120 initial edges; 300 steps; 8-node perturbation at step 150; 100 paired seeds (0–99). Connectedness guard rolls back a proposed memory-driven edge replacement if it disconnects the graph. Boundary-directed double-edge swaps preserve degrees and are rejected if they disconnect the graph.

The primary recovery metric is mean absolute deviation of the global absolute order parameter from its pre-perturbation baseline over steps 180–299; lower is closer to the chosen baseline. This is a model-specific metric, not a general measure of intelligence, resilience or recovery.

### Run totals and arm means

All 700 runs completed. All final graphs remained connected and had exactly 120 edges.

| Arm | Runs | Mean recovery deviation | SD | Mean cut fraction |
|---|---:|---:|---:|---:|
| A local | 100 | 0.15823 | 0.03462 | 0.16233 |
| B memory | 100 | 0.18724 | 0.03250 | 0.27286 |
| C shuffled memory | 100 | 0.18880 | 0.03492 | 0.27348 |
| D boundary | 100 | 0.04770 | 0.00938 | 0.02131 |
| E joint | 100 | 0.04935 | 0.00951 | 0.02067 |
| F joint-shuffled | 100 | 0.05989 | 0.01804 | 0.03391 |
| G measured-only | 100 | 0.16467 | 0.03479 | 0.16233 |

### Paired contrasts

Mean paired difference (first arm minus second); negative means lower recovery deviation for the first arm. 95% paired bootstrap intervals. Sign-flip p-values were estimated with 100,000 random sign assignments; Holm correction was applied across the four listed contrasts.

| Contrast | Mean difference | 95% bootstrap CI | First arm lower | Holm-adjusted p |
|---|---:|---:|---:|---:|
| D boundary − A local | -0.11053 | [-0.11766, -0.10411] | 100/100 | 0.00004 |
| B memory − A local | +0.02901 | [+0.01954, +0.03851] | 22/100 | 0.00004 |
| E joint − D boundary | +0.00165 | [-0.00106, +0.00421] | 46/100 | 0.22457 |
| E joint − F joint-shuffled | -0.01055 | [-0.01469, -0.00665] | 74/100 | 0.00004 |

The minimum Monte Carlo p-value reported is 1/(100,000+1), not zero.

### Combined-model interpretation

1. Boundary/macro feedback has a large and consistent effect on the chosen recovery metric relative to the local-only arm.
2. Memory alone worsens this metric in this implementation relative to local-only; this does not mean memory is generally harmful, only that this memory rule and parameterization did not help this task.
3. Adding aligned memory to the boundary arm does not improve the metric over boundary alone; the paired interval crosses zero.
4. Aligned memory does outperform shuffled memory within the boundary-feedback arm. This suggests temporal alignment can matter in the combined setting, but it does not establish an incremental benefit over no memory.
5. The measured-only arm is close to local-only, consistent with the requirement that a macro variable must actually enter the transition rule to affect behavior.

## 5. Combined decision

**Strongest supported result:** in these toy models, an explicitly active macro/boundary feedback mechanism changes graph and state dynamics and improves the declared recovery metric relative to a local-only control.

**Not established:** that functional memory adds a distinct improvement over boundary feedback alone; that boundaries spontaneously emerge; that the same result transfers to SPACE, real-world systems, cognition or physical nature.

## 6. Important limitations and next experiments

- The Whole–Part Protocol 002 source runner remains defective and must be corrected in a new version before it can be executed as that protocol.
- The combined model is a new exploratory factorial implementation. It is not Protocol 002 data.
- The combined model's boundary intervention explicitly reduces cut edges; it is not an unbiased test of spontaneous boundary formation.
- The memory mechanism is a simple exponentially decaying pair-agreement trace. Other memory representations may behave differently.
- The graph-derived partition is an operational Fiedler median split, not a uniquely real boundary.
- The Ω-0 protocol runner does not record every attempted/rejected proposal count despite the protocol's broader logging plan; this is an implementation/reporting limitation.
- The Ω-0 N=128, k=8 cell has only four eligible seeds and should be repeated or redesigned before cell-specific inference.
- The combined full run needs a separately archived runner source and frozen environment metadata before being treated as a fully reproducible confirmatory study.
- Next decisive test: a boundary estimator that is measured but not directly imposed in rewiring, with matched update budgets and a genuinely endogenous graph-formation rule; separately test memory with independent held-out prediction targets.

## 7. Final status

- Ω-0 full design: **400 seeds, 40,000 rows, 0 invalid runs; 304 seeds eligible for primary analysis**.
- Combined model: **100 seeds × 7 arms = 700 runs, 0 invalid runs**.
- Boundary feedback: **supported as a useful control mechanism in these declared models**.
- Incremental aligned-memory benefit over boundary-only: **not demonstrated**.
- Spontaneous boundary emergence / universal Ω-0 principle: **not demonstrated**.
- New primitive, theorem or physical law: **not admitted**.

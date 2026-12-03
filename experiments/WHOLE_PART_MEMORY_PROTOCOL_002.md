# Whole–Part, Endogenous Boundary and Functional Memory — Protocol 002

**Status:** PREREGISTERED BEFORE CONFIRMATORY EXECUTION — amended before any full run  
**Date:** 2026-12-03  
**Amendment:** 002-A — primary endpoint correction, 2026-12-03  
**Evidence class:** Computational toy-model experiment  
**Purpose:** Follow-up to `WHOLE_PART_MEMORY_EXPLORATORY_001.md`. This protocol tests whether graph-derived boundary information and functional relational memory add measurable value beyond current-state and topology-only controls.

## 1. Research question

In a co-evolving relational system, does retaining past pairwise interaction information improve (a) prediction of subsequent relation changes and/or (b) recovery after a controlled perturbation, beyond current node states, current graph structure, and shuffled-history controls?

Does an endogenous graph-derived partition provide a useful macro-level feedback signal without imposing module labels at initialization?

This is a finite toy-model question, not a claim about physical systems, consciousness, or a universal law.

## 2. Hypotheses

- **H1 (functional effect on recovery):** functional pair-history memory changes post-perturbation recovery relative to no-memory and shuffled-memory controls.
- **H2 (endogenous macro feedback):** feedback from a graph-derived partition/order statistic changes system trajectories beyond a local-only baseline.
- **H0:** observed differences are absent, unstable across seeds, or explained by current state/topology alone.

The earlier held-out edge-change prediction endpoint is withdrawn from confirmatory status. The initial runner's Brier calculation compared a score with a synthetic random label generated from that same score; it was not an independent prediction test. No Brier result from that implementation may be interpreted as evidence. A separate held-out prediction protocol would require an outcome stream independent of the prediction score.

## 3. Initial conditions and replication

- Undirected, unweighted simple graph; N=48.
- Initial topology: connected random sparse graph generated from a fixed ring backbone plus independently sampled shortcuts. No planted modules, labels, coordinates, or community assignments.
- Node states: independent ±1 draws.
- 100 seeds, fixed in advance as integers 0–99.
- 300 discrete update steps.
- Perturbation at step 150: reverse the state of 8 nodes selected by a separate deterministic RNG stream.
- Same initial graph, initial states and perturbation-node set per seed across conditions.
- Independent, deterministic random streams per condition; exact seeds and stream derivation fixed in code.
- Graph edge count is conserved by edge replacement. Degree sequence is not claimed to be invariant.

## 4. Endogenous macro/boundary estimator

At each step, estimate a two-way graph partition from the current adjacency matrix using the normalized-Laplacian Fiedler vector and deterministic median split. The partition is recomputed from the current graph; no initial module labels are supplied.

The macro signal is derived from current node states aggregated over the inferred partition (difference between the two partition means). It is not a physical field or an ontologically privileged boundary. Degenerate eigenspaces and isolated vertices are logged as invalid observations; no hand-authored partition is substituted.

## 5. Conditions

- **A — Local/no-memory:** local neighbor state drives node updates; topology adapts using current state agreement only.
- **B — Functional memory:** same as A, but an exponentially decaying pair-history trace of past agreement contributes to edge retention and target selection.
- **C — Shuffled-memory control:** same memory values and decay distribution as B, but pair-history assignments are permuted across node pairs at each measurement block; tests whether the temporal alignment of memory matters.
- **D — Static topology:** same local state update, no rewiring; provides a topology-fixed reference.

The endogenous macro statistic is logged in every condition. A separate predeclared feedback flag toggles whether its signed contribution enters local state updates. The primary comparison for H1/H2 is feedback-on B vs feedback-on A/C; feedback-off replicas are retained as a secondary factorial robustness analysis. This yields eight condition cells (A–D × feedback off/on).

## 6. Update rules

At each step:
1. Compute local neighbor mean for each node.
2. Recompute graph-derived partition and macro partition-contrast statistic.
3. Update node states stochastically from local drive; when feedback is enabled, add a fixed coefficient times the graph-derived macro signal with opposite signs in the two inferred groups.
4. Apply the fixed perturbation at step 150.
5. Update pair-history from the new pairwise agreement using exponential decay `M(t+1)=0.95 M(t)+0.05 A(t)`.
6. In adaptive conditions, sample a fixed number of existing edges. Evaluate retention from current agreement; B uses aligned pair-history, C uses block-shuffled history, A uses current agreement only. Replace rejected edges with non-neighbors sampled by a declared score. D does not rewire.

All parameters are fixed in the runner and written to raw output. Any change requires a new protocol version before confirmatory execution.

## 7. Outcomes

### Primary endpoint — perturbation recovery

For each run, compute the absolute deviation of the post-perturbation global order parameter from its pre-perturbation mean. Primary recovery score is the area under this deviation curve over steps 180–299; lower is better. Also report the time to return within a fixed tolerance of the pre-perturbation band. If it never returns, report right-censored at the run horizon.

### Secondary outcomes

- Relation-change counts by condition (descriptive only; no predictive claim).
- Partition persistence (ARI between consecutive inferred partitions).
- Cut-edge fraction, normalized cut and conductance.
- Number of connected components and largest-component fraction.
- Edge count and degree distribution.
- Global absolute order parameter.
- Pair-history ablation and shuffled-memory contrasts.
- Sensitivity to perturbation size and random seed.

## 8. Statistical plan

- Unit of inference: seed-level paired differences.
- Report mean paired difference, median, standard deviation, bootstrap 95% interval and paired sign-flip permutation p-value.
- Correct the two primary recovery contrasts (B−A and B−C) using Holm correction.
- Report all seed-level results and invalid runs; no silent replacement.
- A result is considered supportive only if the effect direction is consistent with the hypothesis, the adjusted interval excludes zero, and it is not accompanied by unacceptable fragmentation or loss of edge count.
- Null or mixed outcomes remain reportable and do not trigger parameter tuning within this protocol.

## 9. Falsification and interpretation

- H1 is not supported if functional memory does not improve recovery relative to both no-memory and shuffled-memory controls.
- If B and C perform similarly, temporal alignment of memory has not been shown to matter.
- If feedback-on and feedback-off trajectories do not differ robustly, H3 is not supported.
- A successful result supports only this model class and these operational definitions; it does not establish universal memory, emergent space, or a new physical law.

## 10. Reproducibility and freeze

Before execution, freeze:
- this protocol;
- runner source and SHA;
- Python and NumPy versions;
- all seed and RNG stream rules;
- raw CSV schema;
- analysis script and thresholds.

The first full run is confirmatory only if executed from the frozen source without parameter changes. A development smoke test is explicitly non-confirmatory and must be labeled separately.


## 11. Amendment rationale and audit trail

Amendment 002-A was made before any full confirmatory execution. Code inspection found that the original Brier diagnostic compared the predicted removal probability with a synthetic Bernoulli label sampled from that same probability. This is self-generated calibration, not independent held-out prediction. The Brier endpoint and its inferential claims are therefore withdrawn. The corrected confirmatory endpoint is perturbation recovery only; relation-change counts remain descriptive. A future independent prediction test must preregister a held-out outcome-generation/evaluation design whose labels are not sampled from the predictor being evaluated.


## 11. Pre-execution implementation amendments 002-A and 002-B

**Date:** 2026-12-03. Both amendments were made before any full confirmatory execution.

### 002-A — withdraw circular Brier endpoint

Code inspection found that the earlier Brier calculation compared a rewiring score with a synthetic random label generated from that same score. This is circular and is not an independent prediction test. The relation-change prediction claim and its Brier endpoint are withdrawn from this protocol. No result from that calculation may be interpreted as evidence for H1.

The corrected runner no longer calculates or reports that Brier metric. H1 is limited to functional-memory effects on the preregistered perturbation-recovery outcome; a separate held-out prediction study would require a new protocol.

### 002-B — connectedness guard for the endogenous partition estimator

A local three-seed smoke probe showed that graph fragmentation can make the normalized-Laplacian Fiedler eigenspace degenerate, invalidating the two-way partition estimator in most adaptive runs. The runner now rejects a candidate edge replacement if the resulting graph is disconnected. Such a rejected candidate restores the original edge and does not count as a successful replacement.

This is an explicit constraint on the adaptive update rule, not a post-hoc repair: the graph is never silently reconnected. The constraint preserves edge count and ensures the graph remains in the connected domain required by the primary partition estimator. It changes the model class and must be retained in all conditions using adaptive rewiring.

The smoke probe after this guard covered 3 seeds × 4 memory modes × 2 feedback settings = 24 runs, 300 steps each. All 24 completed without invalid partition results; final edge count remained 120 in every run; recovery metrics were finite. This is development evidence only, not confirmatory evidence. The exact GitHub-stored runner still requires a clean-checkout execution audit before the full 100-seed-per-cell run.

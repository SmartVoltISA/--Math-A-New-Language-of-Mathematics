# Ω-0 Confirmatory Protocol 001 — Endogenous Relational Boundary

**Status:** Executed design; full run documented in `OMEGA_ZERO_WHOLE_PART_FULL_RUN_001.md`; exact stored-runner clean-checkout execution remains unverified  
**Protocol date:** 2026-12-03  
**Evidence class:** Executed computational design with documented source-fidelity limitation  
**Related:** `O_ZERO_BOUNDARY_REFERENCE_PRINCIPLE_v1.2.md`, `O_ZERO_BRIDGE_INVESTIGATION_001.md`, `O_ZERO_ADAPTIVE_BOUNDARY_SIM_001.md`, `BOUNDARY_HYPOTHESIS.md`

## 1. Research question

Does a boundary inferred from the relational structure itself provide predictive or control value for subsequent graph evolution beyond ordinary adaptive rewiring, state homophily, and degree-preserving null models?

The experiment does **not** test whether a hand-imposed partition can be maintained by rewiring edges across it. That outcome is expected by construction. It tests whether a partition inferred from a previous graph snapshot has measurable persistence and predictive value in a later interval, and whether any value exceeds matched controls.

## 2. Hypotheses and rejection conditions

### Primary hypothesis H1

Under matched successful-rewire budgets, a graph-derived partition used for boundary-conditioned updates yields greater next-block partition persistence (ARI) than a size-matched shuffled partition and degree-preserving random rewiring.

### Secondary hypothesis H2

Boundary-informed updates increase the persistence of the inferred partition across successive measurement blocks without merely producing disconnected components or collapsing all external coupling.

### Null hypotheses

- **H0a:** Graph-derived boundary information performs no better than a size-matched shuffled partition.
- **H0b:** Any apparent effect is explained by ordinary degree-preserving rewiring or adaptive state homophily.
- **H0c:** Apparent persistence is a trivial consequence of fragmentation or edge loss.
- **H0d:** The measured boundary has no incremental predictive value once baseline graph statistics are included.

Reject the Ω-0-specific interpretation if the boundary-informed condition does not outperform the relevant controls on the preregistered primary endpoint, or if its apparent advantage disappears after accounting for fragmentation, degree changes, or matched rewiring counts.

## 3. Graph and initial conditions

Use undirected, unweighted simple graphs for the primary experiment.

- Node counts: N ∈ {128, 256}.
- Initial graph densities: expected mean degree approximately 8 and 16, generated as Erdős–Rényi graphs with p = k/(N−1).
- Retain only connected initial graphs; record and report rejected seeds.
- Replications: 100 independent seeds per (N, mean-degree) pair.
- Every condition within a seed uses the same initial graph.
- No binary node-state labels are used to infer the primary boundary.
- No geometric coordinates, spatial embedding, distance, or physical interpretation are introduced.

If a graph is disconnected after an update, do not silently reconnect it. Record component count and component-size distribution.

## 4. Operational boundary estimator

At the start of each measurement block, infer a two-way partition from the current adjacency matrix only.

1. Compute the normalized graph Laplacian.
2. Obtain the eigenvector associated with the second-smallest eigenvalue.
3. Sort nodes by (Fiedler-vector value, node index) and split at the median rank; node index resolves exact ties deterministically. This fixes group sizes to floor(N/2) and ceil(N/2).
4. If the eigenspace is numerically degenerate or the partition is not reproducible under the declared numerical tolerance, mark that run/block as estimator-invalid and report it; do not substitute a hand-selected partition.
5. The candidate boundary is the set of existing edges crossing the inferred partition.

The partition is frozen during the next update block. It is recomputed only at the next block boundary. This prevents using future graph information to define the boundary that is evaluated in the same block.

This is an operational estimator, not a claim that the partition is a unique or ontologically real boundary. Sensitivity to an alternative deterministic partition estimator is a secondary robustness analysis, not a replacement for the primary estimator.

## 5. Conditions

All adaptive conditions B–E receive the same proposal-attempt limit and the same **realized successful-rewire count** within each seed/block comparison. The matched count is the minimum number of valid proposals found among B–E for that seed/block. A zero-matched block is recorded but contributes no information to the primary paired comparison; it is never padded with fake rewires.

### A — Static topology

No edge rewiring. This measures baseline structural drift from the graph update process (if any) and establishes a no-rewire reference.

### B — Degree-preserving random rewiring

Perform valid double-edge swaps that preserve every node degree, reject self-loops and duplicate edges, and do not use the inferred partition.

### C — Boundary-informed rewiring

Use the partition frozen at the beginning of the block. Select a crossing edge and attempt a degree-preserving double-edge swap that reduces the number of edges crossing that frozen partition. Accept only valid swaps that preserve all node degrees and edge count. Stop at the matched successful-swap budget.

### D — Shuffled-boundary control

Use a partition with the same two group sizes as the inferred partition, but randomly permute node membership. Apply the same update procedure and matched successful-swap budget as C.

### E — Boundary-measured, not-used control

Infer and record the boundary exactly as in C, but perform degree-preserving random swaps as in B. This tests whether merely measuring the boundary is sufficient to explain any observed outcome.

### F — State-homophily benchmark (secondary)

Assign balanced binary labels independently of the graph, then use a standard adaptive-voter-style rewiring rule toward same-label non-neighbors. This is an explicit benchmark for the known homophilic adaptive-network mechanism. It is not the primary comparison and is not used to infer the endogenous boundary.

## 6. Update schedule and matching

- One measurement block allows up to 5,000 swap proposals per adaptive condition, subject to a maximum of 10 successful degree-preserving swaps.
- Boundary-informed and shuffled-boundary proposal generators sample from the frozen cut-edge set directly; random controls sample from the full edge set. All candidate swaps are validated against the current graph before acceptance.
- A seed is primary-analysis eligible only if at least 10 of its 20 blocks have a positive matched successful-swap count in all B–E conditions. Otherwise retain and report the seed as low-information; do not replace it silently.
- Run 20 blocks per seed, unless a preregistered validity condition terminates the run.
- For primary paired comparisons, compare conditions at the same successful-swap count and same block index.
- Record attempted, accepted, rejected and successful updates separately.
- All edge swaps preserve edge count; B–E additionally preserve the complete degree sequence by construction.
- No condition may receive additional successful swaps to compensate for another condition's failed attempts.
- Random-number streams are separated by seed and condition; all seeds and stream derivation rules must be fixed before execution.

## 7. Outcomes

### Primary endpoint

Partition persistence across one subsequent block, measured by adjusted Rand index (ARI) between the partition frozen at the start of the block and the partition independently re-estimated from the graph at the end of that block. Compare C against D and E using paired seed-level differences at matched successful-swap counts.

This endpoint measures the control value of acting on a graph-derived boundary relative to acting on a size-matched shuffled partition or measuring the boundary without using it. It does **not** establish spontaneous boundary emergence: the update rule is explicitly boundary-conditioned. The inference is limited to whether the graph-derived partition is a more useful control variable than the declared null alternatives.

### Secondary endpoints

- Cut-edge fraction relative to total edges.
- Normalized cut and conductance of the frozen partition.
- Partition persistence between consecutive blocks, measured by adjusted Rand index after matching group labels.
- Connected-component count and largest-component fraction.
- Degree-sequence preservation checks.
- Edge-count preservation checks.
- Cycle rank `m − n + c`, where m is edge count, n node count and c component count.
- Internal-edge retention and cross-partition edge turnover.
- Sensitivity of the measured outcomes to a small random edge perturbation.
- For condition F only: label disagreement, consensus and component/state alignment.

Modularity may be reported descriptively but cannot be the sole evidence for a boundary effect.

## 8. Statistical plan

- Unit of replication: independent initial graph seed.
- For each seed, average block-level ARI over informative blocks (positive matched swap count) separately by condition; the seed is the unit of replication.
- Primary analysis: paired per-seed difference between C and D, and between C and E, using only seeds meeting the preregistered informative-block threshold. Report low-information seeds separately.
- Report effect sizes, 95% confidence intervals and the full seed-level distribution.
- Use a paired permutation test for the primary contrasts; report the exact procedure and p-value.
- Correct secondary endpoint tests for multiple comparisons using Holm's method.
- Report all invalid, incomplete and terminated runs with reasons.
- No optional stopping based on interim significance.
- No seed exclusions except the preregistered initial-connectivity or estimator-validity rules.

## 9. Falsification and interpretation gates

The primary boundary claim is **not supported** if any of the following holds:

1. C does not outperform D on the primary endpoint.
2. C does not outperform E, indicating no incremental value from using the measured boundary.
3. The effect is explained by a difference in successful-swap count or degree sequence.
4. Apparent boundary persistence occurs only in runs that fragment into disconnected components.
5. The result is unstable across the two graph sizes or both initial-density settings.
6. The effect is not reproducible from the archived seeds and implementation.

Even a positive result would support only a bounded computational claim: this particular graph-derived partition/update procedure has incremental predictive or control value in this model class. It would not establish a new mathematical law, a universal principle, physical boundary, or novel mechanism without further comparison to established community-detection and adaptive-network methods.

## 10. Implementation and verification gates

Before the confirmatory run:

1. Implement the graph generator, partition estimator, update conditions and metrics.
2. Unit-test edge-count and degree-sequence invariants.
3. Unit-test that the partition used in a block is computed only from the preceding snapshot.
4. Unit-test the matched-budget scheduler.
5. Run a small non-confirmatory smoke test, clearly separated from the confirmatory data.
6. Freeze code version, environment, seeds and this protocol.
7. Only then execute the 100-seed-per-cell confirmatory run.
8. Archive raw seed-level data, aggregate tables, code revision and execution log.
9. Read back and independently verify the report and README index.

No confirmatory result may be claimed until these gates are completed.

## 11. Decision

**Current decision:** protocol defined; experiment not yet executed.

The exploratory adaptive-voter simulation remains a baseline only. It cannot be retrospectively relabeled as confirmatory evidence.

**Implementation clarification:** the boundary-reducing double-edge-swap search has a finite feasible move set and may exhaust it before the nominal cap. Therefore the realized matched budget is data-dependent and must be logged. The informative-block threshold above prevents a run with mostly zero-intervention blocks from being treated as a valid primary comparison.

The initial implementation covers conditions A–E. Condition F is deferred until its exact update semantics and matched-budget rule are specified in a separate secondary protocol; it is not silently represented as executed.

The next action is implementation and validation of this protocol, followed by a separate confirmatory execution record.

## 10. Execution record and source-fidelity boundary

The declared A–E design was executed across four graph settings, 100 seeds per setting, 20 blocks and five conditions (40,000 condition-block rows; 0 invalid runs). The complete results and seed eligibility are recorded in `OMEGA_ZERO_WHOLE_PART_FULL_RUN_001.md`.

The full run used a faithful local reimplementation of the fetched runner logic with two documented performance changes: a symmetric partial eigensolver for the required low Laplacian eigenpairs, and caching of the candidate edge pool while the graph remained unchanged. This is not a claim that the exact GitHub-stored runner was executed as a clean-checkout command. Its self-test was reported as passing, but exact clean-checkout execution remains a separate reproducibility gate.

The result supports only the bounded control value of an explicitly graph-derived partition under the boundary-directed update rule in three adequately informative graph settings. It does not demonstrate spontaneous boundary emergence, a universal Ω-0 law, or a new primitive. The N=128, k=8 cell had only four eligible seeds and is not inferentially adequate.

**Execution status:** COMPUTATIONAL DESIGN RUN COMPLETED; SOURCE-FIDELITY GATE OPEN.

# Ω-0 Confirmatory Protocol 001 — Endogenous Relational Boundary

**Status:** PREREGISTERED PROTOCOL — execution not yet started  
**Protocol date:** 2026-12-03  
**Evidence class:** Planned computational experiment  
**Related:** `O_ZERO_BOUNDARY_REFERENCE_PRINCIPLE_v1.2.md`, `O_ZERO_BRIDGE_INVESTIGATION_001.md`, `O_ZERO_ADAPTIVE_BOUNDARY_SIM_001.md`, `BOUNDARY_HYPOTHESIS.md`

## 1. Research question

Does a boundary inferred from the relational structure itself provide predictive or control value for subsequent graph evolution beyond ordinary adaptive rewiring, state homophily, and degree-preserving null models?

The experiment does **not** test whether a hand-imposed partition can be maintained by rewiring edges across it. That outcome is expected by construction. It tests whether a partition inferred from a previous graph snapshot has measurable persistence and predictive value in a later interval, and whether any value exceeds matched controls.

## 2. Hypotheses and rejection conditions

### Primary hypothesis H1

A graph-derived partition measured at the start of an update block predicts the location of subsequent structural change better than a shuffled partition and a degree-preserving random control, under matched successful-rewire budgets.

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
3. Split nodes by the sign of that vector around its median; resolve exact ties by ascending node index.
4. If the eigenspace is numerically degenerate or the partition is not reproducible under the declared numerical tolerance, mark that run/block as estimator-invalid and report it; do not substitute a hand-selected partition.
5. The candidate boundary is the set of existing edges crossing the inferred partition.

The partition is frozen during the next update block. It is recomputed only at the next block boundary. This prevents using future graph information to define the boundary that is evaluated in the same block.

This is an operational estimator, not a claim that the partition is a unique or ontologically real boundary. Sensitivity to an alternative deterministic partition estimator is a secondary robustness analysis, not a replacement for the primary estimator.

## 5. Conditions

All conditions receive the same number of update attempts and the same **realized successful-rewire count** within each seed/block comparison. If a condition cannot complete the matched count, the block is marked incomplete and analyzed separately; it is not padded with fake rewires.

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

- One measurement block consists of 500 valid edge-update attempts, subject to a maximum of 100 successful swaps.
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
- Primary analysis: paired per-seed difference between C and D, and between C and E, at matched successful-swap counts.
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

The next action is implementation and validation of this protocol, followed by a separate confirmatory execution record.

# Ω-0 Adaptive Boundary Simulation 001 — Exploratory Adaptive-Voter Probe

**Status:** Executed exploratory simulation; not preregistered  
**Date:** 2026-12-03  
**Related:** O_ZERO_BRIDGE_INVESTIGATION_001.md, O_ZERO_BOUNDARY_REFERENCE_PRINCIPLE_v1.2.md, BOUNDARY_HYPOTHESIS.md  
**Evidence class:** Simulation / exploratory / finite stochastic runs  
**Admission:** No new primitive, theorem, physical law or novelty claim.

## 1. Purpose

Test a minimal co-evolving state/graph model in which the current state partition defines a relational cut and cut-crossing edges can be rewired. Compare it with:
1. a fixed-graph voter process;
2. a random-target rewiring control that receives the same cut-edge opportunities and the same maximum rewiring budget.

This is an exploratory probe. Parameters were selected for a first practical run, not preregistered before execution. A confirmatory experiment must be preregistered separately.

## 2. Model

- Nodes: N=100.
- Initial graph: Erdős–Rényi G(N,p), p=0.08; disconnected components are joined by one bridge edge between successive components.
- Initial node states: exactly 50 nodes in state 0 and 50 in state 1, shuffled.
- Interactions: 6,000 uniformly sampled edge-update attempts per run.
- Maximum rewiring budget: 750 successful rewires per run.
- Replications: 50 seeds, 2000–2049.
- All three modes use the same seed-indexed initial graph and initial state construction.

At each update, select one existing edge (u,v) uniformly.

If endpoint states differ, the edge is a cut edge for the current state partition.

### Mode A — fixed graph

No rewiring. Select one endpoint uniformly and let it copy the other endpoint's state (voter update).

### Mode B — boundary-conditioned rewiring

If a discordant edge is selected and the rewiring budget remains:
1. select one endpoint x uniformly;
2. remove edge (x,y);
3. connect x to a uniformly selected non-neighbor with the same current state as x;
4. if no such target exists, restore the original edge and perform a voter update.

This removes a selected cross-state edge while preserving the detached endpoint's state.

### Mode C — random-target control

Use the same discordant-edge trigger, endpoint selection, update count and maximum rewiring budget. But reconnect x to a uniformly selected non-neighbor without conditioning the target on state.

Thus the two rewiring modes differ in target selection, not in whether a cut edge triggers the opportunity.

If an edge is concordant, or the rewiring budget has been exhausted, perform a voter update.

## 3. Metrics

At the end of each run, measure:
- successful rewiring count;
- fraction of remaining discordant edges;
- number of connected components;
- size of the largest connected component;
- whether global opinion consensus was reached.

The graph edge count is conserved by each successful rewiring. The degree sequence is not conserved.

## 4. Results

50 runs per mode; values below are means unless stated otherwise.

| Metric | Fixed graph | Random target | Boundary-conditioned |
|---|---:|---:|---:|
| Successful rewires | 0.00 | 415.64 | 197.86 |
| Rewire-count SD | 0.00 | 34.26 | 13.01 |
| Final discordant-edge fraction | 0.159 | 0.001 | 0.000 |
| Final connected components | 1.00 | 1.84 | 2.02 |
| Largest component size | 100.00 | 59.98 | 50.00 |
| Global consensus rate | 0.40 | 0.00 | 0.00 |

Additional observed ranges:
- Boundary-conditioned rewires: 168–?; minimum observed 168. (The upper range is not used in the conclusion.)
- Random-target rewires: minimum observed 309.
- Boundary-conditioned final discordant-edge fraction: zero in all 50 runs.
- Random-target final discordant-edge fraction: maximum 0.003 in the observed runs.
- Fixed-graph consensus: 20 of 50 runs.

The boundary-conditioned mode removed the observed cut edges with fewer successful rewires than the random-target control. It ended with approximately two disconnected state-homogeneous components, while the fixed-graph voter process retained one connected component and reached consensus in 40% of runs.

The random-target control also nearly eliminated discordant edges, but required more successful rewires on average and produced a variable number of connected components.

## 5. Interpretation

### Supported within this toy model

1. Rewiring selected cut edges toward same-state targets rapidly eliminates cross-state edges.
2. This can produce fragmentation into state-homogeneous components without global consensus.
3. Random reconnection under the same cut-edge trigger can also reduce disagreement, but was less efficient by successful-rewire count in this parameter setting.
4. A state-dependent graph update changes the subsequent interaction topology. The topology is no longer fixed while states evolve.

### Not supported

1. This does not show that a boundary is a new fundamental mechanism.
2. It does not show emergence of a boundary from an initially unpartitioned system: the state partition is already defined by the binary node states.
3. It does not distinguish Ω-0 from the established adaptive-voter / homophilic-rewiring model family.
4. It does not establish robustness across graph sizes, densities, update rules or parameters.
5. It does not establish physical relevance.

The boundary-conditioned rule is a direct form of state-homophilic adaptive rewiring. Its qualitative outcome is expected within established adaptive-network modeling. The present result is a working implementation and a local comparison, not a novelty claim.

## 6. Important control limitations

- Actual successful rewiring counts are not equal between modes. Both modes had the same maximum budget and trigger opportunity, but boundary-conditioned rewiring exhausts the discordant edge set more quickly. Therefore the comparison is an efficiency comparison under a common trigger and cap, not a strict equal-rewire-count comparison.
- The degree sequence is not preserved.
- The binary partition is endogenous to the current states but is not independently inferred as a persistent boundary.
- The experiment uses one graph size, one density, one update horizon and one rewiring cap.
- Results are stochastic and summarized over 50 seeds; no inferential statistical test was preregistered.

## 7. Next confirmatory experiment

Before running, preregister:
1. multiple N and graph densities;
2. matched successful-rewire budgets or a time-to-cut-elimination endpoint;
3. degree-preserving and edge-count-preserving null controls;
4. a boundary measured independently of the state label used for rewiring;
5. random-label and shuffled-boundary controls;
6. fixed-graph, ordinary adaptive-voter and boundary-conditioned variants;
7. metrics for cut persistence, internal retention, component structure, cycle rank, state stability and sensitivity to perturbation;
8. seeds, repetitions, stopping rules and rejection criteria.

The key question is not whether homophilic rewiring fragments a graph; this model already demonstrates that. The key question is whether an independently defined, persistent boundary variable predicts or controls subsequent interaction changes beyond ordinary adaptive rewiring.

## 8. Conclusion

**Exploratory outcome:** boundary-conditioned rewiring eliminated discordant edges and fragmented the graph into state-homogeneous components in all 50 runs. The random-target control nearly eliminated discordance but required more successful rewires on average. The fixed graph retained connectivity and reached global consensus in 20/50 runs.

**Research decision:** retain this as a baseline implementation. Do not promote it as a new Ω-0 mechanism. The next test must use independent boundary measurement and stronger matched controls.

**Reproducibility note:** The simulation was executed in the analysis environment using Python and NetworkX. This record documents the model and observed aggregates; it is not a claim that a repository runtime or Ω-Math conformance test was executed.

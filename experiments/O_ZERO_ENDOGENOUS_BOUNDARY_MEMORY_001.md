# Ω-0 — Endogenous Boundary from Interaction History, Experiment 001

**Date:** 2026-12-03  
**Status:** Completed exploratory computational experiment; NOT confirmatory evidence  
**Runs:** 100 seeds × 3 arms = 300 arm-runs  
**Model:** N=40, 300 update steps, 100 initial undirected connected graphs  
**Raw data:** `omega_endogenous_boundary_001_raw.csv`  
**Summary:** `omega_endogenous_boundary_001_summary.csv`

## 1. Research question

Can a useful and persistent relational boundary emerge from the history of pairwise interactions without supplying node groups, labels, coordinates, or a boundary-directed update rule?

The experiment deliberately does not compute a partition during the rewiring rule. A partition is inferred only for measurement from the current graph using the normalized-Laplacian Fiedler vector and a deterministic median split.

## 2. Conditions

Each seed starts from the same graph and node-state vector across arms:
- 40 nodes;
- ring backbone with two-neighbor connections in both directions plus 20 random shortcuts;
- 100 initial seeds (0–99);
- 300 discrete updates;
- every update samples a pair uniformly from all nodes, not from a predefined group;
- one endpoint copies the other endpoint's binary state with probability 0.35;
- pair-history decays by factor 0.997 per step and is updated for the encountered pair with 0.90 old + 0.10 observed agreement;
- every five steps, attempt one degree-preserving double-edge swap, rejecting swaps that disconnect the graph.

Three arms:
1. **no_memory:** topology changes by random valid degree-preserving swaps;
2. **aligned_memory:** proposed new pairs are accepted only when their stored pair-history score exceeds the score of removed pairs;
3. **shuffled_memory:** same score-based rule, but pair-history values are randomly permuted before each rewiring decision.

No partition, community label, or boundary estimate is supplied to any update rule. The boundary is measured after the fact only.

## 3. Completion and invariants

- Arm-runs completed: 300/300.
- Invalid partition runs: 0.
- Final graph connected: 300/300.
- Edge count: 100 in all runs.
- Mean accepted swaps: 60.00 (no-memory), 59.28 (aligned-memory), 59.62 (shuffled-memory).

## 4. Main descriptive results

| Metric | No memory | Aligned memory | Shuffled memory |
|---|---:|---:|---:|
| Initial modularity | 0.33010 | 0.33010 | 0.33010 |
| Final modularity | 0.24643 | 0.25209 | 0.25219 |
| Late mean modularity | 0.24987 | 0.25280 | 0.24992 |
| Change in modularity | -0.08367 | -0.07802 | -0.07792 |
| Initial-to-final partition ARI | 0.02161 | 0.01145 | 0.01997 |
| Late partition persistence | 0.31073 | 0.34402 | 0.34542 |
| Final cut fraction | 0.25310 | 0.24740 | 0.24720 |
| Final global state agreement | 0.56429 | 0.56516 | 0.58666 |

Initial modularity was already substantial because the starting topology contains a ring backbone and random shortcuts. It declined in all three arms. The final partition had very low ARI with the initial partition in all arms, so the original partition was not retained.

## 5. Paired seed-level contrasts

Difference is first arm minus second arm. Intervals are paired bootstrap 95% intervals; p-values are Monte Carlo paired sign-flip tests (20,000 draws). These are exploratory comparisons across six descriptive metrics; no confirmatory multiplicity claim is made.

| Contrast | Metric | Mean difference | 95% interval | p |
|---|---|---:|---:|---:|
| aligned − no-memory | late modularity | +0.00292 | [-0.00075, +0.00660] | 0.126 |
| aligned − shuffled | late modularity | +0.00288 | [-0.00080, +0.00659] | 0.132 |
| aligned − no-memory | modularity change | +0.00565 | [-0.00092, +0.01217] | 0.099 |
| aligned − shuffled | modularity change | -0.00010 | [-0.00673, +0.00654] | 0.976 |
| aligned − no-memory | initial/final partition ARI | -0.01016 | [-0.02484, +0.00493] | 0.188 |
| aligned − shuffled | initial/final partition ARI | -0.00852 | [-0.02525, +0.00770] | 0.314 |
| aligned − no-memory | late partition persistence | +0.03329 | [-0.00014, +0.06655] | 0.050 |
| aligned − shuffled | late partition persistence | -0.00140 | [-0.03149, +0.02933] | 0.930 |
| aligned − no-memory | final cut fraction | -0.00570 | [-0.01220, +0.00090] | 0.094 |
| aligned − shuffled | final cut fraction | +0.00020 | [-0.00630, +0.00670] | 0.935 |

The aligned-memory arm is not distinguishable from shuffled memory on these measures. Its modest difference from no-memory is uncertain; the persistence contrast is borderline and its interval includes zero.

## 6. Interpretation

**The central hypothesis is not supported in this model and parameterization.**

The experiment did not show that aligned interaction history produces a reliably stronger, more persistent, or more distinct endogenous boundary than shuffled history or random rewiring.

Specific observations:
1. The initial graph's modularity decreased in all arms.
2. The final inferred partition was not the initial partition (very low initial-to-final ARI).
3. Aligned and shuffled memory produced almost identical modularity, cut fraction, and persistence.
4. Memory-based rewiring did not demonstrate an advantage over shuffled memory.
5. All arms remained connected and preserved edge count; these invariants did not explain a between-arm advantage.

This is a useful negative result. It rejects the simple claim that this pair-history rule, by itself, reliably creates stable communities in this model.

## 7. Limitations

- This is one model class and one parameterization, not a universal test of endogenous boundaries.
- Random pair encounters plus imitation create state correlations; the model does not isolate every possible mechanism of relation formation.
- The memory score is an exponentially decayed agreement trace; other operational definitions of memory may behave differently.
- The rewiring rule compares new-pair history with removed-pair history; alternative constrained rewiring rules may yield different outcomes.
- Modularity is measured using a spectral two-way partition; it is not a unique or definitive boundary detector.
- The initial graph is not a neutral empty graph; its ring backbone creates nontrivial starting structure.
- No physical, biological, cognitive, or AGI claim follows from this simulation.

## 8. Decision and next experiment

**Decision:** do not promote the current memory-only mechanism into SPACE as a proven self-organization mechanism.

The next experiment should test a different, explicitly preregistered causal chain:
- relations form and change from interactions;
- a boundary is inferred from graph structure but is not used to force its own persistence;
- the inferred boundary can influence subsequent local behavior only in the active-feedback arm;
- matched controls include measured-but-inactive, shuffled-boundary, and state-only feedback;
- memory is independently ablated and shuffled;
- outcomes include recovery, partition stability, graph fragmentation, and held-out prediction from history.

The key comparison is not merely whether a partition appears, but whether an inferred boundary improves future system behavior relative to matched controls without being mechanically reinforced by the update rule.

**Evidence class:** completed exploratory simulation with negative/inconclusive result.  
**No new primitive, theorem, universal principle, or physical law is admitted.**

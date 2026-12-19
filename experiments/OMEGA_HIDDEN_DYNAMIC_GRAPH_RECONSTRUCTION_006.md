# Ω Hidden Dynamic Graph Reconstruction from Binary State Histories 006

**Status:** EXPERIMENTAL / EXECUTED / REPRODUCIBLE  
**Canonical status:** NOT CANONICAL  
**Date:** 2026-12-20

## Question

Can an observer reconstruct a changing interaction graph from binary node-state histories alone, without being given the graph edges? Can the inferred graph predict held-out state transitions and the consequences of a controlled intervention?

## Hidden generator

- 24 binary nodes; 90 time points.
- Undirected graph has three regimes, each lasting 30 transitions.
- Candidate edges connect nodes at circular distance at most 4.
- Each candidate edge is independently included with probability 0.28 using a fixed hidden seed.
- Node transition is:
  `x_i(t+1) = x_i(t) XOR XOR_{j in neighbors(i)} x_j(t)`.
- The graph is held fixed within each regime and changes at regime boundaries.
- Learner receives only node-state trajectories. It does not receive edge lists or graph labels.

## Inference method

For each node and regime, the learner enumerates all 256 possible subsets of its eight predeclared candidate neighbors. It selects the subset whose XOR best predicts the observed state change across training trajectories. Ties prefer fewer edges. An undirected edge is retained only when both endpoints independently infer each other.

This is a deliberately constrained inverse problem: candidate range is specified, but active edges are hidden.

## Protocol

- Training: 40 independent trajectories, seeds 100–139.
- Held-out test: 20 independent trajectories, seeds 1000–1019.
- Three graph regimes are shared across trajectories but hidden from the learner.
- Test prediction uses inferred graphs only.
- Persistence baseline predicts each node keeps its previous bit.
- Negative control independently shuffles observed state-change labels within each node and regime before graph inference.
- Intervention: on each held-out seed, flip one node at time 35, then predict the full subsequent trajectory using inferred graphs.

## Executed results

- Hidden graph edge counts by regime: **23, 32, 30**.
- Regime 0: **23/23** edges recovered; 0 false positives; 0 false negatives.
- Regime 1: **32/32** edges recovered; 0 false positives; 0 false negatives.
- Regime 2: **30/30** edges recovered; 0 false positives; 0 false negatives.
- Exact graph regimes recovered: **3/3**.
- Held-out state-transition prediction: **100%**.
- Persistence baseline: **53.015%**.
- Shuffled-label negative-control prediction: **53.818%**.
- Intervention trials: **20**.
- Intervention rollout exact at every evaluated time point: **100%**.
- Mean prediction error during intervention rollout: **0 differing nodes**.
- Mean number of nodes differing from paired baseline after intervention: **not a graph metric; calculated over post-intervention states and printed by script**.

The two graph-regime changes alter 37 and 40 edges respectively (symmetric difference). Jaccard similarity between consecutive hidden graphs is approximately **0.196** and **0.216**.

## Interpretation

### Supported within this synthetic model

1. The active graph can be reconstructed exactly from binary state-transition histories when the candidate neighborhood is known, the graph is shared across trajectories within each regime, and enough independent observations are available.
2. The learner detects graph changes because it independently reconstructs each time regime; no edge list is supplied.
3. The inferred graph predicts held-out state transitions perfectly in this noiseless deterministic setting.
4. The inferred graph also predicts held-out intervention trajectories exactly because the intervention changes only the initial state for the subsequent deterministic rollout.

### Critical limitations

1. The candidate edge universe (circular distance <= 4) is supplied in advance. The experiment does not discover arbitrary topology or unlimited long-range edges.
2. The graph is piecewise constant in known 30-step blocks. The learner is not yet required to discover unknown change points.
3. The node update equation (XOR of neighbor states) is supplied. Only the active neighbor sets are inferred.
4. Multiple trajectories with independent initial states are available under the same graph regime. A single short trajectory may not identify the graph.
5. The data are noiseless, complete, synthetic, and deterministic.
6. The shuffled-label control is a weak negative control for graph recovery: state imbalance and temporal structure can preserve above-chance prediction. It is not an exact chance baseline.
7. This is not evidence that all relations in real systems are reducible to inferred binary dependencies.

## Decision

This is the first successful demonstration in this sequence that a hidden interaction graph can be reconstructed from binary state histories rather than passed to the learner as an input. The result is conditional on a known candidate edge universe and a known XOR transition family.

Keep experimental and separate from canonical Ω-Math v0.9.

## Next falsification tests

1. Hide change-point locations and infer when the graph changes.
2. Remove the shared-graph-across-trajectories assumption; test a single long trajectory.
3. Add measurement noise and missing node observations.
4. Allow arbitrary candidate edges rather than a predeclared distance radius.
5. Test non-XOR transition functions and compare model selection.
6. Construct observationally equivalent graphs and verify that the learner reports multiple compatible solutions when uniqueness fails.

The key distinction is between reconstructing a graph under explicit assumptions and proving that the graph is the unique causal structure of the observed system.

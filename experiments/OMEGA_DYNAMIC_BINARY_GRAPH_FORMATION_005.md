# Ω Dynamic Binary Graph Formation, Reorganization & Prediction 005

**Status:** EXPERIMENTAL / EXECUTED / REPRODUCIBLE  
**Canonical status:** NOT CANONICAL  
**Date:** 2026-12-20

## Question

Can a common binary state field support a changing interaction graph, learn its local edge-update rule, predict node and edge changes, and show how an intervention propagates through both state and structure?

## Model

- 40 binary nodes, 120 time steps.
- Initial candidate interaction graph contains a ring.
- Candidate edges are all undirected pairs at circular distance 1–4.
- Node update: each node XORs its current state with the parity of active states among its current neighbors.
- Edge adaptation: for each candidate pair, retain a four-step history of whether endpoint states agree. An edge appears when at least 3 of the last 4 observations agree; an existing edge is retained at exactly 2 of 4; otherwise it is absent.
- No separate entity-state alphabet or signed relation values are used. Node states are bits; graph edges are derived structural records in the simulation.
- This is an explicitly designed synthetic mechanism, not a naturally discovered law.

## Protocol

- Training: 20 trajectories, seeds 100–119.
- Held-out test: 30 trajectories, seeds 1000–1029.
- Edge learner receives only (previous edge existence, recent agreement count) and predicts next edge existence.
- Node learner receives (node bit, parity of current neighbor bits) and predicts next node bit.
- Compare edge learner against persistence (predict edge status unchanged).
- Intervention: in 20 paired trials (seeds 2000–2019), flip one node at step 40 and compare against the same seed without intervention.

## Executed results

### Prediction

- Training trajectories: **20**; held-out trajectories: **30**.
- Edge training examples: **371,200**; held-out edge examples: **556,800**.
- Observed edge-rule feature states: **8**.
- Edge learned accuracy: **91.105%**.
- Edge persistence baseline accuracy: **90.676%**.
- Edge learned precision: **91.843%**; recall: **91.774%**; F1: **91.808%**.
- Edge persistence F1: **91.379%**.
- Node transition rule learned from observations: **100%** held-out accuracy.

### Structural dynamics

- Mean number of connected components: **2.676** (range **1–40**).
- Mean number of active edges: **84.34** (range **0–142**).
- Mean edge changes per time step: **14.878**.
- Connected-component count changed across **696** test trajectory steps.

### Intervention

- Paired intervention trials: **20**.
- Mean differing node states per post-intervention time point: **19.042** of 40 (maximum **30**).
- Mean differing edges per post-intervention time point: **75.092** (maximum **104**).
- Fraction of post-intervention time points with at least one state difference: **100%**.
- Fraction with at least one edge difference: **99.375%**.

## Interpretation

### Supported within this model

1. A binary state field can coexist with a changing graph of interactions.
2. Both node-state and edge-state transitions can be learned from observations on training trajectories and tested on held-out trajectories.
3. Connected-component structure changes over time; this model exhibits fragmentation and reconnection at the graph level.
4. A single-node intervention can propagate into broad differences in both node states and graph structure.
5. The same experiment can measure state dynamics and structural dynamics without encoding relations as signed +1/−1 values.

### Important limitations

1. The node and edge update mechanisms were specified by the experimenter. This is not spontaneous discovery of the laws of organization.
2. Edge prediction improves only modestly over persistence: +0.429 percentage points accuracy and +0.429 percentage points F1. It is predictive, but not a strong edge-rule discovery result.
3. The intervention comparison demonstrates sensitivity in this synthetic system, not causal laws in nature.
4. The candidate graph is constrained to circular distance at most 4; arbitrary topology was not searched.
5. Component-count changes are coarse structural indicators. They do not by themselves identify semantic birth, merger, or splitting of persistent identities.
6. The node learner's inputs include the current graph; graph topology is observed in this test, not inferred from hidden measurements.

## Decision

This experiment demonstrates a workable representation of coupled binary-state and dynamic-graph evolution, with held-out node prediction and measurable intervention propagation. It does not yet establish that graph relations can be fully derived from the binary field without an explicit graph state, nor that the update rules are universal.

Keep experimental. Do not modify canonical Ω-Math v0.9.

## Next falsification tests

1. Hide the graph from the learner and require it to infer candidate edges from state histories.
2. Use nonuniform, nonlocal, and changing graph topologies.
3. Test whether a compact mechanism beats persistence by a practically meaningful margin across independent generators.
4. Track persistent component identities to distinguish true mergers/splits from mere component-count changes.
5. Compare direct interaction and latent-mediator models under interventions.
6. Add noise and missing observations to the dynamic graph itself.

The central open question is whether the interaction graph is an independent primitive or a useful, inferable summary of the binary field's temporal dependencies.

# Ω Hidden Dynamic Graph Discovery 007

**Status:** EXPERIMENTAL / EXECUTED / REPRODUCIBLE  
**Canonical status:** NOT CANONICAL  
**Date:** 2026-12-20

## Question

Can a learner infer a changing, nonuniform interaction graph from binary input/output observations without being given spatial range or graph-change timestamps, under noisy and missing measurements?

## Hidden generator

- 10 binary variables.
- 600 transition observations.
- Three hidden graph regimes, each lasting 200 transitions.
- Directed, nonuniform graph; every node chooses one or two incoming sources from all other nodes.
- No spatial layout or distance constraint is used.
- Target update: next bit = current target bit XOR parity of active source bits.
- The learner is not given graph edges, graph identities, or change times.
- Measurement noise: 1% independent bit flips.
- Missing observations: 8% independently for input and output bits.

## Inference protocol

- Candidate sources for each target include every other node.
- Candidate model family is sparse parity/XOR functions with in-degree 0, 1, or 2.
- Inference is performed independently in consecutive 100-observation windows.
- For each target, observed examples are shuffled deterministically and split 70/30 into fitting/validation subsets. The best validation-scoring source set is selected; exact ties prefer fewer sources.
- The first 100 observations of each hidden regime are used for graph inference.
- The following 100 observations are held out for prediction.
- A counterfactual intervention test flips each possible input node in each held-out input vector and checks the predicted next state against the hidden generator.

The input vectors are independently randomized probing states. This provides excitation so the learner can distinguish candidate dependencies; it is not a passive natural trajectory.

## Executed results

### Graph recovery

Six 100-observation windows were inferred:

| Window | True edges | Inferred edges | Precision | Recall | Exact graph |
|---|---:|---:|---:|---:|---|
| 0–99 | 18 | 18 | 100% | 100% | Yes |
| 100–199 | 18 | 18 | 100% | 100% | Yes |
| 200–299 | 19 | 19 | 100% | 100% | Yes |
| 300–399 | 19 | 19 | 100% | 100% | Yes |
| 400–499 | 19 | 19 | 100% | 100% | Yes |
| 500–599 | 19 | 19 | 100% | 100% | Yes |

- Adjacent-window graph symmetric differences: 0, 29, 0, 38, 0.
- Hidden regime changes occur at transitions 200 and 400.
- True graph symmetric-difference sizes at those changes: 29 and 38.
- Both hidden graph changes are localized exactly to the corresponding 100-step window boundary in this controlled protocol.

### Held-out prediction

- Clean next-state prediction on held-out halves: **100%** in all three regimes.
- Mean held-out prediction accuracy: **100%**.
- Counterfactual single-bit intervention prediction: **100%** in all three regimes.
- Mean intervention prediction accuracy: **100%**.

## Interpretation

### Supported within this model

1. A nonuniform directed graph with no spatial-distance restriction can be recovered from binary transition observations.
2. The graph can be re-inferred in later windows after its structure changes.
3. The inferred graph predicts unseen transitions and the modeled effects of single-bit interventions.
4. The inference remains exact under the specified 1% bit-flip noise and 8% missingness.
5. Comparing inferred graphs across windows reveals structural change without supplying the actual change timestamps.

### Critical limitations

1. The learner is told the model family: parity/XOR updates.
2. Sparsity is constrained to at most two incoming dependencies per target.
3. The number of variables is known and fixed at ten.
4. The experiment uses randomized probing inputs, not passive observation of an uncontrolled natural process.
5. The regime length is not supplied to the learner, but the analysis uses fixed 100-observation windows. Change-time localization is therefore limited by the window resolution.
6. The graph is directed and represents predictive dependencies in this generator; it is not automatically proof of causal ontology in a real system.
7. Perfect results here are a property of this finite synthetic setting and do not imply universal graph recovery.

## Decision

This is a successful controlled demonstration of hidden dynamic graph recovery from a shared binary carrier, including held-out prediction and intervention response. It removes spatial range and explicit change timestamps, but retains assumptions about parity dynamics, sparsity, variable count, and probing.

Keep experimental. Do not alter canonical Ω-Math v0.9.

## Next falsification tests

1. Remove the parity/XOR assumption and compare multiple mechanism families.
2. Allow more than two incoming dependencies and unknown variable count.
3. Use passive observations without randomized probing; report non-identifiability where excitation is insufficient.
4. Replace fixed windows with online change-point detection.
5. Introduce hidden variables and compare observationally equivalent causal models.
6. Test whether the same inferred mechanism can describe edge creation, deletion, and higher-order interactions.

The result supports a useful candidate mechanism, not a universal law: binary observations can carry enough information to infer a sparse changing dependency graph when the system is sufficiently excited and the model family is appropriate.

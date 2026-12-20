# Ω-008 — Blind Mechanism-Family and Hidden-Graph Discovery

**Status:** experimental; executed locally with deterministic seeds.  
**Canonical status:** NOT CANONICAL. Ω-Math v0.9 is unchanged.

## Research question

Can a learner infer both (a) which nodes interact and (b) which of several competing binary mechanisms governs each node, using only observed binary input/output transitions?

Unlike Ω-007, the update mechanism is not fixed to XOR. The learner compares four candidate functions:
- XOR3: parity of three inputs;
- AND3: all three inputs are 1;
- OR3: at least one input is 1;
- MAJ3: at least two inputs are 1.

## Protocol

- 10 binary variables; 600 transitions; three hidden regimes of 200 transitions.
- Every target has three incoming sources selected from the other nine nodes. The graph and the per-node mechanism both change between regimes.
- No source identities or mechanism labels are provided to the learner.
- Candidate source sets are all 3-node subsets of the other nine nodes; candidate mechanisms are the four functions listed above.
- Inputs are independently randomized at each transition (active probing).
- Measurements contain 1% independent bit-flip noise and 8% missing values.
- In each 100-observation inference window, candidate selection uses 70% training data; 30% is held out for validation. A separate following 100-observation segment tests prediction.
- Negative control: shuffle target labels relative to input rows before inference, destroying temporal input/output pairing.
- Intervention test: on held-out inputs, flip each of the ten input bits individually and compare the inferred model with the hidden generator.

## Executed results

### Exact recovery per window

| Window | Nodes with exact incoming graph | Nodes with exact mechanism | Nodes with both exact |
|---|---:|---:|---:|
| 0–99 | 10/10 | 10/10 | 10/10 |
| 100–199 | 10/10 | 10/10 | 10/10 |
| 200–299 | 10/10 | 10/10 | 10/10 |
| 300–399 | 10/10 | 10/10 | 10/10 |
| 400–499 | 8/10 | 10/10 | 8/10 |
| 500–599 | 10/10 | 10/10 | 10/10 |

The one imperfect window is important: the mechanism family was identified for all nodes, but two incoming-source sets were not exactly recovered in that window.

### Held-out prediction

- Regime 1: 100.00%
- Regime 2: 100.00%
- Regime 3: 98.00%
- Mean: **99.33%**

### Counterfactual single-bit interventions

- Regime 1: 100.00%
- Regime 2: 100.00%
- Regime 3: 97.78%
- Mean: **99.26%**

### Negative control

With input/output pairing shuffled, held-out prediction fell to:
- Regime 1: 66.50%
- Regime 2: 69.00%
- Regime 3: 72.20%
- Mean: **69.23%**

The negative control is materially worse than the correctly paired model (99.33% mean). It is not at chance because the candidate family and finite data can still exploit incidental correlations.

## Interpretation

This experiment supports a stronger but still bounded claim than Ω-007:

**The learner can select among several competing mechanisms and recover most hidden dependencies from binary observations in this actively probed synthetic setting.**

The update function is no longer supplied as a single known rule. It is selected from a declared candidate family. Prediction and intervention results generalize to held-out inputs, and shuffling the temporal pairing degrades performance substantially.

## Limitations

1. The candidate mechanism family is still supplied in advance: XOR3, AND3, OR3, MAJ3. This is model selection, not unrestricted law discovery.
2. The true graph has exactly three incoming sources per target; candidate search is restricted to triples.
3. The number of nodes is known and fixed at ten.
4. Inputs are independently randomized. Passive observation may not provide enough excitation to distinguish mechanisms.
5. The data are synthetic, noiseless at generation and then corrupted by the stated measurement process.
6. The one imperfect window demonstrates that exact graph recovery is not guaranteed even under the benchmark assumptions.
7. The counterfactual test is evaluated against the known synthetic generator; it is not a real-world causal intervention.

## Decision

**Pass, within the declared candidate family:** the experiment recovers the correct mechanism for all nodes in all windows, recovers exact graph structure for 58 of 60 node-window cases, and achieves 99.33% mean held-out prediction.

**Not proven:** arbitrary mechanism discovery, universal binary ontology, spontaneous emergence of all relations, or causal recovery from passive real-world observations.

Do not modify canonical Ω-Math v0.9.

## Next falsification step

Expand beyond four hand-selected functions. Use a bounded but broader Boolean-function grammar, allow variable input degree and unknown node count, then test on mechanisms excluded from the grammar. A model should be allowed to answer “not identifiable” rather than force a match.

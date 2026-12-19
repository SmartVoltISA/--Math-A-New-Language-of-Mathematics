# Ω Binary Field Rule Discovery & Change Adaptation 002

**Status:** EXPERIMENTAL / REPRODUCIBLE  
**Canonical status:** NOT CANONICAL  
**Date:** 2026-12-20

## Research question

Can a mechanism infer the local transition rule from binary-field observations, predict unseen states, detect a change in the rule, and adapt—without being given the rule identifier?

## Model

- One-dimensional periodic binary field, 128 cells.
- Each cell updates from its own bit and its two nearest neighbors.
- There are exactly 8 possible local three-bit contexts.
- The learner receives observed context → next-bit examples, not the rule number.
- The learner estimates each context's output by majority vote.
- The local interface remains derivable from the field as XOR of adjacent bits; no separate relation objects are authored.

## Protocol

### Rule discovery and held-out prediction

- Training: 8 independent trajectories, seeds 100–107, 120 states each.
- Test: 20 independent trajectories, seeds 1000–1019.
- Training and test use the same hidden generating rule, but the learner is not told its identity.
- Compare with persistence (predict center bit unchanged).
- Negative control independently shuffles target labels, breaking the context → next-state correspondence.

### Rule-change adaptation

- 20 independent trajectories, seeds 5000–5019.
- Generating rule changes from Rule 110 to Rule 30 at transition index 60.
- Learner uses a rolling window of 20 observed transitions.
- At forecast step t, only observations strictly earlier than t are used.
- Compare frozen Rule 110 prediction with adaptive rolling-window inference.

## Results

- Training transitions: **121,856**.
- Held-out transitions: **304,640**.
- Inferred rule: **110**, recovered exactly without receiving its identifier.
- All **8/8** local contexts observed during training.
- Held-out prediction accuracy: **100%**.
- Persistence baseline: **58.79%**.
- Negative-control inferred rule: **255**.
- Negative-control held-out accuracy: **56.21%**.
- Rule-change trials: **20/20**.
- Frozen model accuracy before change: **100%**.
- Frozen model accuracy after change: **62.41%**.
- Adaptive model accuracy before change: **100%**.
- Adaptive model accuracy after change: **93.58%**.
- Change detected in **20/20** trials.
- Mean detection delay: **11.1 transitions** after the actual change.

## Interpretation

### Supported within this model

1. The local transition table can be reconstructed from observed binary transitions; its identifier need not be supplied.
2. The reconstructed rule generalizes to independent initial states when the same rule governs the system.
3. Breaking the correspondence between neighborhood and next-state labels destroys exact recovery and reduces held-out accuracy to the majority-class region.
4. A rolling observation window detects a change between two local rules and adapts its predictions.
5. A common binary carrier is sufficient for both state representation and derivation of local interfaces in this model.

### Not established

1. The experiment does not discover the transition rule from no assumptions: the model class (elementary radius-1 cellular automata) is specified in advance.
2. It does not show that natural systems use Rule 110, Rule 30, or cellular automata.
3. It does not prove that all entities and relations can be eliminated ontologically; it shows that explicit relation objects are unnecessary for this representation and task.
4. It does not yet discover new state variables, hidden causes, or long-range interactions.
5. It does not establish universal forecasting or self-organization.

## Decision

This is stronger evidence than Probe 001: the rule is inferred from observations, tested out of sample, and re-inferred after a regime change. Keep it experimental and separate from canonical Ω-Math v0.9.

## Next falsification steps

1. Vary the model class: test whether the learner detects when radius-1 assumptions fail.
2. Introduce noise and missing observations; measure robustness and uncertainty.
3. Test competing hidden mechanisms that produce similar short histories.
4. Compare compact-rule inference with lookup-table fitting using held-out prediction and complexity penalties.
5. Test creation, merging, splitting, and disappearance of stable patterns under the same inferred dynamics.

The decisive next milestone is not higher accuracy on a known rule. It is identifying the limits of inference: when multiple mechanisms fit the same history, the system must report ambiguity rather than invent certainty.

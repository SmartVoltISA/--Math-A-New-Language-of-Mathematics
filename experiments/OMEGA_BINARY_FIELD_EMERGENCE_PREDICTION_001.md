# Ω Binary Field Emergence & Prediction Probe 001

**Status:** EXPERIMENTAL / REPRODUCIBLE PROBE  
**Canonical status:** NOT CANONICAL  
**Date:** 2026-12-20

## Question

Can a single binary field generate a derived notion of relation/interface and support prediction of future states, without declaring separate entity and relation objects?

## Model

- A one-dimensional ring of 256 binary cells.
- Initial states are seeded random binary configurations.
- Every cell updates from its three-cell neighborhood using Wolfram Rule 110.
- No separate relation objects are stored.
- The interface field is derived after each state:
  `d_i(t) = x_i(t) XOR x_(i+1)(t)`.
- Interface count is the number of adjacent pairs with different states.

The transition rule is:
`x_i(t+1) = Rule110(x_(i-1)(t), x_i(t), x_(i+1)(t))`.

This is a deliberately small computational model, not a claim about physical reality.

## Protocol

1. Train a lookup table for the 8 possible three-bit neighborhoods on 8 independent initial seeds (1000–1007).
2. Freeze the learned table.
3. Evaluate on 100 unseen initial seeds (2000–2099), 200 states per trajectory.
4. Compare against two baselines:
   - persistence: predict the cell does not change;
   - seeded random binary prediction.
5. Derive interface statistics from XOR; do not feed interfaces back as separately authored relation objects.

The script uses only Python's standard library and fixed seeds.

## Observed results

- Training trajectories: 8.
- Test trajectories: 100.
- Evaluated cell transitions: 5,094,400.
- All 8 possible local neighborhoods were observed.
- Learned transition table: `[0, 1, 1, 1, 0, 1, 1, 0]`.
- Learned-rule accuracy: **1.0000 (100%)**.
- Persistence accuracy: **0.58459 (58.46%)**.
- Random baseline accuracy: **0.49972 (49.97%)**.
- Mean derived interfaces, first 20 steps: **102.667**.
- Mean derived interfaces, last 20 steps: **107.828**.
- Mean binary density, first 20 steps: **0.54484**.
- Mean binary density, last 20 steps: **0.56976**.

## Interpretation

### Supported

1. A binary field plus a local transition rule is sufficient to generate a deterministic sequence of future binary states.
2. A relation-like boundary/interface can be derived from the same carrier using XOR; it need not be stored as an independently authored object in this model.
3. A transition table learned on separate trajectories generalized perfectly to unseen initial conditions because the model uses a fixed local rule and all eight neighborhoods were represented in training.
4. The local rule forecast outperformed persistence and random baselines on the held-out trajectories.

### Not supported

1. This does not prove that entities and relations in nature reduce to bits.
2. This does not establish that Rule 110 is a natural or universal law.
3. This does not demonstrate spontaneous emergence of the update rule: Rule 110 was selected by the experimenter.
4. It does not yet demonstrate adaptive prediction when the transition law changes.
5. Interface count alone is not evidence of meaningful organization, intelligence, or self-organization.

## Main limitation

The experiment demonstrates **derivation of interfaces from a common binary carrier**, but not derivation of the transition mechanism itself. The rule is still an externally supplied operator.

## Next falsification tests

1. **Rule discovery test:** remove the supplied Rule 110 table and test whether a mechanism can infer a compact transition rule from observations without being told the answer.
2. **Rule-change test:** change the transition rule mid-run and measure how quickly prediction error detects the change and recovers.
3. **Negative control:** shuffle temporal order or destroy neighborhood correspondence; predictive accuracy should collapse.
4. **Creation/destruction test:** compare rules that increase, decrease, or preserve interface density and measure whether the same formalism captures both aggregation and fragmentation.
5. **Generalization test:** vary ring size and initial-state distributions.

## Decision

Keep this as a separate experimental result. Do not modify canonical Ω-Math v0.9 or promote the shared binary carrier candidate on this evidence alone.

The next decisive question is whether a transition mechanism can be inferred from the binary field itself, rather than inserted by the researcher.

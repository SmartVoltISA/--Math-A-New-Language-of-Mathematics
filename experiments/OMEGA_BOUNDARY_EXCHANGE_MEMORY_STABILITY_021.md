# Ω-021 — Boundary Exchange, Memory and Structural Stability

**Status:** executed synthetic computational experiment; exploratory, not a physical validation.

## Question

Can a minimal open-system model distinguish outward, inward and bidirectional boundary exchange, and how do internal relations and memory feedback affect linear stability and recovery after a perturbation?

## Model

Eight continuous state variables form the internal system. A symmetric signed relation matrix is generated per trial and scaled to spectral radius in [0.05, 0.45]. Internal decay is 0.45. The external signal is fixed at 0.45.

Three boundary regimes:
- outward: internal source 0.45, k_in=0, k_out=0.30;
- inward: no internal source, k_in=0.30, k_out=0.02;
- bidirectional: no internal source, k_in=k_out=0.22.

Memory is an exponential trace: m[t+1]=0.92*m[t]+0.08*x[t]. Memory gain is 0.18. Two signs were compared:
- restorative memory: x' = A x + g(m-x) + c;
- positive reinforcement: x' = A x + g m + c.

A no-memory condition sets g=0. A no-relations control sets the relation matrix to zero.

## Preregistered-style protocol

For each of 3 boundary regimes × 2 memory states × 2 relation states × 2 memory signs, run 500 deterministic seeded trials: 12,000 total. Stability is determined analytically from the spectral radius of the augmented state-transition matrix (<1). For stable systems, perturb one state component by 0.8 and measure the first time after which RMS deviation remains below 5% of its first post-perturbation value, within 250 steps.

## Results

- Restorative memory: 6,000/6,000 configurations were linearly stable.
- Positive-reinforcement memory: 5,842/6,000 were stable (97.37%).
- The instability occurred in the inward regime with memory and internal relations both enabled: 342/500 stable (68.4%); 158/500 unstable (31.6%).
- In that same inward condition, median recovery time among stable trials was 33.5 steps; 90th percentile 91 steps.
- With restorative memory and relations enabled, all regimes were stable. Median recovery: outward 17 steps, inward 20, bidirectional 17.
- With no memory and no relations, median recovery was 4 steps outward, 6 inward, 4 bidirectional.

## Interpretation

1. In this model, boundary regime alone does not determine stability. The interaction between boundary leakage, internal coupling and the sign of memory feedback matters.
2. Memory is not automatically stabilizing. A restorative memory term preserved stability in all tested configurations but often slowed recovery. Positive reinforcement destabilized a substantial subset of inward-flow configurations when internal relations were active.
3. Internal relations changed recovery times and could interact with memory to create instability. This supports studying the relation structure, not merely counting components.
4. The model does **not** establish that Earth, the Sun and black holes share one physical law. It does not model gravity, radiation transport, quantum fields, thermodynamics, climate or relativistic horizons.
5. The current relation matrix is fixed, not adaptive. “Will” is therefore not yet implemented as an independently evolving relation mechanism. The model's memory is a simple exponential trace, not a full theory of memory or information.

## Limitations

The coefficients and three boundary regimes are chosen by the experimenter. The forcing is constant; there is no stochastic environment, nonlinear phase transition, matter transport, entropy accounting, or data assimilation. The result validates only the mathematical behavior of this specified toy model.

## Decision

**Partial support for a narrower claim:** boundary exchange, internal relations and memory feedback can jointly determine stability and recovery in an open-system model. The stronger Ω hypothesis — a common organizing principle across physical scales — remains untested.

## Next test

Add an adaptive boundary and adaptive relation matrix, preregister a parameter sweep, and compare predictions against independent empirical datasets. Include conservation/energy-balance constraints and explicit information-theoretic measures before making claims about physical systems.

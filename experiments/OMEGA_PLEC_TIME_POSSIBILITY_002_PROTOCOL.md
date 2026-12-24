# Ω–PLEC TIME / POSSIBILITY 002 — Protocol

## Question

Does a finite-rate internal state make future response depend on both prior path and elapsed dwell time, even when the observed macrostate is held approximately equal?

## Hypotheses

- H1a: Distinct internal mode/relaxation configurations within the same coarse macro-observation bin respond differently to at least one common future field probe.
- H1b: In a finite-rate model, identical field paths with different dwell durations produce different final states.
- H0a: Same-bin internal configurations have identical responses over the probe grid.
- H0b: Dwell duration does not affect final state for a fixed field path.

## Model

Twelve hysterons per ensemble. Each has discrete mode \(q_i\), up threshold \(\alpha_i\), down threshold \(\beta_i\), continuous response \(x_i\), and relaxation time \(\tau_i\).

Mode update:
- \(q_i'=+1\) if \(H\geq\alpha_i\);
- \(q_i'=-1\) if \(H\leq\beta_i\);
- otherwise retain \(q_i\).

Exact relaxation update:

\[
x_i'=q_i'+(x_i-q_i')e^{-\Delta t/\tau_i}.
\]

Macro-observable: \(M=\sum_i x_i\).

## Fixed design

- 40 independent threshold ensembles; seeds 91000–91039.
- 1,000 histories per ensemble (40,000 total).
- \(\alpha_i\sim U(0.15,1.0)\).
- \(\beta_i\sim U(-1.0,-0.15)\).
- \(\tau_i\) log-uniform on [0.02,0.25] seconds.
- Each history: 3–12 random field values from a 41-point grid on [-1,1].
- Dwell choices: 0.02, 0.05, 0.1, 0.2 seconds.
- Common final field \(H=0\) held for 0.05 seconds.
- Coarse macro bin width: 0.1.
- Up to 20 randomly sampled pairs per macro bin (all pairs when fewer than 20).
- Each pair receives the same 41-point future field probe over [-1,1], dwell 0.05 seconds.
- Rate test: same initial all-negative state and same 21-point monotone field path from -1 to +1, with dwell 0.01 vs 0.2 seconds.
- Control: ideal rate-independent relay on the same field path.

## Primary endpoints

1. Fraction of same-bin pairs with at least one differing future response.
2. Mean fraction of probe fields with different next macrostate.
3. Difference in final macrostate between fast and slow dwell paths.

## Interpretation boundary

A positive result supports hidden-state insufficiency of the coarse macro-observable and duration dependence in this declared kinetic model. It does not demonstrate a PLEC-specific mechanism or a new physical law.

## Falsification

H1a is not supported if same-bin pairs produce identical responses over the complete probe grid. H1b is not supported if the kinetic model's final state is invariant to dwell duration. The ideal relay control should remain duration-independent for the same monotone field sequence.

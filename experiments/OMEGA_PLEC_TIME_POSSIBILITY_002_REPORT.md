# Ω–PLEC TIME / POSSIBILITY 002 — Report

**Status:** Executed computational experiment; two independent runs byte-identical  
**Date:** 2026-12-24  
**Model:** Finite-rate Preisach-like hysterons with exponential relaxation

## Executive result

40 independent ensembles, 12 hysterons per ensemble, 1,000 random histories per ensemble (40,000 histories total).

Among states sharing the same coarse macro-observation bin (width 0.1), 64,504 pairs were tested under identical future field probes:

- 61,537 pairs (95.36%) had at least one differing future response.
- Mean fraction of 41 probe fields producing a different next macrostate: 95.23%, ensemble-level 95% t interval [94.83%, 95.62%].
- Mean absolute macro-response gap over probes: 0.509, 95% interval [0.479, 0.539].

For the same initial internal state and the same monotone field path, changing dwell time from 0.01 s to 0.2 s changed the final summed state by a mean absolute amount of 11.95 across 12 hysterons (95% interval [11.545, 12.356]). The ideal rate-independent relay control had exactly zero duration effect for that path.

## Mathematical model

Each hysteron has a discrete mode \(q_i\in\{-1,+1\}\), thresholds \(\alpha_i\), \(\beta_i\), continuous internal response \(x_i\in[-1,1]\), and relaxation time \(\tau_i\).

Mode update under field \(H\):

\[
q_i'=
\begin{cases}
+1 & H\geq\alpha_i,\\
-1 & H\leq\beta_i,\\
q_i & \beta_i<H<\alpha_i.
\end{cases}
\]

Continuous response relaxes toward the mode:

\[
\frac{dx_i}{dt}=\frac{q_i-x_i}{\tau_i}.
\]

For constant field and dwell duration \(\Delta t\), the exact update is:

\[
x_i(t+\Delta t)=q_i'+(x_i(t)-q_i')e^{-\Delta t/\tau_i}.
\]

The coarse measured macrostate is:

\[
M=\sum_{i=1}^{12}x_i.
\]

Parameters:
- \(\alpha_i\sim U(0.15,1.0)\);
- \(\beta_i\sim U(-1.0,-0.15)\);
- \(\tau_i\) log-uniform on [0.02,0.25] seconds;
- history dwell choices: 0.02, 0.05, 0.1, 0.2 seconds;
- final history field: \(H=0\) for 0.05 seconds;
- macro-observation bins: width 0.1;
- future probe: 41 field values over [-1,1], each held for 0.05 seconds.

For the rate test, the same 21-point monotone field path from -1 to +1 was applied from the same all-negative initial state using dwell 0.01 s or 0.2 s at every point. An ideal rate-independent relay was the control.

## Interpretation

Two effects are separated:

1. **Path-dependent internal configuration:** states in the same coarse macro-observation bin often respond differently to the same future probe. The coarse observable \(M\) is not a sufficient predictive state.
2. **Duration-dependent kinetics:** in the finite-rate model, identical field paths can produce different final states when dwell times differ. The ideal relay control is duration-independent.

The full internal state \((q_1,\ldots,q_N,x_1,\ldots,x_N)\), together with the applied field and dwell time, is sufficient for deterministic prediction in this model. The raw history need not be stored separately if that full state is available.

This is a useful physical-model distinction for Ω/PLEC research, but it is **not yet a PLEC-specific result**. It uses a conventional hidden-state kinetic hysteron construction and does not establish a new physical law.

## Limitations

- Synthetic model; thresholds and relaxation times are not fitted to a real material.
- Same macrostate means the same 0.1-wide measurement bin, not exact equality of continuous \(M\).
- Finite 41-point history/probe grids.
- No adaptive threshold drift, evolving couplings, or learned relational state.
- No laboratory measurements.

## Next experiment: TIME / POSSIBILITY 003

Compare under equal information and compute budgets: macrostate-only predictor, full internal-state predictor, compact relational-state predictor, and adaptive transition-rule predictor with controlled threshold/coupling drift.

Primary metrics: held-out next-state error, transition-set reconstruction error, drift detection delay, recovery after returning to a prior regime, and memory/compute cost. The relational-state representation and update rule must be fixed before test outcomes are inspected.

## Reproducibility

Run the committed Python runner. It uses NumPy, pandas and SciPy; seeds are 91000–91039. Two independent subprocess runs returned code 0 and produced byte-identical CSV and JSON outputs.

- CSV SHA-256: \`f2b816383b28f4faa92a2d80e4d3d178f7cb57e6805f6751e397f08f73a8c2e3\`
- JSON SHA-256: \`23f9c5653b2c3c3449f21ab279d162ae009c8dd9a3909be33a32e7f23578c2db\`

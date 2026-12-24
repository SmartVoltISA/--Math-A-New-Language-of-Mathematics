# Ω–PLEC TIME / POSSIBILITY 002 — Report

**Status:** Executed computational experiment; two independent runs byte-identical  
**Date:** 2026-12-24  
**Model:** Finite-rate Preisach-like hysterons with exponential relaxation  
**Purpose:** Separate path-dependent internal state from duration-dependent transition kinetics.

## Executive result

The experiment used 40 independently generated ensembles, each with 12 hysterons and 1,000 random histories (40,000 histories total).

For states sharing the same coarse macro-observation bin (bin width 0.1), 64,504 pairs were tested under identical future field probes:

- 61,537 pairs (95.36%) had at least one differing future response.
- Mean fraction of 41 probe fields producing a different next macrostate: 95.23%, ensemble-level 95% t interval [94.83%, 95.62%].
- Mean absolute macro-response gap over probes: 0.509, 95% interval [0.479, 0.539].

For the same initial internal state and same monotone field path, changing dwell time from 0.01 s to 0.2 s changed the final summed state by a mean absolute amount of 11.95 across 12 hysterons (95% interval [11.545, 12.356]). The ideal rate-independent relay control had exactly zero duration effect for that same path.

## Mathematical model

Each hysteron has a discrete mode (q_iin{-1,+1}), thresholds (alpha_i) and (eta_i), and continuous internal response (x_iin[-1,1]).

The mode changes under applied field (H):

[
q_i' =
egin{cases}
+1 & Hgeq alpha_i,\
-1 & Hleq eta_i,\
q_i & eta_i < H < alpha_i.
end{cases}
]

The continuous response relaxes toward its mode:

[
rac{dx_i}{dt}=rac{q_i-x_i}{	au_i}.
]

For a constant field and dwell duration (Delta t), the exact update is:

[
x_i(t+Delta t)=q_i'+(x_i(t)-q_i')e^{-Delta t/	au_i}.
]

The coarse measured macrostate is:

[
M=sum_{i=1}^{12}x_i.
]

Parameters:
- (alpha_isim U(0.15,1.0));
- (eta_isim U(-1.0,-0.15));
- (	au_i) log-uniform on [0.02,0.25] seconds;
- history dwell choices: 0.02, 0.05, 0.1, 0.2 seconds;
- final history field: H=0 for 0.05 seconds;
- coarse macro-observation bins: width 0.1;
- future probe: 41 field values over [-1,1], each held for 0.05 seconds.

For the rate test, the same 21-point monotone field path from -1 to +1 was applied from the same all-negative initial state using dwell 0.01 s or 0.2 s at every point. An ideal rate-independent relay was run as a control.

## Interpretation

Two distinct effects are separated:

1. **Path-dependent internal configuration:** states in the same coarse macro-observation bin often respond differently to the same future probe. The coarse observable (M) is not a sufficient predictive state.
2. **Duration-dependent kinetics:** in the finite-rate model, identical field paths can produce different final states when dwell times differ. The ideal relay control is duration-independent.

The full internal state ((q_1,ldots,q_N,x_1,ldots,x_N)), together with the applied field and dwell time, is sufficient for deterministic prediction in this model. The raw history need not be stored separately if that full state is available.

This is a useful physical-model distinction for the Ω/PLEC investigation, but it is **not yet a PLEC-specific result**. The experiment uses a conventional hidden-state kinetic hysteron construction. It does not test an independently formalized PLEC operator or demonstrate a new physical law.

## Limitations

- Synthetic model; thresholds and relaxation times are not fitted to a real material.
- Same macrostate means same 0.1-wide measurement bin, not exact equality of continuous (M).
- Finite 41-point history/probe grids.
- No adaptive threshold drift, evolving couplings, or learned relational state.
- No laboratory measurements.

## Next experiment: TIME / POSSIBILITY 003

The next discriminating test should compare, under equal information and compute budgets:

1. macrostate-only predictor;
2. full internal-state predictor;
3. compact relational-state predictor;
4. adaptive transition-rule predictor with controlled threshold or coupling drift.

Primary metrics should be held-out next-state error, transition-set reconstruction error, drift-detection delay, recovery after returning to a prior regime, and memory/compute cost. The relational-state predictor must be specified before seeing test outcomes.

## Reproducibility

Run:

```bash
python omega_plec_time_possibility_002.py
```

The script uses NumPy, pandas and SciPy. Seeds are 91000–91039.

Two independent subprocess runs returned code 0 and produced byte-identical CSV and JSON outputs.

- CSV SHA-256: `f2b816383b28f4faa92a2d80e4d3d178f7cb57e6805f6751e397f08f73a8c2e3`
- JSON SHA-256: `23f9c5653b2c3c3449f21ab279d162ae009c8dd9a3909be33a32e7f23578c2db`

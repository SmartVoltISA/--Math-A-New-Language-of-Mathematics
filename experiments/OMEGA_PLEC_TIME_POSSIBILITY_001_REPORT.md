# Ω–PLEC TIME / POSSIBILITY 001 — Report

**Status:** Executed computational experiment  
**Date:** 2026-12-24  
**Model:** Discrete rate-independent hysteron ensemble (Preisach-like)  
**Purpose:** Test whether physical history changes future responses when the measured macrostate is held equal.

## Executive result

Across 100 independently generated ensembles of 12 hysterons, 500,000 random input histories were sampled. For each ensemble, the exact reachable-state closure was computed under a 41-point field grid. Pairs of reachable internal configurations with the same scalar macrostate were compared under identical future field probes.

- Same-macrostate pairs tested: **12,033**
- Pairs with at least one differing future response: **12,033 (100%)**
- Mean fraction of the 41 probe fields producing different next macrostates, averaged over pairs: **35.74%**
- Mean number of reachable internal configurations per ensemble: **71.29**
- Range: **26–182**
- Mean number of distinct macrostate values: **12.98**

This supports a precise, limited statement: **the scalar macro-observable is not a sufficient state variable for predicting future response in this hysteretic model.** Internal configuration, shaped by history, matters.

It does **not** establish PLEC as a new physical law or demonstrate that storing the complete history is necessary.

## Model

Each ensemble contains (N=12) binary hysterons:

[
s_i in {-1,+1}.
]

Each hysteron has an up-switch threshold (alpha_i) and down-switch threshold (eta_i), with (eta_i < alpha_i). For an applied field (H):

[
s_i' =
egin{cases}
+1 & H geq alpha_i,\
-1 & H leq eta_i,\
s_i & eta_i < H < alpha_i.
end{cases}
]

The measured scalar macrostate is:

[
M = sum_{i=1}^{N} s_i.
]

Thresholds were independently sampled as (alpha_i sim U(0.1,1.0)) and (eta_i sim U(-1.0,-0.1)). Each history starts from all-negative state, receives 2–15 random field values on a 41-point grid over [-1,1], and ends at common field (H=0).

For each ensemble, the reachable internal-state closure was enumerated from the all-negative state under a 41-point future probe grid. For every macrostate class, up to 20 state pairs were sampled (all pairs if fewer than 20). Both states in each pair received the same probe field. A pair was classified as future-divergent if at least one probe yielded different next macrostates.

## Results

The 100-ensemble results are stored row-by-row in `omega_plec_time_possibility_001_ensemble_results.csv`; aggregate values are in `omega_plec_time_possibility_001_summary.json`.

The strongest result is not that the full set of physically reachable states differs between histories. It is that **multiple internal configurations can collapse to the same measured (M), while their response functions differ**.

The internal state vector (s=(s_1,ldots,s_N)), together with the current field, is sufficient to determine the next state in this deterministic model. Therefore, if that complete state is known, the raw path history contains no additional predictive information. The history matters because it changes the hidden internal configuration; the configuration is a sufficient summary of that history for this model.

## Interpretation for the Ω / PLEC research program

A useful distinction emerges:

1. **Observable state:** the coarse measurement (M).
2. **Internal state:** the configuration vector (s).
3. **History:** the sequence of prior fields that produced (s).
4. **Transition response:** the mapping from current internal state and future input to next state.

The tested model supports:

[
M_t \not\Rightarrow M_{t+1}
]

when the only known input is the same future field and the internal configuration is hidden.

A more complete deterministic description is:

[
s_{t+1}=F(s_t,H_t),
qquad M_t=G(s_t).
]

The candidate PLEC question should therefore not be “does adding an archive of history improve prediction?” in a model where the full state is already known. A sharper question is:

**Can a compact, evolving relational state represent the transition-relevant information that is hidden by coarse observables, and can that representation remain predictive when the system's own transition rules change?**

That question is not answered by this experiment.

## What this experiment does not test

- It does not test duration-dependent or rate-dependent dynamics. The relay model is rate-independent.
- It does not test real magnetic measurements.
- It does not establish that possibility is an independent physical substance or field.
- It does not compare a fully specified Ω implementation against a fully specified PLEC implementation. Those mathematical implementations still need preregistration.
- It does not prove universal self-organization or a new fundamental law.

## Next experiment: TIME / POSSIBILITY 002

Recommended next steps:

1. Add explicit finite switching kinetics with hysteron-specific relaxation times (	au_i).
2. Keep the same initial internal configuration and field path, but vary dwell time and ramp rate.
3. Compare a rate-independent relay model, a kinetic model with fixed (	au_i), and an adaptive model that estimates changing (	au_i).
4. Introduce controlled drift in thresholds or couplings to test whether transition rules themselves evolve.
5. Compare three information levels under identical compute budgets: macrostate only, full internal state, and a compact learned relational state.
6. Preregister primary metrics: next-state prediction error, transition-set reconstruction error, detection delay after parameter drift, and memory/compute cost.

## Reproducibility

Run:

```bash
python omega_plec_time_possibility_001.py
```

The script writes the ensemble CSV and aggregate JSON to its own directory. Random seeds are fixed at 8000–8099. The script uses NumPy and pandas.

## Independent rerun validation

The optimized runner was executed twice in separate subprocesses. Both executions returned code 0 and produced byte-identical CSV and JSON outputs.

- CSV SHA-256: `de3d34241e888d8bb55afbc91e5cbea326918c8d5b0f5ba1c7c494ec646df66f`
- JSON SHA-256: `d56566f0e8c1afe5f9c1635d66d474112000a9dd7e0a5fb86be8755906528f87`

A non-fatal spreadsheet-runtime warmup warning appeared on stderr during Python startup; it did not affect execution or output determinism.

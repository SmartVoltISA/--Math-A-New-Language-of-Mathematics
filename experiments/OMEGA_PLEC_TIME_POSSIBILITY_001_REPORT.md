# Ω–PLEC TIME / POSSIBILITY 001 — Report

**Status:** Executed computational experiment  
**Date:** 2026-12-24  
**Model:** Discrete rate-independent hysteron ensemble (Preisach-like)

## Result

Across 100 independent ensembles of 12 hysterons, 500,000 random histories were sampled. For each ensemble, the exact reachable-state closure was computed on a 41-point field grid.

- Same-macrostate pairs tested: **12,033**
- Pairs with at least one differing future response: **12,033 (100%)**
- Mean fraction of probe fields producing different next macrostates: **35.74%**
- Mean reachable internal states per ensemble: **71.29** (range 26–182)
- Mean distinct macrostate values: **12.98**

The scalar macro-observable is not a sufficient predictive state variable in this model. Different internal configurations shaped by different histories can have the same measured macrostate and different future responses.

This does not establish PLEC as a new physical law or show that the complete history must be stored.

## Model

Each ensemble contains \(N=12\) binary hysterons:

\[
s_i\in\{-1,+1\}.
\]

Each hysteron has an up-switch threshold \(\alpha_i\) and down-switch threshold \(\beta_i\), with \(\beta_i<\alpha_i\). For applied field \(H\):

\[
s_i'=
\begin{cases}
+1 & H\geq\alpha_i,\\
-1 & H\leq\beta_i,\\
s_i & \beta_i<H<\alpha_i.
\end{cases}
\]

The measured scalar macrostate is:

\[
M=\sum_{i=1}^{N}s_i.
\]

Thresholds were sampled independently: \(\alpha_i\sim U(0.1,1.0)\), \(\beta_i\sim U(-1.0,-0.1)\). Each history starts all-negative, receives 2–15 random field values on a 41-point grid over [-1,1], and ends at common field \(H=0\).

For each ensemble, the reachable internal-state closure was enumerated from the all-negative state under a 41-point future probe grid. Within each macrostate class, up to 20 state pairs were tested (all pairs when fewer than 20). Both states received identical future probes.

## Mathematical interpretation

Let \(s_t\) be the complete internal hysteron state and \(M_t=G(s_t)\) the measured macrostate. The experiment exhibits cases where:

\[
G(s_t)=G(\tilde{s}_t)
\]

but for at least one common future field \(H\):

\[
G(F(s_t,H))\neq G(F(\tilde{s}_t,H)).
\]

Thus the macro-observation \(M_t\) is insufficient to determine the future response. However, the complete state vector \(s_t\) and the future input determine the next state in this deterministic model. The raw path history adds no further predictive information once the complete internal state is known.

## What is and is not supported

Supported within this synthetic model:
- coarse observation can hide transition-relevant internal configuration;
- history can shape the internal configuration;
- different internal configurations with the same macro-observable can have different future response functions.

Not established:
- PLEC-specific advantage;
- possibility as an independent physical entity;
- a new physical law;
- rate-dependent time effects;
- real-material behavior.

## Next test

Add finite switching kinetics and vary dwell time while holding the field path fixed. Then compare macrostate-only, complete-state and compact relational-state predictors under equal information and compute budgets.

## Reproducibility

Run the committed Python runner with NumPy and pandas. Seeds are fixed at 8000–8099. Two independent subprocess runs returned code 0 and produced byte-identical CSV and JSON outputs.

- CSV SHA-256: \`de3d34241e888d8bb55afbc91e5cbea326918c8d5b0f5ba1c7c494ec646df66f\`
- JSON SHA-256: \`d56566f0e8c1afe5f9c1635d66d474112000a9dd9a3909be33a32e7f23578c2db\`

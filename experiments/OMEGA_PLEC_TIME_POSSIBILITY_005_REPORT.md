# Ω–PLEC TIME / POSSIBILITY 005 — Report

**Status:** Executed computational simulation; 120 independent seeds, 43,200 transitions.  
**Date:** 2026-12-24  
**System:** Synthetic stochastic network with changing directed relations.

## Executive result

A dual-timescale selector improves on the single-timescale adaptive model in all four phases in this simulation. It selects the fast model during changed and novel regimes, and selects the baseline model more often during baseline and return regimes. However, on return it does not fully recover baseline accuracy. This is a useful algorithmic result, not proof of a new physical law or a unique PLEC mechanism.

## Results

Mean node-wise one-step classification error; 95% t intervals across 120 independent seed-level phase means:

| Phase | Fixed W0 | Single adaptive | Fast | Slow | Dual selector |
|---|---:|---:|---:|---:|---:|
| Baseline W0 | 14.226% [14.049, 14.403] | 14.528% [14.347, 14.709] | 14.853% [14.667, 15.039] | 14.253% [14.077, 14.428] | 14.266% [14.091, 14.442] |
| Changed W1 | 26.086% [25.743, 26.430] | 22.613% [22.320, 22.905] | 21.631% [21.360, 21.903] | 24.723% [24.382, 25.063] | **21.626% [21.355, 21.897]** |
| Return W0 | 14.385% [14.174, 14.595] | 16.293% [16.071, 16.516] | 16.654% [16.431, 16.877] | 14.859% [14.663, 15.056] | **14.923% [14.709, 15.137]** |
| Novel W2 | 25.370% [24.988, 25.753] | 22.041% [21.739, 22.342] | 21.292% [21.011, 21.573] | 24.121% [23.774, 24.467] | **21.342% [21.067, 21.616]** |

Paired dual-selector minus single-adaptive differences (percentage points):
- Baseline: −0.261 pp, 95% CI [−0.330, −0.193].
- Changed: −0.987 pp, 95% CI [−1.073, −0.901].
- Return: −1.371 pp, 95% CI [−1.488, −1.253].
- Novel: −0.699 pp, 95% CI [−0.788, −0.611].

Negative values favour the dual selector.

## Selection behaviour

Fraction of steps selecting each candidate:
- Baseline phase: baseline 64.76%, slow 30.66%, fast 4.58%.
- Changed phase: fast 92.18%, baseline 4.43%, slow 3.38%.
- Return phase: baseline 79.18%, slow 13.09%, fast 7.73%.
- Novel phase: fast 89.42%, slow 5.61%, baseline 4.97%.

## Interpretation

1. Fast adaptation tracks changed and novel regimes better than slow adaptation.
2. On return to W0, the selector often retrieves the baseline model, avoiding much of the degradation caused by continued plasticity.
3. The selector is still slightly worse than fixed W0 during the return phase; retrieval is not perfect.
4. This is evidence that separating fast plasticity from slower/stored configurations can be useful in this synthetic system.
5. The result is not PLEC-specific: a conventional model-selection ensemble can produce the same behaviour. Memory/compute budgets were not matched.

## Important limitation

This simulation tests a selector over fixed/fast/slow relation matrices. It does not test a genuinely self-modifying transition law, and it does not establish that time, transition, or possibility are fundamental physical entities.

## Next experiment

TIME / POSSIBILITY 006 should match memory and compute budgets, test gradual drift and multiple returns, include partial observations, and compare against a conventional change-point detector and Bayesian model averaging. A preregistered primary endpoint should be selected before running the next parameter sweep.

## Reproducibility

Runner: `omega_plec_time_possibility_005.py`  
Raw data: `omega_plec_time_possibility_005_raw.csv`  
Summary: `omega_plec_time_possibility_005_summary.json`  
CSV SHA-256: `0457b8b39abb1c46c06ce2302cdf837557b339a40fa3719623487aa6afec4de3`

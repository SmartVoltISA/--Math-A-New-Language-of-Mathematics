# Ω-Memory v2 — relevance, staleness and corruption campaign
**Date:** 2027-01-01  
**Classification:** synthetic controlled benchmark; not physical validation

## Protocol
- A: current episode only.
- B: unfiltered historical raw observations from same visible task/regime.
- C: similarity-weighted historical models; similarity estimated from current calibration fit.
- D: structured memory with age and calibration-residual gate; reuse only if a recent stored model improves current calibration error by at least 3%.
- Test targets are never used for predictions or memory updates.
- Seeds: 20270111, 20270112, 20270113, 20270114, 20270115; episodes per seed: 180; total per variant: 900.
- Calibration/test points: 12/32; noise sigma: 0.035.
- Memory corruption: periodically perturb stored model coefficients and raw observations.

## Results
| Variant | Mean RMSE | Median RMSE | P90 RMSE | Change vs A |
|---|---:|---:|---:|---:|
| A_current_only | 0.05389 | 0.04097 | 0.09069 | +0.00% |
| B_unfiltered_raw | 0.16907 | 0.14065 | 0.30809 | +213.74% |
| C_similarity_raw | 0.08525 | 0.06401 | 0.15679 | +58.19% |
| D_gated_structured | 0.05389 | 0.04097 | 0.09069 | +0.00% |

## Per-seed mean RMSE
### Seed 20270111
- A_current_only: 0.05323
- B_unfiltered_raw: 0.16851
- C_similarity_raw: 0.08356
- D_gated_structured: 0.05323
### Seed 20270112
- A_current_only: 0.05519
- B_unfiltered_raw: 0.17165
- C_similarity_raw: 0.08505
- D_gated_structured: 0.05519
### Seed 20270113
- A_current_only: 0.05264
- B_unfiltered_raw: 0.16706
- C_similarity_raw: 0.08330
- D_gated_structured: 0.05264
### Seed 20270114
- A_current_only: 0.05281
- B_unfiltered_raw: 0.16345
- C_similarity_raw: 0.08337
- D_gated_structured: 0.05281
### Seed 20270115
- A_current_only: 0.05558
- B_unfiltered_raw: 0.17470
- C_similarity_raw: 0.09096
- D_gated_structured: 0.05558

## Interpretation
Lower RMSE is better. The comparison tests whether relevance and freshness gates reduce the harm caused by indiscriminate reuse. A result is not considered a success merely because a memory method beats unfiltered memory; it must be compared with A, the no-memory baseline.

## Limitations
- Synthetic known function families only.
- Task family and regime labels are visible to retrieval.
- Parameter drift and abrupt shifts are synthetic, not measured physical processes.
- Calibration residual gating is not a guarantee against overfitting.
- The test does not establish general intelligence or physical-law discovery.

## Next decision rule
Promote a memory design only if it beats A on aggregate and remains stable across seeds, including after shifts and corruption. Otherwise retain memory as an auditable archive, not an authority that automatically changes predictions.

# Ω-WAVE v1.0 — blind spectral/phase stress test
Date: 2026-12-29

## Preregistered questions
H1: frequency-agnostic phase/spectral relations detect shared memberships without supplied frequency bands or group count.
H0: blind phase score does not outperform blind coherence or Pearson correlation.
H2: relation estimates retain clustering quality under continuous frequency drift.

## Design
- 48 nodes, 360 samples, 30 independent repetitions.
- The generator randomly selects 3–5 groups and frequencies in [0.025, 0.19] cycles/sample.
- Each node has one primary group and a second group with probability 0.28.
- Group amplitudes vary; additive noise SD=0.65.
- Methods receive no true frequencies, group count, or membership labels.
- Blind-coherence: maximum smoothed spectral coherence over all non-zero frequency bins.
- Blind-PLV: phase consistency over a small neighbourhood around the automatically selected joint spectral peak for each pair. This is a data-driven spectral phase descriptor, not conventional time-domain PLV.
- Pearson: absolute correlation.
- Negative control: independently permute each node's time series.
- Pair AUC target: whether each pair shares at least one true group.
- Unknown-k estimate: largest eigengap in the candidate range 2–6. ARI compares clustering with primary membership.
- Drift: continuous linear frequency modulation; drift ARI uses true k to isolate relation quality (therefore it is not a blind-k drift test).

## Results

### Pairwise shared-membership AUC (mean ± SD, n=30)
| Method | Mean | SD |
|---|---:|---:|
| Blind-PLV | 0.8413 | 0.0724 |
| Blind-coherence | 0.9796 | 0.0297 |
| Pearson | 0.9902 | 0.0124 |
| Scrambled-PLV | 0.4986 | 0.0159 |

### Exact group-count recovery
| Method | Exact k fraction |
|---|---:|
| Blind-PLV | 0.1667 |
| Blind-coherence | 0.8333 |

### ARI against primary memberships
| Method | Mean | SD |
|---|---:|---:|
| Blind-PLV | 0.4045 | 0.1884 |
| Blind-coherence | 0.5993 | 0.1877 |

### Continuous drift: ARI with true k
| Regime | Blind-PLV | Blind-coherence |
|---|---:|---:|
| Early | 0.1479 | 0.1530 |
| Middle | 0.4036 | 0.6002 |
| Late | 0.1173 | 0.1232 |

## Interpretation
1. The blind phase descriptor did not beat either baseline on pairwise membership recovery.
2. Pearson was highest on pair AUC; blind coherence had the strongest exact-k recovery and higher mean clustering ARI than blind phase.
3. Temporal scrambling drove phase AUC to chance, indicating that the descriptor depends on temporal/spectral structure, but this does not establish a unique Ω mechanism.
4. Performance under continuous drift was weak and unstable, especially in early and late windows.
5. The maximum-over-frequency coherence statistic may be optimistic due to searching across bins; a multiple-comparison correction and independent validation are required.

## Decision
**H1 is not supported in this configuration. H0 is not rejected.** This is a negative result for the claim that the current blind phase descriptor outperforms standard baselines. It does not invalidate all Ω-WAVE approaches; it narrows the claim. The next iteration should test robust cross-spectral estimation, null-calibrated peak selection, multiple-comparison correction, bootstrap confidence intervals, and real or independently generated signals.

## Limits
Synthetic data only. Pair AUC is not full multilabel recovery. The eigengap test uses a small candidate range. Drift evaluation supplies true k. No inference about physical mechanisms, consciousness, or AGI follows.

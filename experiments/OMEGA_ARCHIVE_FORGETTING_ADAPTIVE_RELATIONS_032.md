# Ω-032 — Archive, Forgetting, and Adaptive Relational Memory

**Status:** EXECUTED; 60 paired seeds  
**Design:** three sequential regimes: baseline mapping → temporary changed mapping → return to baseline. All three systems receive the exact same source/target event stream and predict before updating. 8 nodes, 1,800 events per regime, 8% random observation noise.

## Compared mechanisms

1. **Archive:** cumulative source-target counts; no forgetting.
2. **Forgetting:** exponentially decayed counts (decay 0.985).
3. **Adaptive relational memory:** the same decayed evidence plus a separate plastic relation matrix (learning rate 0.18, row-wise decay factor 0.25, prune threshold 0.015).

The adaptive mechanism is deliberately tested against a strong forgetting-only control, not merely against a frozen archive.

## Results (60 paired runs)

| Metric | Archive | Forgetting | Adaptive relational |
|---|---:|---:|---:|
| Steady accuracy, regime 1 | 93.18% | 93.18% | 93.18% |
| Steady accuracy, changed regime | 10.55% | 92.83% | 92.83% |
| Steady accuracy, return regime | 92.86% | 92.86% | 92.86% |
| Overall accuracy | 62.17% | 91.24% | 91.29% |
| Stale-edge mass (mean) | 51.45% | 4.13% | 4.04% |

Recovery to at least 90% accuracy, measured in a rolling 100-event window and searched in 20-event increments:
- At first transition: archive 0/60; forgetting 60/60, mean 67.7 events; adaptive 60/60, mean 67.0 events.
- At return transition: archive 60/60, mean 233.7 events; forgetting 60/60, mean 69.3 events; adaptive 60/60, mean 68.3 events.

## Interpretation

**Strong result:** forgetting alone accounts for almost all of the improvement over the archive baseline. It prevents obsolete evidence from dominating after the environment changes and allows rapid recovery when the old regime returns.

**Incremental result:** the separate adaptive relation matrix improves overall accuracy only from 91.24% to 91.29%, and recovery latency by less than one event on average in this parameterization. This is a negligible effect here; there is no evidence in this experiment that the extra relational plasticity adds a meaningful benefit beyond decay-based forgetting.

The temporary regime shift is recoverable by the forgetting mechanisms; the archive cannot adapt to the new mapping during that regime. When the old mapping returns, the archive recovers because its accumulated historical counts again favor the original mapping. This is hysteresis, not flexible adaptation.

## Conclusion

The experiment supports a narrower and more useful claim:

- memory with forgetting can adapt its effective representation to changing conditions;
- a static archive preserves history but can become dominated by obsolete relations;
- additional explicit relation plasticity did not materially improve performance under this design.

It does **not** establish that memory creates physical time or that adaptive relations are universally beneficial.

## Reproduction

```bash
python experiments/omega_archive_forgetting_adaptive_relations_032.py
```

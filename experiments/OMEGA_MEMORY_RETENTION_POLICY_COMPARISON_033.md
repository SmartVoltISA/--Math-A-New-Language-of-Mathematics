# Ω-033 — Memory retention policies and recovery

**Status:** executed synthetic experiment; 60 seeds; 4,800 events per seed.

## Question

Can a system selectively retain frequently used relations or structurally important relations better than uniform forgetting, especially when an environment alternates between two previously encountered configurations?

## Design

- Eight source nodes and eight target nodes.
- Two deterministic permutation mappings alternate in the sequence A → B → A → B.
- Each regime lasts 1,600 events.
- Observation noise: 8%.
- All three learners receive exactly the same event stream.
- Learners receive no regime labels or transition notifications.
- 60 independent seeds.
- Accuracy is evaluated before each update.
- Recovery latency is the first 100-event window, scanned in 10-event increments, reaching at least 90% accuracy after a transition.

### Compared mechanisms

1. **Uniform forgetting:** all evidence decays by 0.985 per event.
2. **Frequency protection:** same decay, with a small reinforcement multiplier (1.003) applied to the current strongest edge for the active source.
3. **Structural anchors:** decaying working memory plus slowly decaying edge anchors. An edge is anchored after its working-memory share exceeds 0.80. At most two candidate anchors are retained per source.

## Executed results

| Mechanism | Regime A | Regime B | Return A | Return B | Mean steady accuracy |
|---|---:|---:|---:|---:|---:|
| Uniform forgetting | 93.22% | 93.10% | 93.37% | 93.05% | 93.19% |
| Frequency protection | 93.22% | 93.10% | 93.37% | 93.05% | 93.19% |
| Structural anchors | 93.22% | 93.10% | 93.37% | 93.05% | 93.19% |

| Mechanism | Mean recovery latency | Successful transitions / 180 |
|---|---:|---:|
| Uniform forgetting | 65.61 events | 180 |
| Frequency protection | 66.83 events | 180 |
| Structural anchors | 74.39 events | 180 |

## Interpretation

In this parameterization, frequency protection did not improve performance over uniform forgetting. Structural anchors also did not improve steady-state accuracy and slightly slowed recovery.

The tested anchor rule therefore does **not** support the claim that preserving a small set of apparently important relations improves adaptation or recovery. It may preserve outdated hypotheses and interfere with switching.

Uniform forgetting was the simplest and fastest of the three tested policies on this repeated A/B task.

## Important limits

- Synthetic finite-state association task; not physical data.
- The structural anchor rule is one particular heuristic, not a general theory of memory.
- The two regimes are recurring and relatively simple permutations.
- No claim that the system autonomously discovers which memories are universally essential.
- Recovery latency is measured in observed events, not physical time.
- A null or negative result is retained; no parameter tuning was performed after inspecting these results.

## Reproduction

```bash
python experiments/omega_memory_retention_policy_comparison_033.py
```

# Ω × PLEC Graph 005 — Structural memory and autonomous maintenance

**Status:** completed exploratory simulation; not preregistered.  
**Date:** 2026-12-24  
**Runs:** 900 (180 base graphs × 5 arms).  
**Primary metric:** time-averaged largest connected component (LCC) of `|` nodes during the 40-step probe phase.

## Question

Can a graph retain information about prior `|` states in edge weights after all node states are erased, and does that retained structure improve the later recreation of connected `|` clusters? Does local placement outperform a random placement with exactly the same reinforcement budget?

## Design

- Topologies: Erdős–Rényi (ER), Watts–Strogatz small-world (SW), and four-community stochastic block model (MOD).
- Sizes: 64 and 128 nodes; 30 replicates per topology × size; 180 base graphs.
- Five arms per graph: STATIC, LOCAL_PERSIST, RANDOM_PERSIST, LOCAL_DECAY, RANDOM_DECAY.
- Each graph: 40 training steps, 20 washout steps, 40 probe steps; `|` TTL = 3.
- Every arm receives the same deterministic training birth schedule and identical training state trajectory for a given base graph.
- LOCAL reinforcement adds 0.2 to each distinct edge incident to a training `|` node.
- RANDOM reinforcement adds 0.2 to the same number of distinct edges, sampled uniformly at random at each training step.
- No reinforcement cap is used, preventing saturation from changing total reinforcement mass between LOCAL and RANDOM.
- DECAY arms reduce excess edge weight by 10% per washout step and 2% per probe step.
- During probe, an eligible conflict-boundary node has birth probability `min(0.8, 0.28 × (1 + 0.9 × min(2, mean incident edge-weight excess)))`.

## Validation

- All 900 arm-runs are present.
- Training birth counts are identical across arms within each base graph.
- LOCAL and RANDOM perform exactly the same number of distinct edge reinforcement updates at each training step.
- LOCAL and RANDOM have equal total reinforcement mass (within floating-point tolerance).
- Mean degree by topology and size:
  - ER, N=64: 5.853
  - ER, N=128: 6.016
  - SW, N=64: 6.000
  - SW, N=128: 6.000
  - MOD, N=64: 6.155
  - MOD, N=128: 5.995

## Primary results

Paired differences use 180 base graphs and two-sided 95% Student-t intervals. Positive values favour the first-named arm.

| Comparison | Mean LCC difference | 95% interval |
|---|---:|---:|
| LOCAL_PERSIST − RANDOM_PERSIST | 0.006684 | [-0.001824, 0.015192] |
| LOCAL_DECAY − RANDOM_DECAY | -0.005273 | [-0.011704, 0.001157] |
| LOCAL_PERSIST − STATIC | 0.039261 | [0.031298, 0.047224] |
| RANDOM_PERSIST − STATIC | 0.032577 | [0.024435, 0.040719] |

### Additional metrics

| Comparison | Metric | Mean difference | 95% interval |
|---|---|---:|---:|
| LOCAL_PERSIST − RANDOM_PERSIST | final_lcc | 0.002170 | [-0.005541, 0.009882] |
| LOCAL_PERSIST − RANDOM_PERSIST | probe_births | 9.350000 | [-5.080349, 23.780349] |
| LOCAL_PERSIST − RANDOM_PERSIST | mean_occupancy | 0.009341 | [-0.000566, 0.019249] |
| LOCAL_DECAY − RANDOM_DECAY | final_lcc | -0.000868 | [-0.006709, 0.004973] |
| LOCAL_DECAY − RANDOM_DECAY | probe_births | -4.350000 | [-15.410872, 6.710872] |
| LOCAL_DECAY − RANDOM_DECAY | mean_occupancy | -0.004452 | [-0.012425, 0.003520] |

## Topology subgroup check

LOCAL_PERSIST minus RANDOM_PERSIST, mean probe LCC:

| Topology | Mean difference | 95% interval |
|---|---:|---:|
| ER | 0.012044 | [-0.003718, 0.027806] |
| SW | 0.004570 | [-0.006781, 0.015922] |
| MOD | 0.003438 | [-0.013801, 0.020676] |

## Interpretation

1. **The key local-versus-random result is inconclusive.** The 95% paired interval for probe mean LCC in LOCAL_PERSIST minus RANDOM_PERSIST includes zero. This experiment does not establish that concentrating reinforcement on edges incident to previous `|` states is better than distributing the same reinforcement budget randomly.
2. Persistent reinforcement in either placement is associated with higher time-averaged probe LCC than STATIC in this model. This is a broad effect of retained edge-weight perturbations, not evidence for a special local-memory mechanism.
3. Final-step LCC does not show a reliable persistent-local advantage over STATIC or RANDOM_PERSIST. We do not claim autonomous self-maintenance.
4. Decaying memory does not show a reliable local advantage over its random control.
5. These are exploratory results, dependent on the chosen eligibility rule and weight-to-birth coupling. They are not evidence for a universal Ω law or physical memory.

## Main conclusion

This experiment does **not** confirm the strong claim that localized structural memory is superior to matched random memory. It supports only the weaker claim that retained edge-weight perturbations can alter subsequent transient graph dynamics in this toy model. The distinction between memory mass and memory placement remains unresolved.

## Reproduction

Requires Python 3.10+, `networkx`, `numpy`, `pandas`, and `scipy`.

```bash
python experiments/omega_plec_graph_005.py --csv omega_plec_graph_005_raw.csv --summary omega_plec_graph_005_summary.json
```

The runner was executed separately and regenerated the 900-row CSV and summary. The raw CSV is provided as a downloadable artifact and is not committed to GitHub in this revision. This pilot was not preregistered.

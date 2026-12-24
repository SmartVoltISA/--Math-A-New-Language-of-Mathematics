# OMEGA × PLEC Graph 006 — Adaptive Structural Memory Audit

Date: 2026-12-24  
Status: Completed exploratory simulation; design fixed before execution, not independently preregistered.  
Runner: experiments/omega_plec_graph_006.py

## Executive result

The primary comparison does **not** establish a reliable average advantage for topology-aligned adaptive memory over a shuffled memory map with the same weight distribution and exactly matched update budget.

- Primary paired contrast, phase-2 mean LCC: **+0.391 percentage points**
- 95% paired t interval: **−0.356 to +1.139 percentage points**
- Paired seeds: **240**
- Positive / negative / ties: **126 / 114 / 0**

The interval includes zero. The primary hypothesis is therefore not confirmed.

A secondary endpoint, phase-2 final-step LCC, is positive: **+1.042 pp**, 95% interval **+0.359 to +1.724 pp**. This is a secondary endpoint and must not override the inconclusive primary result; it requires independent replication.

## Design

Three topologies (ER, Watts–Strogatz small-world, four-block modular), two sizes (64 and 128), 40 seeds per topology-size cell, 240 base graphs, seven arms and 1,680 arm-runs. Each run includes 40 training steps, a 40-step first probe, a 15-step no-birth washout, and a 40-step second probe. TTL=3, base birth probability=0.28, reinforcement=0.20 and decay=0.98.

The primary endpoint is mean largest connected component fraction during probe phase 2. Full design and controls are recorded in OMEGA_PLEC_GRAPH_006_PROTOCOL.md.

## Arm means

| Arm | Phase-2 mean LCC | Phase-2 final LCC | Phase-2 births |
|---|---:|---:|---:|
| STATIC | 10.958% | 2.865% | 226.85 |
| LOCAL_FIXED | 14.859% | 2.979% | 250.09 |
| SHUFFLED_FIXED | 14.341% | 2.656% | 239.08 |
| LOCAL_DECAY | 12.499% | 2.591% | 236.22 |
| SHUFFLED_DECAY | 12.177% | 2.715% | 230.69 |
| LOCAL_ADAPTIVE | 15.115% | 3.600% | 249.66 |
| SHUFFLED_ADAPTIVE | 14.724% | 2.559% | 245.57 |

## Key paired contrasts — phase-2 mean LCC

| Contrast | Difference | 95% interval |
|---|---:|---:|
| LOCAL_FIXED − SHUFFLED_FIXED | +0.519 pp | −0.182 to +1.220 |
| LOCAL_DECAY − SHUFFLED_DECAY | +0.322 pp | −0.258 to +0.902 |
| LOCAL_ADAPTIVE − SHUFFLED_ADAPTIVE | +0.391 pp | −0.356 to +1.139 |
| LOCAL_ADAPTIVE − STATIC | +4.157 pp | +3.465 to +4.849 |
| SHUFFLED_ADAPTIVE − STATIC | +3.765 pp | +3.131 to +4.399 |
| LOCAL_FIXED − STATIC | +3.901 pp | +3.246 to +4.556 |

Both adaptive arms exceed STATIC on the time-averaged second-phase metric. However, the key question is whether topology-aligned memory beats the shuffled map. The primary contrast does not establish that.

## Validation

- 1,680 / 1,680 rows present.
- Training birth counts equal across arms.
- Training edge-update counts equal across arms.
- Adaptive per-step update counts are matched exactly.
- Adaptive total memory mass is equal between LOCAL_ADAPTIVE and SHUFFLED_ADAPTIVE.
- Fixed local and shuffled memory mass is equal.
- Mean degree: ER64 6.055; ER128 6.079; SW64 6.000; SW128 6.000; MOD64 6.030; MOD128 5.989.
- Maximum deviation of cell mean degree from 6: 0.079.
- All validation checks passed.
- The exact committed runner was executed twice; CSV and JSON outputs were byte-identical by SHA-256.

## Interpretation

Retained edge weights alter subsequent toy-model dynamics relative to neutral weights. A shuffled memory map with the same weight distribution also alters dynamics. The primary experiment does not show a reliable pooled advantage for memory aligned with historical local interactions. A positive final-step endpoint exists, but it is secondary and requires replication. Autonomous self-maintenance after removing the memory-update mechanism has not been demonstrated.

**Conclusion:** Graph 006 does not validate a general law of topology-aligned structural memory. It narrows the hypothesis: memory magnitude/distribution matters in this model; a specific advantage of preserving original edge-to-history alignment remains unproven.

## Limitations
- Synthetic finite graphs and hand-specified transition rules.
- Not an independently preregistered confirmatory study.
- Paired t intervals are summary estimates; a robust/permutation follow-up would strengthen inference.
- Topology subgroups are exploratory.
- Edge weights are abstract memory variables, not physical quantities.
- The graph topology is fixed; no physical substrate or real-world system is represented.

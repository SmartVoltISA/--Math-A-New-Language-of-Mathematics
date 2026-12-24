# OMEGA × PLEC Graph 007 — High-Replication Structural Memory Test

Date: 2026-12-24  
Status: Completed high-replication exploratory / confirmatory-style simulation. The primary contrast and analysis plan were fixed before execution in this session, but were not independently preregistered.  
Runner: `experiments/omega_plec_graph_007.py`

## Executive result

The primary comparison supports a **small pooled advantage** for adaptive memory kept on the edges associated with its own local history, compared with a shuffled map that preserves the same weight distribution and receives the same number of updates per step.

- Primary paired contrast (LOCAL_ADAPTIVE − SHUFFLED_ADAPTIVE), phase-2 mean LCC: **0.705 percentage points**.
- Paired t 95% interval: **0.271 to 1.139 pp**.
- Bootstrap percentile 95% interval: **0.272 to 1.141 pp**.
- Two-sided paired sign-flip test: **p = 0.00156** (100,000 Monte Carlo sign assignments).
- Paired blocks: **600**; positive / negative / ties: **323 / 275 / 2**.

Both confidence intervals exclude zero and the paired sign-flip test is below 0.05. Under this model and parameterization, the primary hypothesis is supported.

## Design

Three graph topologies (ER, Watts–Strogatz small-world, four-block modular), two sizes (64 and 128), 100 seeds per topology-size cell, 600 base graphs, three arms and 1,800 arm-runs. Each run has 40 training steps, 40 steps in probe phase 1, a 15-step no-birth washout, and 40 steps in probe phase 2. TTL=3, base birth probability=0.28, reinforcement=0.20, decay=0.98 and feedback coefficient=0.9.

The primary endpoint is mean largest connected component fraction during phase 2. The complete protocol is in `OMEGA_PLEC_GRAPH_007_PROTOCOL.md`.

## Arm means

| Arm | Phase-2 mean LCC | Phase-2 final LCC | Phase-2 births | Phase-2 mean occupancy |
|---|---:|---:|---:|---:|
| STATIC | 11.215% | 2.996% | 231.97 | 17.774% |
| LOCAL_ADAPTIVE | 15.068% | 3.457% | 251.64 | 19.332% |
| SHUFFLED_ADAPTIVE | 14.363% | 2.504% | 239.52 | 18.344% |

## Secondary endpoints

Final-step LCC contrast (LOCAL_ADAPTIVE − SHUFFLED_ADAPTIVE): **0.953 pp**, t 95% interval **[0.565, 1.341] pp**; sign-flip p=9.9999e-06.

Phase-2 birth-count contrast: **12.11 births**, t 95% interval **[5.20, 19.02]**. LOCAL_ADAPTIVE produced more births on average. This is a possible mediator of the connectedness effect, not an independent proof that the edge arrangement alone causes the whole effect.

## Topology-size heterogeneity

| Cell | LOCAL − SHUFFLED mean LCC | Nominal 95% t interval |
|---|---:|---:|
| ER_64 | -0.026 pp | [-1.151, +1.098] pp |
| ER_128 | -0.036 pp | [-0.889, +0.818] pp |
| SW_64 | +1.439 pp | [+0.339, +2.538] pp |
| SW_128 | +1.526 pp | [+0.669, +2.383] pp |
| MOD_64 | +1.032 pp | [+0.142, +1.922] pp |
| MOD_128 | +0.296 pp | [-1.175, +1.766] pp |

The pooled effect is heterogeneous. The ER cells show essentially no difference. The small-world cells show the clearest positive differences. The modular 64-node cell is positive, while the modular 128-node cell remains uncertain. Subgroup p-values are exploratory, nominal and not multiplicity-adjusted. Therefore this is not evidence for a topology-independent universal mechanism.

## Validation

- 1,800 / 1,800 arm-runs present.
- 600 / 600 generated base graphs independently rechecked as connected.
- Per-step adaptive edge-update budgets matched exactly between LOCAL_ADAPTIVE and SHUFFLED_ADAPTIVE.
- Training edge-update budgets matched across arms.
- Mean degree by topology-size cell is within 0.055 of the target 6.
- The complete runner was executed twice from clean output paths.
- Both executions produced byte-identical CSV and JSON outputs.

## Interpretation

1. The Graph 006 primary result was inconclusive at lower replication.
2. At 100 seeds per topology-size cell, Graph 007 detects a modest pooled phase-2 connectedness advantage for topology-aligned adaptive memory over a shuffled memory map.
3. The effect is not universal across topology classes: it is concentrated in small-world and some modular conditions; ER is null-like.
4. LOCAL_ADAPTIVE also produces more new `|` states, which may mediate some of the LCC increase. The current design does not isolate a purely topological effect from this downstream birth-count pathway.
5. This is a synthetic finite-network result. It does not establish a physical memory law, spontaneous emergence, or autonomous self-maintenance.

**Conclusion:** Graph 007 supports a conditional statement: in this model, with these update rules and parameters, preserving the alignment between adaptive memory and the edges involved in prior local events can improve average later connectedness. The effect depends on topology and may partly operate by increasing subsequent birth activity. The next experiment must separate memory placement from the birth-rate mediation.

## Reproducibility

The raw per-seed dataset is retained as a local conversation artifact; it is not committed in this GitHub revision. SHA-256:
- CSV: `5536a43381a8581649f5c4cc69910b7a630dde817053d686dfa1c240529264ea`
- Summary: `fe33820ea5f9cf84c89de3217ffd97c45897f812f883c91afa6b4e3b6e3b6e7fd303`

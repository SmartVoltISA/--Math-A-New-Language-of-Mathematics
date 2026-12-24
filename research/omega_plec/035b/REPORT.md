# Ω/PLEC 035b — Task retention vs exploration

## Why this follow-up
The first 035 showed little difference in explored-edge counts and fewer active edges under adaptive forgetting. This follow-up adds a fixed hidden set of 12 task edges and measures retention/usage after perturbation.

## Design
- 160 paired seeds × 5 arms = 800 runs.
- 48 nodes, 600 steps, same structural perturbation at step 300.
- 12 latent task edges per system; reward is higher on task edges.
- Measures: task-edge recall, task traversal rate, active edges, distinct edges, visited fraction.
- 3,000 paired bootstrap resamples.

## Aggregates
| Arm | Task-edge recall | Task traversal | Active edges | Distinct edges | Visited fraction |
|---|---:|---:|---:|---:|---:|
| Adaptive decay | 0.058248 | 0.011438 | 92.00 | 181.88 | 0.976953 |
| Constant decay | 0.060900 | 0.017500 | 98.56 | 180.41 | 0.979557 |
| No forgetting | 0.062803 | 0.015000 | 100.26 | 180.36 | 0.980729 |
| No-memory control | 0.062585 | 0.008063 | 98.76 | 195.45 | 0.984635 |
| Random decay | 0.044384 | 0.010563 | 96.11 | 178.85 | 0.970052 |

## Paired contrasts (adaptive minus comparator; 95% bootstrap CI)
| Comparator | Metric | Difference | 95% CI |
|---|---|---:|---:|
| No forgetting | Task-edge recall | -0.004555 | [-0.018809, 0.009422] |
| Constant decay | Task-edge recall | -0.002652 | [-0.018864, 0.013506] |
| Random decay | Task-edge recall | +0.013864 | [+0.000161, +0.027900] |
| No forgetting | Active edges | -8.2625 | [-9.0813, -7.4186] |
| Constant decay | Active edges | -6.5563 | [-7.3188, -5.8125] |

## Interpretation
Selective adaptive retention beat random decay on task-edge recall, but did not beat constant decay or no forgetting. Adaptive decay retained fewer active edges. Therefore selective forgetting is not yet shown to be necessary or generally beneficial. The hidden task is a synthetic benchmark, not a claim about real-world utility.

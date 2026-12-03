# Whole–Part Feedback and Functional Memory — Exploratory Experiment 001

**Status:** Executed exploratory simulation; not preregistered  
**Date:** 2026-12-03  
**Runner:** `experiments/run_whole_part_memory_exploratory_001.py`  
**Evidence class:** Finite stochastic toy-model simulation  
**Scope:** Demonstrate and compare explicit local-state, macro-feedback, adaptive-relation and retained-history terms. This is not a physical model or evidence of a universal law.

## 1. Question

Does adding (a) macro-to-part feedback and (b) retained relational history change the behavior of an adaptive relational system, relative to versions without those terms?

The model instantiates a limited form of the reciprocal architecture:
- local node states influence the macro order parameter;
- the macro order parameter feeds back into local state transitions;
- relations are adaptively rewired using current agreement;
- a memory matrix retains a decaying trace of pairwise agreement and can influence later rewiring.

The model does not infer a boundary autonomously. The initial two-module topology is constructed explicitly. This is a controlled toy system for testing component contributions, not a direct test of spontaneous boundary emergence.

## 2. Four conditions

A 2×2 factorial comparison was run:

| Condition | Macro feedback | Relational memory |
|---|---|---|
| A | Off | Off |
| B | Off | On |
| C | On | Off |
| D | On | On |

The global feedback term is homeostatic: it subtracts a multiple of the current global mean from each node's local interaction drive. Memory is an exponentially decaying pair-history matrix. Current agreement and retained history both influence edge retention and target selection when memory is enabled.

## 3. Model and execution

- Nodes: N=48.
- Initial graph: two ring-like modules, each with local links at offsets 1 and 2, plus 8 cross-module bridges.
- Initial node states: independent random values in {−1,+1}.
- Steps: 300.
- Perturbation: at step 150, reverse 8 randomly selected node states.
- Each step: update node states from local neighbor state and optional macro feedback; update pair-history; attempt up to 8 edge rewires.
- Edge count: 100, preserved by each accepted rewire.
- Replications: 100 seeds, 4 conditions per seed.
- Total records: 400.

The same seed value is used across the four conditions, but stochastic trajectories can diverge after condition-specific random draws. The model is exploratory and was not preregistered.

## 4. Results

Mean absolute global order parameter (lower means closer to a balanced global state):

| Macro feedback | Memory | Pre-perturbation | Post-perturbation | Late |
|---|---|---:|---:|---:|
| Off | Off | 0.2349 | 0.2477 | 0.2650 |
| Off | On | 0.2328 | 0.2642 | 0.2599 |
| On | Off | 0.1494 | 0.1773 | 0.2090 |
| On | On | 0.1467 | 0.1765 | 0.2059 |

Mean final discordant-edge counts:

| Macro feedback | Memory | Discordant edges |
|---|---|---:|
| Off | Off | 41.84 |
| Off | On | 45.56 |
| On | Off | 45.42 |
| On | On | 45.76 |

All 400 runs preserved the graph edge count at 100. The runner asserts this invariant before writing output.

## 5. Paired memory comparison

Difference in late absolute global order, memory-on minus memory-off, paired by seed:

| Macro feedback | Mean paired difference | Across-seed SD | Fraction of seeds with positive difference |
|---|---:|---:|---:|
| Off | −0.0050 | 0.0678 | 0.50 |
| On | −0.0030 | 0.0412 | 0.47 |

The observed memory differences are small relative to across-seed variation and do not show a consistent directional benefit in this model. This is a useful negative/weak result: merely adding a retained trace does not guarantee improved system-level behavior.

## 6. Interpretation

1. The macro feedback term materially changes the global state distribution in this particular model, keeping the absolute global order parameter lower than in the no-feedback conditions.
2. The memory term has no consistent benefit on the selected late global-balance metric in this run.
3. Memory slightly changes relation selection and final discordant-edge counts, but that is not equivalent to improved adaptation or functional memory.
4. The perturbation response does not by itself establish resilience. A separate recovery metric and a better controlled perturbation design would be required.
5. The simulation does not demonstrate spontaneous emergence of a boundary, a new law, physical space generation, consciousness, or universal whole–part reciprocity.

## 7. Limitations and next test

- The two-module topology is supplied at initialization; boundary emergence is not tested.
- The macro feedback law is selected by the experimenter; other functional forms may produce different outcomes.
- The memory trace is a simple pairwise exponential average; it is not a general model of memory.
- There is no matched no-rewiring control in this first factorial probe.
- No confirmatory statistical test or preregistered success threshold was used.
- Node states are binary and the system is small.

Next experiment should preregister a perturbation-recovery endpoint, include a static-topology and shuffled-memory control, and test whether memory improves prediction of future relation changes beyond current state and graph statistics. The boundary should be inferred from the evolving graph rather than supplied as a hidden module label.

## 8. Reproducibility

Run:

```bash
python experiments/run_whole_part_memory_exploratory_001.py --smoke
python experiments/run_whole_part_memory_exploratory_001.py --seeds 100
```

The full run writes `whole_part_memory_exploratory_001.csv` in the working directory.

**Decision:** macro feedback has a clear effect on the chosen global-order measure in this toy model; functional value of the simple memory trace is not demonstrated. Treat this as an exploratory implementation result only.

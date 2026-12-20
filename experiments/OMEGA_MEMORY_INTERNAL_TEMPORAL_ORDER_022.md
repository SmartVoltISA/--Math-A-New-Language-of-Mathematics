# Ω-022 — Memory, Change and the Emergence of Internal Temporal Order

**Status:** exploratory numerical test executed in Python. This is not a test of whether physical time exists.

## Question

Does memory create time, or does it preserve information about an independently occurring sequence of state changes?

## Operational distinction

- Physical/external time: an independently supplied clock parameter.
- Event order: ordering of state transitions.
- Internal temporal memory: retained information about earlier states.
- Subjective time: not modelled here.

## Experiment A: four cases

A scalar state follows a driven damped process when change is enabled:
x[t+1] = 0.82*x[t] + 0.18*(0.25 sin(2πt/80) + 0.08 sin(2πt/17)) + Gaussian noise(0, 0.03).

When change is disabled, x is frozen. Memory follows m[t+1] = rho*m[t] + (1-rho)*x[t] when enabled, with rho=0.95. Otherwise m is held fixed. Four cases were tested: change+memory, change without memory, frozen+memory, frozen without memory; 200 seeds and 500 steps each.

## Experiment B: memory-retention sweep

For rho in {0, 0.5, 0.8, 0.95, 0.99, 1}, compare held-out one-step prediction from current state alone against current state plus memory. Train on 70 independent seeds and test on 30; 800 transitions per seed.

## Results

Four-case mean state variance:
- changing + memory: 0.03042
- changing, no memory: 0.03042
- frozen + memory: 0
- frozen, no memory: 0

Four-case mean memory variance:
- changing + memory: 0.0099
- changing, no memory: 0
- frozen + memory: 0
- frozen, no memory: 0

The frozen system's memory did not evolve because the stored state and current state were identical. Memory did not generate change.

Prediction sweep:
| rho | R² state only | R² state + memory |
|---:|---:|---:|
| 0.00 | 0.960035 | 0.960861 |
| 0.50 | 0.960035 | 0.961788 |
| 0.80 | 0.960035 | 0.962706 |
| 0.95 | 0.960035 | 0.963960 |
| 0.99 | 0.960035 | 0.960858 |
| 1.00 | 0.960035 | 0.960035 |

Memory modestly improved prediction in this particular process, with the largest increment at rho=0.95. At rho=1 it stopped updating and added no predictive information.

## Interpretation

1. Memory is not necessary for an externally indexed sequence of changes to occur.
2. Memory is necessary in this model for retaining an internal trace of previous states.
3. Memory alone did not create change in the frozen system.
4. The tested memory variable carries history and can add predictive information; it is not identical to the external time parameter.
5. This supports a narrower Ω hypothesis: memory is a mechanism for internal temporal continuity, not evidence that memory and physical time are identical.

## Limitations

This is a one-dimensional synthetic process with a known external time index, chosen dynamics and an exponential memory trace. It does not derive time from first principles, model relativistic time, thermodynamic arrows of time, causal structure, or consciousness. The predictive gain is small and specific to this data-generating process.

## Decision

**No evidence that memory creates physical time. Evidence that memory stores temporal history and can support prediction.** A stronger theory must derive event ordering and temporal metrics without assuming an external clock, then compare with physical clocks and thermodynamic processes.

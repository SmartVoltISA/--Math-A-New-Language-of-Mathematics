# Ω-023 — Emergence of Internal Temporal Order Without a Clock Input

**Status:** exploratory simulation executed locally; source and report committed and fetched back from GitHub.

## Research question

Can an autonomous system recover the order of its own state changes without receiving an external clock variable, and does a changing memory trace improve this ability?

## Model

Six coupled phase variables evolve autonomously:
- initial phases and intrinsic rates are randomized per seed;
- observed state is the vector of sine-transformed phases;
- phase increments depend on intrinsic rates and internal coupling;
- no timestamp, clock reading, or time-of-day variable is supplied to the simulated system.

Three conditions:
1. **memory:** exponential memory m[t+1]=0.94m[t]+0.06x[t], memory contributes to coupling, and the relation matrix slowly adapts using the outer product of current state and memory;
2. **no_memory:** memory is zero and coupling uses current state only;
3. **frozen_memory:** memory is initialized once and never updated.

## Task

For randomly sampled pairs of snapshots, predict which snapshot occurred later. A linear least-squares classifier is trained on 1,500 sampled pairs and evaluated on 1,000 held-out pairs per seed. Features are state difference, memory difference, both, or shuffled-memory difference. Forty independent seeds are run per condition.

The external iteration index is withheld from the system but used by the experimenter to label the correct order. Thus this is temporal-order reconstruction, not derivation of physical time from nothing.

## Results

Mean held-out pairwise direction accuracy:

| System | State only | Memory only | State + memory | Shuffled memory |
|---|---:|---:|---:|---:|
| Memory + adaptive relations | 64.92% | 65.78% | **83.59%** | 52.22% |
| No memory | 63.76% | 50.11% | 63.35% | 49.84% |
| Frozen memory | 65.27% | 50.11% | 64.75% | 49.84% |

Across-seed standard deviation for the combined state+memory condition was 8.13 percentage points. The shuffled-memory control is near chance.

## Interpretation

- The system can infer some temporal order from its changing states even without memory; autonomous state trajectories carry directional information.
- A changing memory trace combined with adaptive relations substantially improves pairwise order reconstruction in this particular synthetic system.
- Frozen memory contributes no useful temporal direction.
- Shuffling memory destroys its order information.
- Therefore, the result supports memory as a mechanism that strengthens internal temporal continuity and order reconstruction. It does not show that memory creates physical time.

## Important limitation

The simulation still has discrete update steps. The experimenter uses those steps to define ground-truth event order. The system receives no clock input, but the model does not derive a temporal metric or physical time from first principles. In addition, memory and adaptive relation updates are coupled in the positive condition; their separate causal contributions require a factorial follow-up experiment.

## Decision

**Partial support:** changing memory plus adaptive relations improves reconstruction of temporal order without a clock input. The stronger claim that time itself is a consequence of memory remains unproven.

## Next experiment

Run a full factorial design separating (a) memory update, (b) adaptive relation update, and (c) memory-to-relation coupling. Then test whether the system can estimate not only event order but relative elapsed intervals, and whether the estimate remains stable under changes in update rate.

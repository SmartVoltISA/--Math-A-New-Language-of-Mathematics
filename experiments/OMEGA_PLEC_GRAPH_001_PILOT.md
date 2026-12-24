# Ω × PLEC Graph 001 — Exploratory Pilot

**Date:** 2026-12-24  
**Status:** EXECUTED EXPLORATORY PILOT; NOT PREREGISTERED  
**Canonical impact:** none. Ω-Math v0.9 and the PLEC arithmetic candidate are unchanged.

## 1. Question

Does a locally generated third state `|` become more structurally organized when its birth is conditioned on a mixed local neighborhood, when it persists for four steps, or when nearby third-state nodes increase its birth probability?

This is a toy graph-dynamics experiment. It does not yet implement a formally specified Ω₀ operator and does not establish a physical or universal law.

## 2. Model

- Undirected random graphs, target mean degree 6.
- Sizes: N=64 and N=128.
- 100 paired random seeds per size.
- 60 synchronous update steps.
- Initial node states are independent +1 or -1 with probability 1/2.
- A binary node is a boundary candidate when its nonzero neighbors include both signs and the normalized local imbalance is at most 0.34.
- Candidate birth probability is 0.35.
- Third state is encoded as 0 and expires after its declared TTL; on expiry the node returns to the local majority sign (random tie-break).
- Feedback arm multiplies birth probability by (1 + 0.75 × number of adjacent third-state nodes), capped at 0.95.

## 3. Arms and controls

1. `null`: no third-state births.
2. `boundary`: local mixed-neighborhood birth, TTL=1.
3. `memory4`: same local birth rule, TTL=4.
4. `feedback`: local birth, TTL=1, positive local feedback.
5. `matched_random_boundary`: random node placement with exactly the boundary arm's per-step birth count and TTL=1.
6. `matched_random_memory4`: random placement with the memory arm's per-step birth count and TTL=4.
7. `matched_random_feedback`: random placement with the feedback arm's per-step birth count and TTL=1.

The matched controls isolate placement/selection from the number and timing of births. All arms use the same graph and initial binary state within each seed.

## 4. Execution

- 2 graph sizes × 100 seeds × 7 arms = **1,400 arm-runs**.
- 60 updates per arm-run.
- Runner: `omega_plec_graph_001.py`.
- Raw per-seed output: `omega_plec_graph_001_raw.csv`.
- Summary: `omega_plec_graph_001_summary.json`.
- Standard-library Python only; deterministic seed derivation is in the runner.

## 5. Results

### Mean largest connected third-state component, averaged over time

| N | Boundary | Matched random | Memory 4 | Matched random memory 4 | Feedback | Matched random feedback |
|---:|---:|---:|---:|---:|---:|---:|
| 64 | 3.066% | 3.127% | 7.904% | 7.560% | 3.147% | 3.195% |
| 128 | 2.314% | 2.186% | 8.779% | 8.024% | 2.296% | 2.215% |

### Paired differences versus each arm's own matched-random control

Approximate 95% normal intervals across 100 paired seeds (1.96 × paired standard error; recalculated by executing the committed runner):

| N | Mechanism | Mean LCC difference | Approx. 95% interval |
|---:|---|---:|---:|
| 64 | Boundary | -0.061 pp | [-0.153, +0.031] pp |
| 64 | Memory 4 | +0.344 pp | [+0.191, +0.498] pp |
| 64 | Feedback | -0.048 pp | [-0.144, +0.047] pp |
| 128 | Boundary | +0.128 pp | [+0.058, +0.197] pp |
| 128 | Memory 4 | +0.755 pp | [+0.631, +0.879] pp |
| 128 | Feedback | +0.081 pp | [+0.014, +0.148] pp |

Here pp means percentage points of total graph size. The interval is descriptive and uses a normal approximation; it is not a preregistered confirmatory test.

### Final-state caveat

The final largest-component fraction was lower than its matched-random control for all three mechanisms at both sizes. For memory 4, the time-averaged component was larger, but the final component was not. This is evidence of increased transient persistence/aggregation in this model, not stable self-sustaining organization.

## 6. Interpretation

1. **Boundary selection alone:** no consistent benefit. It is slightly below random at N=64 and slightly above at N=128; the absolute effect is small.
2. **Finite persistence:** the clearest positive effect. Memory 4 raises the time-averaged largest third-state component relative to a random placement control with the same birth schedule. However, the final component is smaller than the matched control. The mechanism increases temporal occupancy and transient connectedness, not demonstrated long-term structural stability.
3. **Local feedback:** effect is small. The positive difference at N=128 is modest; the N=64 interval includes zero. Final components are again smaller than matched random.
4. No arm demonstrates spontaneous discovery of modules, a new algebraic law, physical emergence, or autonomous boundary formation.

## 7. Limitations

- The graph family is a simple random graph with a narrow mean-degree range.
- Only two graph sizes were tested.
- The third state is a model label (0), not the PLEC arithmetic symbol proven to have the intended semantics.
- The boundary rule is supplied as an explicit local predicate; this is not an endogenous Ω₀ derivation.
- No topology sweep, degree-preserving rewiring control, shuffled-boundary control, or independent implementation has yet been completed.
- The experiment was exploratory and not preregistered. Treat p-values and confirmatory language as out of scope.

## 8. Decision

**Keep all mechanisms as candidates; promote none to canonical Ω or SPACE.**

The only provisional mechanism worth carrying forward is finite persistence, because it increased time-averaged connectedness against a birth-count- and TTL-matched random control. Its failure to improve the final component is a critical counter-result.

## 9. Next experiment: Ω × PLEC Graph 002

Before execution, preregister:
- at least three graph families (ER, ring-lattice/rewired, modular with hidden labels withheld from the rule);
- multiple scales (e.g. N=64, 128, 256);
- persistence sweep (TTL 1, 2, 4, 8);
- local balance threshold sweep;
- birth-rate matched random, shuffled-boundary, and no-memory controls;
- primary outcome fixed in advance (time-integrated LCC and final LCC reported separately);
- seed list, stopping rule, and full raw per-seed output.

Graph 002 must test whether persistence still helps when topology, scale, and birth opportunity are controlled. Only then consider promotion to a supported synthetic mechanism.

## 10. Reproduction

Run:

`python experiments/omega_plec_graph_001.py --csv omega_plec_graph_001_raw.csv --summary omega_plec_graph_001_summary.json`

This record is an exploratory computational result, not evidence for a universal law.

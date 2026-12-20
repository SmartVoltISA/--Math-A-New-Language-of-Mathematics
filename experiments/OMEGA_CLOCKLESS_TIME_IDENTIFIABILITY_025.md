# Ω-025 — Clockless Time Identifiability

**Status:** EXECUTED — synthetic structural test  
**Question:** Can a system infer external speed/duration from its ordered state history, memory trace, and path-change measure alone, when no external timestamps or clock are supplied?

## Hypothesis under test

Candidate proposition: temporal measure may be derived from change, memory, and relations rather than supplied as an independent clock.

Ω-025 tests a necessary identifiability question first: if the observed state history is exactly the same, but the external duration assigned to that history differs, can any estimator using only that history recover the differing external speed?

## Preregistered test structure

- Construct one deterministic trajectory of 501 states in a three-dimensional state space.
- Reuse exactly the same ordered trajectory for three external durations: 2.0, 1.0, and 0.5 units (nominal speed multipliers 0.5, 1.0, 2.0).
- Do not provide those durations or timestamps to the state-history measures.
- Compute path length, exponential-memory innovation (rho = 0.94), transition count, and mean change per observed transition.
- Add a pause control by inserting 200 repeated copies of one state.
- This is a synthetic identifiability test, not a physical simulation.

## Executed results

| Case | External duration (hidden from estimator) | Path length | Memory innovation | Observed transitions | Mean change / transition |
|---|---:|---:|---:|---:|---:|
| Same path, speed 0.5 | 2.0 | 7.76176828 | 7.66128393 | 500 | 0.01552354 |
| Same path, speed 1.0 | 1.0 | 7.76176828 | 7.66128393 | 500 | 0.01552354 |
| Same path, speed 2.0 | 0.5 | 7.76176828 | 7.66128393 | 500 | 0.01552354 |
| Same path + 200 repeated states | 2.0 | 7.76176828 | 7.67490127 | 700 | 0.01108824 |

The three time-rescaled cases produce exactly the same observable state sequence. Consequently, all deterministic measures computed solely from that sequence are identical. External duration/speed is not identifiable from these observations.

The pause control preserves path length but increases transition count and slightly changes memory innovation. This shows that the measures respond differently to repeated stationary observations; however, the count of repeated observations is not itself a physical duration unless a sampling convention or independent process gives it that meaning.

## Result

**SUPPORTED:** A path-derived measure can characterize accumulated state change. A memory trace can preserve information about the order/history of states.

**NOT SUPPORTED:** External elapsed time or absolute speed cannot be recovered from an identical state history when the only difference is an unobserved time reparameterization.

This is a general identifiability limitation: if two cases provide identical inputs to an estimator, no estimator using only those inputs can distinguish the cases.

## Implication for Ω

The statement “speed is time” needs a sharper operational definition.

- If “time” means accumulated change/event measure, a path-based internal measure is a candidate.
- If “time” means rate of change, rate requires a comparison process or reference interval. Without one, absolute speed is not identifiable.
- If “time” means physical elapsed duration, this experiment does not derive it.

A possible next experiment should introduce a second endogenous process as a relational reference (without exposing timestamps), then test whether a system can infer relative rates and detect pauses. That would test relational/internal time, not absolute physical time.

## Limitations

- Synthetic deterministic trajectory; no physical data.
- No adaptive relation matrix was used in this first identifiability test.
- The three external durations are labels for the evaluator, not inputs to the system.
- A discrete observation count is not automatically equivalent to physical time.
- No claim is made that time has been derived from memory or change.

## Reproduction

Run:

```bash
python experiments/omega_clockless_time_identifiability_025.py
```

The script prints the four result rows above.

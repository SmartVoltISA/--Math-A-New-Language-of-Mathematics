# Ω–PLEC TIME / POSSIBILITY 001 — Protocol

## Research question

Can two states with the same scalar observable have different future responses because their hidden internal configurations were shaped by different histories?

## Hypothesis

H1: In a heterogeneous hysteron ensemble, at least some distinct reachable internal configurations with identical macrostate (M) will respond differently to at least one common future field probe.

H0: For all reachable internal configurations sharing (M), every common future field probe yields the same next macrostate.

## Model

- 12 binary hysterons per ensemble.
- Up thresholds: independent (U(0.1,1.0)).
- Down thresholds: independent (U(-1.0,-0.1)).
- Initial state: all hysterons −1.
- Relay update: switch +1 when (H geq alpha_i); switch −1 when (H leq eta_i); otherwise retain state.
- Macro-observable: (M=sum_i s_i).
- History field grid: 41 equally spaced points on [-1,1].
- Future probe grid: 41 equally spaced points on [-1,1].
- 100 independent threshold ensembles, seeds 8000 through 8099.
- 5,000 random histories per ensemble; each history has 2–15 random field values and ends at H=0.

## Procedure

1. Generate one threshold ensemble.
2. Generate 5,000 histories from the all-negative state.
3. Compute the exact reachable-state closure under the future probe grid.
4. Group reachable states by scalar macrostate M.
5. Within each M group, compare all pairs if there are at most 20; otherwise sample 20 pairs without replacement using the ensemble's fixed RNG.
6. Apply the same future probe fields to both states.
7. Record whether at least one probe produces different next macrostates.
8. Repeat for all 100 ensembles.

## Primary endpoint

Fraction of tested same-M pairs that have at least one differing next macrostate under the common probe grid.

## Secondary endpoints

- Number of reachable internal states.
- Number of distinct macrostate values.
- Mean fraction of probe fields yielding different next macrostates per pair.
- Maximum number of reachable internal states in one macrostate class.

## Result interpretation

A positive result demonstrates that M alone is not a sufficient predictive state variable in this model. It does not show that the full history must be stored: the full internal state vector is sufficient for deterministic prediction.

## Limitations

Synthetic rate-independent model; finite field grid; sampled history distribution; no laboratory data; no finite-time kinetics; no threshold drift; no claim of a new physical law.

## Falsification

The hypothesis is not supported if every tested same-M pair has identical responses to all future probe fields. A stronger follow-up should use finer field grids, larger ensembles, finite-rate dynamics, and independently validated physical measurements.

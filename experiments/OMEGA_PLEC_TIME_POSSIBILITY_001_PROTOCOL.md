# Ω–PLEC TIME / POSSIBILITY 001 — Protocol

## Question

Can two reachable internal configurations with the same scalar macro-observable respond differently to identical future field probes?

## Hypotheses

- H1: At least some distinct reachable configurations with identical \(M\) have different next macrostates under a common future field.
- H0: Every pair of reachable configurations sharing \(M\) has identical next macrostate for every field in the declared probe grid.

## Model

- 12 binary hysterons per ensemble.
- Up thresholds: independent \(U(0.1,1.0)\).
- Down thresholds: independent \(U(-1.0,-0.1)\).
- Initial state: all hysterons \(-1\).
- Update: switch to \(+1\) if \(H\geq\alpha_i\); switch to \(-1\) if \(H\leq\beta_i\); otherwise retain state.
- Macro-observable: \(M=\sum_i s_i\).
- History and probe grids: 41 equally spaced values on [-1,1].
- 100 ensembles, seeds 8000–8099; 5,000 histories per ensemble.

## Procedure

1. Generate threshold values for one ensemble.
2. Generate 5,000 random histories, each with 2–15 field values, from the all-negative initial state; end each history at \(H=0\).
3. Enumerate the exact reachable-state closure under the finite future probe grid.
4. Group reachable internal configurations by \(M\).
5. Compare all pairs in classes of at most 20 states; otherwise sample 20 pairs without replacement.
6. Apply the same future field probes to both states.
7. Record whether at least one probe yields different next macrostates.
8. Repeat for all 100 ensembles.

## Primary endpoint

Fraction of tested same-\(M\) pairs with at least one differing next macrostate.

## Secondary endpoints

- Reachable internal-state count.
- Number of distinct macrostate values.
- Mean fraction of probe fields producing different next macrostate.
- Maximum number of internal configurations sharing one macrostate.

## Interpretation boundary

A positive result shows that \(M\) alone is not a sufficient predictive state variable in this model. It does not show that the raw history must be stored: the complete internal state vector is sufficient for deterministic prediction.

## Falsification

H1 is not supported if every tested same-\(M\) pair has identical responses over the complete declared probe grid. Finite field-grid resolution and sampled histories are explicit limitations.

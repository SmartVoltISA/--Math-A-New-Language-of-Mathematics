# Ω-ZERO Engine v1.0 — Detection and Qualification

## Purpose
Turn the existing Ω-ZERO registry and audits into an executable mechanism that detects and qualifies a declared zero phenomenon. This is the first integrated working prototype, not an exhaustive automatic mathematician.

## Pipeline
1. **Typed input:** the caller declares the candidate mechanism and supplies the evidence required for that type.
2. **Validation:** the engine checks that required data exist and have supported numeric/vector/matrix shapes.
3. **Detection:** it evaluates the declared zero condition, cancellation, observer collision, or contradiction.
4. **Qualification:** it returns exact, approximate, nonzero, cancellation, collision, distinguished, contradictory, or insufficient-evidence status.
5. **Explanation:** it returns the evidence used and cautions that prevent overclaiming.

## Supported input types
- `scalar_root`, `zero_displacement`, `cycle_closure`
- `zero_vector`, `zero_matrix`
- `cancellation`
- `metric_zero`, `pseudometric_zero`
- `operator_kernel`, `projection_collapse`
- `zero_determinant`
- `observer_collision`

## Qualification rules
- Exact zero is tested separately from approximate zero.
- Approximate zero requires an explicit non-negative tolerance; default tolerance is zero.
- Cancellation reports the total and whether all individual terms were themselves zero.
- A metric assigning zero distance to explicitly distinct points is flagged as a contradiction; the analogous pseudometric case is allowed.
- An observer collision requires two distinct source states with equal supplied outputs. It establishes ambiguity for that pair, not global non-injectivity.
- Missing or unsupported evidence is returned as insufficient evidence, never guessed.

## Run
Self-test:
```bash
python experiments/omega_zero_engine_v1.py --self-test
```

Classify one JSON case:
```bash
echo '{"kind":"cancellation","terms":[8,-8]}' | python experiments/omega_zero_engine_v1.py
```

Example output includes `detected_type`, `qualification`, `status`, `evidence`, `explanation`, and `cautions`.

## Verification
17 deterministic checks passed locally. The tests include exact/approximate/nonzero residuals, zero vector/matrix, cancellation with nonzero terms, metric/pseudometric distinction, observer collision, missing evidence, unknown type, and zero determinant distinction.

## Explicit limitations
- The engine does **not** infer the mathematical type from arbitrary raw data or prose. A typed case declaration is required.
- It does not yet implement symbolic function solving, general matrix rank/kernel computation, arbitrary nonlinear observer comparison, topology/measure certificates, or robust numerical conditioning.
- Floating-point approximate qualification depends on the caller's tolerance and units. The engine does not invent a tolerance.
- A zero determinant is not a zero matrix; an observer collision for one pair is not a proof about the entire domain.
- The current engine detects and qualifies supported supplied cases; registry expansion and broader automatic type inference are future work.

## Decision
Ω-ZERO now has a working typed detection-and-qualification core for the listed cases. It is not yet a universal zero detector. The next gate is to add automated type-specific evidence producers (rather than asking the caller to supply precomputed residuals/outputs), then test against adversarial and ambiguous inputs.

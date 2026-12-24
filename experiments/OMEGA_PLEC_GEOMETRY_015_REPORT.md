# OMEGA-PLEC-GEOMETRY-015 — Collective vector with independent stream cycles

## Execution
- 30 deterministic seeds.
- 4 coupling strengths: 0.00, 0.08, 0.25, 0.60.
- 3 conditions: VECTOR_PLUS_CYCLES, PHASE_LOCKED_CONTROL, INDEPENDENT_CONTROL.
- 360 runs; 500 steps/run; 720,000 stream-state updates per execution.
- 1,440 diagnostic records.
- Full repeated execution produced byte-identical CSV.
- CSV SHA-256: `4dff95660e218205e968835eed1a3bed661e134853bb3a7f18e8f993cb67ec84`.

## Question
Can the system maintain a common resultant vector while the four streams retain different cyclic phases and intrinsic rates?

## Model
Four stream vectors have a common candidate axis and a transverse cyclic component. Each stream has its own phase and intrinsic angular frequency. Coupling aligns the common axes. In PHASE_LOCKED_CONTROL, coupling also pulls phases toward their circular mean. INDEPENDENT_CONTROL has no common-axis coupling.

This is an abstract phase/vector model. It tests a mathematical possibility, not a physical law. The common axis and cyclic components are explicitly built into the model; spontaneous emergence of this geometry is not tested.

A temporary perturbation is applied during steps 151–300 by increasing noise. Metrics are sampled at steps 100, 250, 400, and 500.

## Recovery phase means
30 seeds per cell.

| Coupling | Condition | Collective vector magnitude | Phase order |
|---:|---|---:|---:|
| 0.00 | VECTOR_PLUS_CYCLES | 0.8628 | 0.1781 |
| 0.00 | PHASE_LOCKED_CONTROL | 0.8628 | 0.1781 |
| 0.00 | INDEPENDENT_CONTROL | 0.8628 | 0.1781 |
| 0.08 | VECTOR_PLUS_CYCLES | 0.9018 | 0.1781 |
| 0.08 | PHASE_LOCKED_CONTROL | 0.9006 | 0.1422 |
| 0.08 | INDEPENDENT_CONTROL | 0.8628 | 0.1781 |
| 0.25 | VECTOR_PLUS_CYCLES | 0.9156 | 0.1781 |
| 0.25 | PHASE_LOCKED_CONTROL | 0.9168 | 0.2307 |
| 0.25 | INDEPENDENT_CONTROL | 0.8628 | 0.1781 |
| 0.60 | VECTOR_PLUS_CYCLES | 0.9172 | 0.1781 |
| 0.60 | PHASE_LOCKED_CONTROL | 0.9384 | 0.5188 |
| 0.60 | INDEPENDENT_CONTROL | 0.8628 | 0.1781 |

## Paired comparison: VECTOR_PLUS_CYCLES minus PHASE_LOCKED_CONTROL
Recovery phase, paired by seed.
- Coupling 0.08: collective magnitude +0.00120 (95% CI [+0.00050,+0.00189]); phase-order +0.03589 (95% CI [+0.01785,+0.05392]).
- Coupling 0.25: collective magnitude -0.00116 (95% CI [-0.00342,+0.00110]); phase-order -0.05254 (95% CI [-0.10028,-0.00481]).
- Coupling 0.60: collective magnitude -0.02127 (95% CI [-0.02528,-0.01726]); phase-order -0.34065 (95% CI [-0.39773,-0.28356]).
At coupling 0.00 the two conditions are identical by construction; no inferential test is meaningful.

## Interpretation
1. A common vector and distinct cycles can coexist in this model because coupling acts on common axes while phases retain their own intrinsic dynamics.
2. Strong phase coupling increases phase order and erodes phase independence.
3. The low-to-moderate coupling region is interesting: the collective vector is maintained while phase order remains below full synchronization.
4. This demonstrates compatibility under explicit assumptions, not that nature uses this mechanism.

## Critical limitations
- The common axis and transverse cycles are prescribed, not emergent.
- Four stream vectors are coarse-grained degrees of freedom, not spatially resolved fluid channels.
- The perturbation is noise-only, not a full geometric or boundary perturbation.
- Collective vector magnitude is not proof of a stable corridor.
- The model does not include local flux conservation, interface transfer, or independent inner/outer zero-crossing times.

## Conclusion
Collective directionality does not require identical stream phases. A system can have a stable resultant vector while its constituent streams continue cycling independently. The next step is to test whether this can arise from local, conserved four-channel dynamics without prescribing the common axis.

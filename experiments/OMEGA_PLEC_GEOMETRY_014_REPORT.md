# OMEGA-PLEC-GEOMETRY-014 — Local four-flow corridor under perturbation

## Execution status
Completed 96 runs and repeated the full experiment. The two raw CSV outputs are byte-identical.

- 24 paired seeds (14000–14023)
- 4 arms
- 64 particles per run (16 per labeled stream)
- 300 steps per run
- 1,843,200 particle updates per execution
- 288 diagnostic records
- Raw CSV SHA-256: `376778cebd7afbf77d821f0091afeb7e89e3ae85ba010214122417fcc80b4a04`

## Research question
Can four labeled streams retain distinct directions and remain coherent when coupling occurs locally at interfaces, rather than by global averaging?

## Model definition
The four streams are treated as the corridor itself:
- streams 0 and 1 are the inner pair;
- streams 2 and 3 are the outer pair;
- local same-stream alignment, short-range repulsion, and noise govern particle motion;
- cross-stream interaction is applied only between nearby particles belonging to designated neighboring stream pairs.

No toroidal density, central potential, or fixed horizon is imposed. The model uses a periodic 3D cube. The four stream directions are prescribed at initialization; spontaneous emergence is not tested.

## Conditions
- W0: steps 1–100.
- PERTURB: steps 101–200, with a persistent common +z velocity bias and tripled noise.
- RETURN: steps 201–300, perturbation removed.

Arms:
1. LOCAL_INTERFACE — local exchange between selected adjacent stream pairs.
2. NO_CROSS_EXCHANGE — no cross-stream exchange.
3. GLOBAL_MEAN_CONTROL — global velocity-mean alignment.
4. SHUFFLED_INTERFACE — local exchange with a different pairing of cross-stream interfaces.

## Phase means
Values are averages over 24 seeds.

| Arm | Phase | Mean coherence | Minimum coherence | Mean directional separation (rad) | Interface pair dot |
|---|---|---:|---:|---:|---:|
| LOCAL_INTERFACE | W0 | 0.5096 | 0.4108 | 1.8704 | -0.2956 |
| LOCAL_INTERFACE | PERTURB | 0.9379 | 0.9178 | 0.1196 | 0.9909 |
| LOCAL_INTERFACE | RETURN | 0.5268 | 0.4196 | 0.4302 | 0.8807 |
| NO_CROSS_EXCHANGE | W0 | 0.6085 | 0.5242 | 1.9026 | -0.3948 |
| NO_CROSS_EXCHANGE | PERTURB | 0.9436 | 0.9260 | 0.1168 | 0.9914 |
| NO_CROSS_EXCHANGE | RETURN | 0.5748 | 0.4663 | 0.3980 | 0.9010 |
| GLOBAL_MEAN_CONTROL | W0 | 0.9786 | 0.9722 | 0.0647 | 0.9969 |
| GLOBAL_MEAN_CONTROL | PERTURB | 0.9564 | 0.9425 | 0.1002 | 0.9937 |
| GLOBAL_MEAN_CONTROL | RETURN | 0.9799 | 0.9725 | 0.0661 | 0.9973 |
| SHUFFLED_INTERFACE | W0 | 0.5087 | 0.4100 | 1.8689 | -0.4053 |
| SHUFFLED_INTERFACE | PERTURB | 0.9378 | 0.9180 | 0.1208 | 0.9907 |
| SHUFFLED_INTERFACE | RETURN | 0.5231 | 0.4240 | 0.4184 | 0.8806 |

## Paired return-phase contrasts
LOCAL_INTERFACE minus NO_CROSS_EXCHANGE:
- Mean coherence: -0.04795; 95% CI [-0.05688,-0.03901].
- Minimum coherence: -0.04668; 95% CI [-0.06590,-0.02746].
- Mean directional separation: +0.03226 rad; 95% CI [-0.00065,+0.06517].
- Interface pair dot: -0.02028; 95% CI [-0.03715,-0.00341].

LOCAL_INTERFACE minus GLOBAL_MEAN_CONTROL:
- Mean coherence: -0.45309; 95% CI [-0.47621,-0.42996].
- Minimum coherence: -0.55292; 95% CI [-0.58760,-0.51824].
- Mean directional separation: +0.36416 rad; 95% CI [+0.31540,+0.41292].
- Interface pair dot: -0.11653; 95% CI [-0.14356,-0.08950].

LOCAL_INTERFACE minus SHUFFLED_INTERFACE:
- Mean coherence: +0.00378; 95% CI [-0.00452,+0.01207].
- Minimum coherence: -0.00437; 95% CI [-0.03142,+0.02269].
- Mean directional separation: +0.01182 rad; 95% CI [-0.01873,+0.04237].
- Interface pair dot: +0.00015; 95% CI [-0.01666,+0.01697].

## Interpretation
1. Global-mean alignment almost completely merges the four mean directions. It yields high coherence but destroys directional distinction.
2. Local interface coupling does not outperform the shuffled interface pairing on the measured return-phase diagnostics. The specific topology of the selected interfaces is therefore not supported by this experiment.
3. Local interface coupling is slightly worse than no cross-stream exchange in mean coherence at return. Its directional-separation advantage is small and its confidence interval includes zero.
4. The imposed perturbation is strong: all arms become highly aligned during PERTURB. After removal, the local and no-cross arms only partly recover their initial directional separation. The global-mean arm remains merged.

## Conclusion
GEOMETRY-014 does not establish a stable four-stream corridor or a special benefit of the proposed local interface topology. It does show that global alignment is the wrong organizing mechanism if four distinct streams must remain distinct. The current local-exchange rule is not yet sufficient to produce a robust corridor.

## Limitations
- The streams and initial directions are prescribed, not spontaneously generated.
- The periodic cube and particle dynamics are abstract computational choices, not a physical fluid or cosmological theory.
- The perturbation includes a common directional bias; it tests resilience to a strong directional forcing, not every possible disturbance.
- The measured interface dot product is a coarse direction statistic, not a direct measurement of a physical horizon or the full geometric 0 operator.
- The number of seeds (24) is a pilot-scale replication.

## Next step
Represent four continuous flux fields with local conservation and interface transfer, rather than particle alignment alone. Vary perturbation strength and direction, and separately test whether a corridor emerges from initially unstructured conditions.

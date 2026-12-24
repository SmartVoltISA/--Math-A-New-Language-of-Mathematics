# OMEGA-PLEC-GEOMETRY-013 — Four-stream corridor persistence

## Status
Executed 160 runs and repeated the full experiment. The raw CSV files were byte-identical across executions.
- 40 paired seeds (7000–7039), 4 arms, 96 particles/run, 500 steps/run.
- 7,680,000 particle updates per execution; 1,120 diagnostic rows.
- Raw CSV SHA-256: 88d15a83db133fa7153c725a7f1b305e344289763310714a09f9340809c15360.

## Conceptual correction
The four streams are treated as the corridor itself, not as particles inside a separately imposed torus.

## Model
3D periodic cube, side 12. Uniform initial positions; no central potential, imposed torus density, or fixed horizon. Four labeled streams have 24 particles each. Local same-stream alignment, short-range repulsion, isotropic noise, and fixed particle speed are used. Four initial directions are +x, −x, +y, −y.

## Arms
- FOUR_STREAM_COHERENT: four directional groups with full cross-stream global-mean coupling.
- FOUR_STREAM_WEAK_CROSS: same initialization with one-quarter cross-stream coupling.
- TWO_STREAM_CONTROL: four labels mapped onto two opposing directions.
- RANDOM_LABEL_CONTROL: four labels assigned random balanced directions.

## Final-step means (40 seeds)
| Arm | Mean stream coherence | Minimum stream coherence | Mean direction separation (rad) | Opposition score |
|---|---:|---:|---:|---:|
| FOUR_STREAM_COHERENT | 0.4256 | 0.3012 | 0.6185 | 0.2249 |
| FOUR_STREAM_WEAK_CROSS | 0.2227 | 0.1290 | 1.4919 | 0.9268 |
| TWO_STREAM_CONTROL | 0.2097 | 0.1232 | 1.5923 | 1.0170 |
| RANDOM_LABEL_CONTROL | 0.2115 | 0.1234 | 1.5656 | 0.9972 |

## Paired contrasts: full four-stream coupling minus controls
Mean stream coherence:
- vs weak cross: +0.20291; 95% CI [+0.17405,+0.23178].
- vs two-stream: +0.21596; 95% CI [+0.18755,+0.24437].
- vs random: +0.21413; 95% CI [+0.18515,+0.24311].

Minimum stream coherence:
- vs weak cross: +0.17211; 95% CI [+0.13434,+0.20989].
- vs two-stream: +0.17795; 95% CI [+0.14206,+0.21385].
- vs random: +0.17781; 95% CI [+0.14214,+0.21348].

Mean direction separation:
- vs weak cross: −0.87332 rad; 95% CI [−1.00592,−0.74073].
- vs two-stream: −0.97372 rad; 95% CI [−1.10127,−0.84616].
- vs random: −0.94708 rad; 95% CI [−1.07589,−0.81828].

Centroid separation differences were not statistically clear. Listed coherence and direction-separation contrasts have p<0.001.

## Interpretation
Full cross-stream coupling makes all four labeled streams more directionally coherent, but it also makes their mean directions substantially less distinct. The opposition score falls sharply. Strong global coupling tends to align/merge streams rather than preserve four distinct counter-directed channels.

This is not evidence that a four-stream corridor forms. It shows a trade-off: stronger global coupling improves within-stream coherence while eroding the directional distinctions that define four separate streams.

## Critical limitation
The full cross-stream term couples every particle toward the global mean velocity. That term is an explicit alignment mechanism and can cause stream merging. This tests coupling-induced merging, not a neutral derivation of the intended inner/outer geometry. Stream labels are fixed and initial directions are prescribed. Spontaneous formation of four streams is not tested.

## Conclusion
The current implementation does not establish a stable four-stream corridor. A more faithful model must encode four distinct flux channels (two inner, two outer) and couple them locally at interfaces rather than through one global mean velocity.

## Next experiment
Implement a spatial flow-field model with four distinct flux channels, locally conserved flux, and interface exchange. Test whether the channels form a closed, persistent corridor under perturbations and changing boundary conditions.
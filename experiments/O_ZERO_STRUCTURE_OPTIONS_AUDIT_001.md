# Ω-0 Structure-Generated Options Audit 001

**Status:** Exploratory computational audit; not confirmatory  
**Date:** 2026-12-03  
**Trials:** 1,000 paired seeds per arm  
**Runner:** `experiments/o_zero_structure_options_audit_001.py`  
**Core changes:** None

## Question

Can a change in macro-structure create admissible joint options that were unavailable under the same final part-states but the initial structure? Does state-aligned adaptive rewiring create more such options than a matched random rewiring control?

## Finite model

- 8 parts, each with a binary state.
- Initial macro-structure is a ring.
- A micro-transition copies the state of a differently labelled neighbor.
- In the adaptive arm, after a part transition, the mover may connect to a previously unconnected part with the same current state.
- In the random arm, the same number of edges as in the adaptive arm for that seed is added, but endpoints are selected without state alignment.
- In the frozen arm, no structural edges are added.
- Each structural edge enables a joint option token at both endpoints, derived from the endpoint states.

To isolate the structural contribution, compare the options under the final part-states and final graph against the options under those **same final part-states** and the initial graph. This removes option changes caused only by micro-state changes.

At the observation snapshot, current activity is defined as zero (no transition is executing). Micro-transitions did occur during the trajectory.

## Results

| Metric | Adaptive | Random matched | Frozen |
|---|---:|---:|---:|
| Mean structure-only new options | 1.606 | 1.628 | 0.000 |
| Mean added edges | 7.377 | 7.377 | 0.000 |
| Mean final potential count | 11.562 | 11.144 | 9.516 |
| Final activity zero in all trials | Yes | Yes | Yes |

Paired adaptive-minus-random difference in structure-only new options:
- Mean: -0.022
- Adaptive better: 272 seeds
- Tie: 423 seeds
- Random better: 305 seeds

## Interpretation

1. Structural additions created new joint option tokens relative to the same final part-states on the initial graph.
2. The frozen control created no structure-only new options by this definition.
3. State-aligned adaptive rewiring did **not** outperform the matched random rewiring control on the primary structural-novelty metric.
4. The slightly higher final potential count in the adaptive arm is descriptive and does not establish an adaptive advantage.
5. The result supports the limited statement that adding relations can expand the model's admissible joint-option set. It does not show that a system autonomously discovers a superior organization, nor that feedback is generally beneficial.

## Limitations

- The transition and option-generation rules are deliberately minimal and hand-specified.
- The option token is a model-defined combinatorial affordance, not a physical energy, force, or real-world capability.
- The adaptive rule is one particular state-alignment rule; other rules may behave differently.
- This is exploratory. No preregistered inferential test or broad parameter sweep was performed.
- A zero-activity observation snapshot does not mean the system had zero activity throughout its history.

## Decision

Retain as a bounded Ω-0 result:

**A changed relation structure can create new admissible joint options in a finite model, but this test found no advantage of the chosen adaptive feedback rule over matched random structural change.**

Next test should vary the structural update rule and option semantics under preregistered controls, while preserving the distinction between current activity, admissible options, and stored capacity.

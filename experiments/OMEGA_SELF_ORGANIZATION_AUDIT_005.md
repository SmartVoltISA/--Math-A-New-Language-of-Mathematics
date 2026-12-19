# Ω-Math — Self-Organization Audit 005

**Date:** 2026-12-19  
**Status:** PASS — 20-seed simulation and negative control executed  
**Scope:** synthetic finite network experiment; not a physical or universal claim.

## Question

Can a network form detectable structural classes through local adaptation when semantic role labels are absent?

## Experimental design

- 60 nodes; each node carries a 16-bit binary activity signature.
- Two latent activity families are used in the positive condition. Their prototypes are complementary bit patterns; each bit is independently flipped with probability 0.18.
- The rewiring algorithm is not given the hidden family labels.
- Initial topology is an Erdős–Rényi random graph with edge probability 0.12.
- At each of 2,500 attempted rewiring steps, the algorithm samples an existing edge and a missing edge. It replaces the existing edge only when the candidate has higher cosine similarity between endpoint activity signatures. Candidate selection is biased toward the top 5% similarity values.
- A random-rewiring control receives the same initial graph and number of attempted steps, but chooses a missing edge uniformly.
- A negative control assigns independent random 16-bit signatures, unrelated to the hidden evaluation groups.
- Final topology is partitioned by spectral modularity bisection. Hidden labels are used only to score the inferred partition, allowing the two community names to swap.
- A 10% edge-deletion perturbation is applied, followed by 1,250 further adaptive rewiring attempts to measure recovery.
- 20 independent seeds are used per condition.

## What the algorithm knows

It sees only:
1. the current adjacency matrix;
2. each node's 16-bit activity signature;
3. pairwise cosine similarity derived from those signatures.

It does **not** receive entity/relation labels or hidden group labels. Hidden labels exist only in the evaluation harness.

## Executed results

Mean values over 20 seeds:

| Metric | Structured signal | No-group-signal control |
|---|---:|---:|
| Initial spectral partition accuracy | 0.550 | 0.550 |
| Adaptive final accuracy | **0.959** | 0.546 |
| Random-rewire final accuracy | 0.534 | 0.534 |
| Initial hidden-group modularity | -0.0088 | -0.0088 |
| Adaptive hidden-group modularity | **0.4775** | -0.0134 |
| Random-rewire hidden-group modularity | -0.0082 | -0.0082 |
| Initial within-group edge fraction | 0.493 | 0.493 |
| Adaptive within-group edge fraction | **1.000** | 0.492 |
| Accuracy after 10% edge deletion | 0.951 | 0.536 |
| Accuracy after further adaptation | 0.937 | 0.550 |

The mean initial and final edge counts are both 212.6; edge count is conserved in each run.

## Acceptance checks

All five programmed checks passed:
- adaptive partition accuracy exceeds initial accuracy by more than 0.15;
- adaptive accuracy exceeds random rewiring by more than 0.15;
- the independent-signature control does not show a comparable gain;
- edge count is conserved;
- damage and recovery metrics are produced.

## Interpretation

**Positive result:** local similarity-guided rewiring converts correlated binary activity signatures into a network whose communities can be recovered by spectral partitioning. The control shows that random rewiring alone does not explain the effect. The 10% deletion test shows that the partition remains detectable after this perturbation.

**Important limitation:** the network did not invent the activity regularity. The correlated bit patterns were present in the input. The experiment demonstrates structural self-organization from a signal, not emergence from information-free bits. It also does not establish semantic roles such as “entity” and “relation”.

The recovery value (0.937) is slightly below the pre-damage value (0.959); therefore, we can claim resilience of the partition under this perturbation, not full restoration.

## Decision

Register the following limited mechanism as experimentally supported in this synthetic setup:

`binary activity → local similarity → adaptive edge rewiring → detectable communities`

Do not promote it to a universal Ω law. The next test must remove externally supplied correlated signatures and investigate whether internal dynamics can generate useful correlation, with a matched null control.

## Reproduction

```bash
python experiments/omega_self_organization_audit_005.py
```

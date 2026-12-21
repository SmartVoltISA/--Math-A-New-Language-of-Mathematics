# Ω-038 — Adaptive Scale Discovery Under Sparse, Noisy, and Non-Partitioned Structure

**Status:** exploratory synthetic benchmark; confirmatory evidence not established.  
**Date:** 2026-12-21  
**Series:** Ω-034 → Ω-035 → Ω-036 → Ω-037 → Ω-038

## Question
Does adaptive memory assembly remain useful when observation coverage and noise vary, and when latent organization is disjoint, hierarchical, or overlapping?

## Protocol
- 15 nodes; 105 possible undirected binary edges; two stored episodes A and B.
- 3 topology generators: disjoint groups; nested hierarchical groups (small groups inside larger groups); overlapping groups.
- 4 target regimes: whole-episode, module-wise, edge-wise, and mixed.
- Coverage: 10%, 20%, 35%, 50%, 70%; noise: 2%, 10%.
- 20 deterministic seeds per cell; 120 cells; 2,400 executions.
- Same observed edges are divided into training (75%) and validation (25%); unobserved edges are held out for test.
- Compared whole-episode selection, endpoint-local source selection, inferred-cluster source selection, and validation-based adaptive selection.
- The clustering heuristic receives only A/B disagreement signatures; it receives no planted partition or target regime.
- Partition F1 is scored only after inference against generator-defined membership. For overlap, a pair is considered related if it shares at least one planted group.

## Aggregate results
Mean test edge accuracy across all coverages and both noise levels:

| Topology / target | Whole | Local | Cluster | Adaptive |
|---|---:|---:|---:|---:|
| Disjoint / whole | 93.48% | 90.57% | 91.35% | 93.46% |
| Disjoint / module | 80.70% | 81.84% | 80.94% | 81.40% |
| Disjoint / edge | 79.00% | 78.94% | 79.70% | 79.09% |
| Disjoint / mixed | 79.36% | 80.27% | 79.57% | 80.05% |
| Hierarchical / whole | 94.14% | 92.51% | 93.04% | 94.10% |
| Hierarchical / module | 79.99% | 76.97% | 79.99% | 80.13% |
| Hierarchical / edge | 67.89% | 67.40% | 68.00% | 67.79% |
| Hierarchical / mixed | 75.63% | 73.74% | 75.65% | 76.41% |
| Overlap / whole | 93.50% | 90.63% | 91.22% | 93.44% |
| Overlap / module | 80.10% | 81.10% | 80.95% | 81.88% |
| Overlap / edge | 73.39% | 73.77% | 73.69% | 73.83% |
| Overlap / mixed | 77.19% | 78.25% | 77.27% | 77.99% |

## Coverage/noise trend
Mean adaptive test accuracy pooled across topology and target regime:

| Coverage | 2% noise | 10% noise |
|---:|---:|---:|
| 10% | 83.29% | 77.30% |
| 20% | 83.96% | 78.50% |
| 35% | 84.50% | 78.49% |
| 50% | 85.30% | 79.47% |
| 70% | 85.59% | 79.91% |

## Findings
1. More observations generally improve adaptive accuracy, but gains flatten at high coverage.
2. Increasing noise from 2% to 10% lowers accuracy by roughly 5–7 percentage points in these generators.
3. Whole-episode retrieval remains strongest when the target is globally coherent.
4. Local assembly is often competitive or better for module and mixed targets, but adaptive selection does not consistently identify the best fixed method.
5. Hierarchical targets are substantially harder in edge-wise and mixed regimes.
6. The inferred partition remains weak: mean pairwise F1 ranges from about 0.46 to 0.54 across topology families. The clustering heuristic does not reliably recover the planted organization.
7. Adaptive selection's modest gains are not proof of a general scale-discovery mechanism.

## Limitations and audit notes
- Only 20 seeds per cell: this is a screening experiment, not a high-powered confirmatory study.
- The generator's latent groups influence the construction of A/B and target graphs; this is a deliberately synthetic task.
- The hierarchical generator includes nested levels; the overlap generator includes intersecting groups.
- The fixed k=3 clustering heuristic is intentionally simple and is not an optimized community-detection method.
- The same validation sample both selects a method and estimates its choice; the untouched test edges are used only for final accuracy.
- There is no prospective preregistration. The code and report are being recorded after the exploratory run.
- Accuracy is not a complete metric: calibration, graph edit distance, topology preservation, and confidence intervals remain to be added.

## Decision
**Ω-038: PARTIAL / NOT PROVEN.** The experiment confirms that coverage and noise materially affect memory assembly, and that the best strategy depends on target organization. It does not demonstrate reliable automatic recovery of nested or overlapping scales.

## Next step
Ω-039 should compare stronger partition-free methods (e.g. penalized model selection over candidate partitions and a non-partition baseline), use at least 200–500 seeds per cell, add confidence intervals and calibration, and preregister the confirmatory protocol before execution.

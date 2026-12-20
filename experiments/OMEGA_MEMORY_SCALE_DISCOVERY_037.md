# Ω-037 — Adaptive Scale Discovery for Memory Assembly

**Status:** exploratory synthetic result; not a physical or biological claim.  
**Date:** 2026-12-20  
**Repository series:** Ω-034 → Ω-035 → Ω-036 → Ω-037

## Research question
Can a memory system select the appropriate assembly scale from evidence, without receiving the true target regime or the true module partition?

## Hypotheses
- H1: whole-episode retrieval should perform best when the target is globally coherent.
- H2: local edge assembly should help when target edges are selected independently from stored episodes.
- H3: inferred-cluster assembly may help when the target is coherent at a hidden module scale.
- H4: validation-based scale selection should avoid a large penalty when the target regime changes.
- H0: adaptive selection does not outperform the best fixed strategy on held-out test edges.

## Model and protocol
- 12 nodes; 66 undirected candidate edges.
- Two stored episodes A and B.
- Three planted four-node modules are used **only by the synthetic generator and evaluator**. The reconstruction algorithm is not given the partition.
- Four hidden target regimes: whole-episode, module-wise, edge-wise, and mixed.
- 2% edge-noise; 35% of edges observed.
- Observed edges split into training and validation subsets (75/25). Remaining edges are held out for final test.
- Candidate methods: prevalence baseline, whole-episode retrieval, local-context edge assembly, inferred-cluster assembly, and validation-selected adaptive method.
- Cluster inference uses A/B disagreement signatures and deterministic clustering over k=2..5. No target labels or planted module labels enter inference.
- 400 deterministic seeds per regime; 1,600 total runs.
- Negative control: shuffle B's edge values, preserving its edge count while destroying edge-to-edge alignment.

## Results
See `omega_memory_scale_discovery_037_results.json` for full values.

| Target regime | Whole | Local edge | Inferred cluster | Adaptive |
|---|---:|---:|---:|---:|
| Whole | 98.06% | 96.16% | 95.68% | 98.06% |
| Module | 81.09% | 82.03% | 81.31% | 81.61% |
| Edge | 79.27% | 79.25% | 79.44% | 79.47% |
| Mixed | 81.24% | 84.47% | 82.33% | 82.70% |

Adaptive strategy selection counts (out of 400):
- Whole regime: whole 400.
- Module regime: whole 296, edge 79, inferred cluster 25.
- Edge regime: whole 301, edge 76, inferred cluster 23.
- Mixed regime: whole 278, edge 100, inferred cluster 22.

Mean pairwise F1 for recovery of planted module membership: **0.44031**.

## Interpretation
1. Whole-episode retrieval is strong when the target is globally coherent.
2. Local-context edge assembly gives the best mean edge accuracy in the mixed regime, but the adaptive selector does not reliably choose it.
3. Inferred clusters do not recover the planted modules reliably (mean pairwise F1 0.44) and do not show a robust advantage in the module regime.
4. The selector is conservative: it chooses whole-episode retrieval in most runs. Validation on sparse observations may be insufficient to identify the correct scale.
5. The shuffled-memory control generally lowers test accuracy and worsens log loss, supporting a contribution from edge alignment in stored memory. It does not establish a general memory mechanism.

## Important limitations
- This is a synthetic graph benchmark with a deliberately constructed A/B memory structure.
- The hidden module generator uses a fixed partition; real structures may have overlapping, hierarchical, or changing boundaries.
- Only one observation coverage (35%) and one noise level (2%) were tested.
- The cluster inference heuristic is simple and may be underpowered; its poor F1 is a real negative result, not something to conceal.
- Adaptive selection is evaluated on a validation subset drawn from observed edges; distribution shift between observed and unobserved edges remains possible.
- The formal report is being committed after exploratory implementation and runs. Therefore this is **not a strict prospective preregistration**. The final deterministic run was repeated and produced byte-identical output.
- Log loss penalizes highly confident wrong predictions; accuracy and log loss should be read together.

## Decision
**Ω-037: PARTIAL / NOT PROVEN.** Evidence supports context-sensitive choice among whole and local assembly strategies in this synthetic setting. Automatic discovery of the correct structural scale is not demonstrated.

## Next experiment
Ω-038 should vary coverage (10%, 20%, 35%, 50%, 70%), noise, and module topology; compare the current heuristic with a stronger partition-free model-selection method; include overlapping/hierarchical modules; and preregister the final protocol before the confirmatory run.

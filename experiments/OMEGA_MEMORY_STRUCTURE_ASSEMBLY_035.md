# Ω-035 — Memory as a Structure Assembler

**Status:** exploratory synthetic experiment; reproducible script committed.  
**Question:** Can a system reconstruct a new graph by selecting local fragments from multiple stored graph episodes, and can it resist a misleading context cue that resembles an old episode?

## Preregistered hypotheses

- **H1 — compositional retrieval:** edge-local matching against stored episodes can reconstruct a hybrid graph better than an observation-only baseline.
- **H2 — false-cue resistance:** when the context cue resembles episode A but the actual graph is B, local evidence can outperform whole-episode retrieval.
- **H3 — memory dependence:** destroying the placement of edges in a stored episode should reduce compositional performance.
- **H0:** stored episodic structure provides no useful improvement over the observation-only baseline.

## Synthetic setup

- 10 nodes; 45 possible undirected binary edges.
- Two stored graph episodes, A and B, independently generated with edge probability 0.28.
- Four target conditions:
  - `A`: exact return of episode A.
  - `B`: exact return of episode B.
  - `H`: edgewise hybrid; each possible edge is selected from A or B with probability 0.5.
  - `falseA_for_B`: true target is B, but the external context cue is deliberately A-like.
- The observer receives a random subset of target edges, with 2% observation-label noise.
- Each condition uses 200 deterministic seeds. Observation coverage is 10%, 28%, or 50%.
- No target regime label is passed to any retrieval algorithm.

## Compared methods

1. **Baseline:** uses observed edges and fills unknown edges with the empirical majority of observed values.
2. **Whole-episode retrieval:** selects A or B using cosine similarity of the external context cue, then overwrites retrieved edges with direct observations.
3. **Composition:** for each unknown edge, compares A and B against observed edges incident to either endpoint; selects the locally better-matching episode's value.
4. **Gated composition:** applies the same local selection only with at least two local observations, at least 0.65 agreement, and a non-tied choice; otherwise uses the observation-derived prior.

The gate is a conservative heuristic, not a learned confidence model.

## Results

Mean edge accuracy across 200 seeds:

| Observation coverage | Target | Baseline | Whole episode | Composition | Gated |
|---:|---|---:|---:|---:|---:|
| 10% | A | 61.34% | 99.87% | 80.29% | 73.67% |
| 10% | B | 59.43% | 99.87% | 79.41% | 72.57% |
| 10% | Hybrid H | 60.49% | 80.84% | 70.34% | 66.69% |
| 10% | False cue → B | 59.43% | 62.68% | 79.41% | 72.57% |
| 28% | A | 77.29% | 99.47% | 96.43% | 96.31% |
| 28% | B | 78.40% | 99.47% | 96.41% | 96.27% |
| 28% | Hybrid H | 76.56% | 84.69% | 83.00% | 82.79% |
| 28% | False cue → B | 78.40% | 70.22% | 96.41% | 96.27% |
| 50% | A | 83.92% | 99.11% | 98.59% | 98.59% |
| 50% | B | 83.83% | 99.11% | 98.60% | 98.60% |
| 50% | Hybrid H | 84.03% | 88.30% | 87.31% | 87.22% |
| 50% | False cue → B | 83.83% | 78.04% | 98.60% | 98.60% |

### Negative control: shuffled stored episode

At 28% observation coverage, the edge positions in stored episode B were randomly permuted while preserving its edge count.

| Target | Baseline | Whole episode | Composition | Gated |
|---|---:|---:|---:|---:|
| Hybrid H | 77.24% | 84.59% | 81.21% | 80.86% |
| False cue → B | 78.02% | 70.78% | 73.27% | 74.60% |

For the false-cue B condition, composition falls from 96.41% with intact stored structure to 73.27% with shuffled B memory. This is evidence that the improvement depends on stored edge organization, not only on graph density or the number of stored edges.

## Interpretation

1. **H2 supported in this simulator.** Under a misleading A-like cue, whole-episode retrieval is pulled toward A. At 28% observations, edge-local composition reaches 96.41% on true B, versus 70.22% for whole-episode retrieval and 78.40% for baseline.
2. **H1 only partly supported.** On the hybrid target, composition beats baseline at all three observation coverages, but it does not beat whole-episode retrieval. At 28%, composition is 83.00% versus 84.69% for whole retrieval. This experiment therefore does not establish robust novel-structure assembly.
3. **The gate is not a universal improvement.** It often reduces accuracy, especially at 10% coverage, because it abstains too often and falls back to a weak global prior.
4. **H3 supported by the negative control.** Shuffling stored B structure substantially degrades composition on the false-cue task.

## Limitations

- This is a small synthetic binary graph world, not a model of biological or human memory.
- Only two stored episodes and one simple local-neighborhood matching rule are used.
- The context cue is deliberately constructed; it is not learned from raw experience.
- The hybrid is generated edge by edge, so it is a controlled recombination, not a naturally emergent structure.
- Edge accuracy can hide topology-level errors. Future tests should include connected components, path preservation, graph edit distance, and uncertainty calibration.
- At 10% coverage, local evidence is sparse and the gate performs poorly.
- Results do not show that memory creates structure from nothing; it recombines information already present in stored episodes and observations.

## Decision

**Ω-035 is a partial positive, not a general proof.**

The strongest finding is not “memory can assemble any new structure.” It is narrower:

> When an old context cue is misleading, local relational evidence can select fragments from stored structures more reliably than retrieving one whole episode.

The hybrid task remains unresolved: composition helps over baseline but is not yet better than whole-episode retrieval. The next experiment should test whether a more principled fragment-selection mechanism can improve hybrid reconstruction without being given the target regime or hidden labels.

## Reproduction

Run:

```bash
python experiments/omega_memory_structure_assembly_035.py
```

The script prints the full result object as JSON. Uses NumPy.

# Ω-036 — Compatibility-Constrained Memory Assembly

**Status:** exploratory synthetic experiment; code and report committed and read back.  
**Question:** Does selecting one compatible stored pattern per structural module improve reconstruction compared with selecting a stored pattern independently for each unknown edge?

## Preregistered hypotheses

- **H1:** module-level compatibility improves reconstruction when the target is assembled from whole modules of stored episodes.
- **H2:** module-level selection is less vulnerable than whole-episode retrieval to a misleading global context cue.
- **H3:** the advantage depends on sufficient observations inside each module.
- **H0:** compatibility constraints do not improve reconstruction over the Ω-035-style local edge selector.

## Setup

- 12 nodes, divided into 3 modules of 4 nodes.
- Each module has 6 variable undirected binary edges; 18 variable edges total.
- Two stored templates A and B are independently generated.
- Five target conditions:
  - `allA`: all modules copied from A.
  - `allB`: all modules copied from B.
  - `module_hybrid`: modules are [A, B, A].
  - `falseA`: target is B, but whole-episode retrieval receives an A-like cue.
  - `edge_hybrid`: each edge independently selected from A or B.
- Observations cover 15%, 30%, or 50% of variable edges and contain 2% label noise.
- 500 deterministic seeds per condition.

**Important structural prior:** the three-module partition is supplied to the methods. The experiment does not test whether a system can discover module boundaries from raw observations.

## Methods

1. **Baseline:** observed edges plus empirical-majority fill for unknown edges.
2. **Whole episode:** select A or B from the context cue, then overwrite with observed edges.
3. **Edgewise local:** for each unknown edge, choose A or B according to agreement with observed edges incident to either endpoint.
4. **Compatibility-constrained:** within each known module, select one template using all observed edges in that module. Require at least two observations and a non-tied score; otherwise fall back to the observed-data majority.

No method receives the hidden target condition label.

## Results

Mean edge accuracy over 500 seeds:

| Coverage | Target | Baseline | Whole | Edgewise | Compatibility |
|---:|---|---:|---:|---:|---:|
| 15% | A | 58.47% | 99.76% | 71.24% | 64.21% |
| 15% | B | 57.78% | 99.76% | 71.21% | 63.46% |
| 15% | Module hybrid | 58.07% | 85.99% | 71.34% | 63.99% |
| 15% | False A cue → B | 57.78% | 58.09% | 71.21% | 63.46% |
| 15% | Edge hybrid | 58.43% | 79.24% | 64.34% | 61.08% |
| 30% | A | 63.32% | 99.34% | 80.33% | 76.39% |
| 30% | B | 63.96% | 99.34% | 80.61% | 76.61% |
| 30% | Module hybrid | 63.51% | 87.13% | 80.66% | 76.56% |
| 30% | False A cue → B | 63.96% | 63.28% | 80.61% | 76.61% |
| 30% | Edge hybrid | 63.83% | 81.38% | 71.79% | 69.43% |
| 50% | A | 74.50% | 98.79% | 91.69% | 92.68% |
| 50% | B | 74.48% | 98.79% | 91.56% | 92.40% |
| 50% | Module hybrid | 73.97% | 90.31% | 91.80% | 92.70% |
| 50% | False A cue → B | 74.48% | 73.84% | 91.56% | 92.40% |
| 50% | Edge hybrid | 74.59% | 86.71% | 81.88% | 81.67% |

## Interpretation

1. **H1 is conditional, not generally supported.** On the module-hybrid target, compatibility is worse than edgewise local selection at 15% and 30% coverage. At 50%, compatibility reaches 92.70% versus 91.80% for edgewise selection.
2. **H2 is not supported as a general claim.** Under a false A-like cue for true B, edgewise local selection outperforms module compatibility at every coverage: 71.21% vs 63.46%, 80.61% vs 76.61%, and 91.56% vs 92.40% (compatibility narrowly wins only at 50%). Both are much less misled than whole-episode retrieval.
3. **H3 receives preliminary support.** The compatibility method's relative performance improves as observation coverage increases; at low coverage, many modules lack enough observations to select a template.
4. **The method's advantage is specific to coherent module-level recombination.** When the target is an edgewise random mixture, module-level compatibility has no advantage over edgewise selection.

## Decision

**Ω-036 is a qualified negative result.**

A global consistency constraint is not automatically better. It can suppress noisy edge-by-edge switching, but it also makes the system commit to a whole module when evidence is sparse or the true target is mixed within that module.

The current experiment supports a more precise design principle:

> Compatibility should constrain assembly only at the scale where the evidence supports a coherent unit. The system must be able to abstain from committing to a module when local evidence is insufficient.

## Limitations

- The graph world is synthetic and binary.
- Module boundaries are supplied, not discovered.
- Templates A and B are the only remembered episodes.
- The compatibility rule is a simple score comparison, not a general constraint solver.
- Edge accuracy does not fully measure topology or semantic coherence.
- The fallback majority is intentionally simple and can be weak under sparse observations.
- The experiment does not establish a physical or biological law of memory.

## Next experiment: Ω-037

Test whether the system can infer the appropriate assembly scale rather than being told the module partition. Compare edge-, module-, and whole-structure constraints while varying the true scale of coherence. Require held-out validation and a shuffled-structure negative control.

## Reproduction

```bash
python experiments/omega_memory_compatibility_assembly_036.py
```

Requires NumPy.

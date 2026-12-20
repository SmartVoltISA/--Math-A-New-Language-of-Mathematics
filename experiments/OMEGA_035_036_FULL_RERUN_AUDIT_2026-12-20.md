# Ω-035 / Ω-036 — Full Re-run Audit

**Date:** 2026-12-20  
**Scope:** Full deterministic condition grids for the two memory-assembly experiments, including all reported observation-coverage levels and Ω-035's shuffled-memory negative control. This is not a rerun of Ω-001–Ω-034.

## Repository source audit

The following source files were fetched from the default branch before execution:

- `experiments/omega_memory_structure_assembly_035.py` — blob `0378f7192ba43c1d63a62cf5c437fc7d1d6f9dc8`
- `experiments/omega_memory_compatibility_assembly_036.py` — blob `d46f40c1770d8bcbe17a7cca7291a3fbe12b878d`

**Runner-name collision discovered:** `run_omega_035.py` and `run_omega_036.py` are not launchers for these memory experiments. They contain separate cylindrical-flow / kinetic-balance numerical experiments. The memory experiments' actual source files are the two `omega_memory_...` scripts above. Do not use the generic runner names to reproduce the memory results.

The source logic was independently re-executed in an isolated Python environment using the retrieved code as the reference. No GitHub Actions workflow was used.

## Ω-035 full grid

- 10 nodes; 45 undirected candidate edges.
- 2 stored graph episodes; edge probability 0.28.
- Observation noise 2%.
- 200 seeds per scenario/coverage.
- Coverage: 10%, 28%, 50%.
- Scenarios: A, B, edgewise hybrid H, misleading A-like cue with true B.
- Negative control: shuffled stored B structure at 28% coverage for H and false-cue B.

This is 12 primary condition cells × 200 seeds + 2 negative-control cells × 200 seeds = **2,800 trials**.

### Re-run results (mean edge accuracy)

| Coverage | Scenario | Baseline | Whole | Composition | Gated |
|---:|---|---:|---:|---:|---:|
| 10% | A | 61.34% | 99.87% | 80.29% | 73.67% |
| 10% | B | 59.43% | 99.87% | 79.41% | 72.57% |
| 10% | Hybrid | 60.49% | 80.84% | 70.34% | 66.69% |
| 10% | False A cue → B | 59.43% | 62.68% | 79.41% | 72.57% |
| 28% | A | 77.29% | 99.47% | 96.43% | 96.31% |
| 28% | B | 78.40% | 99.47% | 96.41% | 96.27% |
| 28% | Hybrid | 76.56% | 84.69% | 83.00% | 82.79% |
| 28% | False A cue → B | 78.40% | 70.22% | 96.41% | 96.27% |
| 50% | A | 83.92% | 99.11% | 98.59% | 98.59% |
| 50% | B | 83.83% | 99.11% | 98.60% | 98.60% |
| 50% | Hybrid | 84.03% | 88.30% | 87.31% | 87.22% |
| 50% | False A cue → B | 83.83% | 78.04% | 98.60% | 98.60% |

Negative control, 28% coverage:

| Scenario | Baseline | Whole | Composition | Gated |
|---|---:|---:|---:|---:|
| Hybrid, shuffled B | 77.24% | 84.59% | 81.21% | 80.86% |
| False A cue → B, shuffled B | 78.02% | 70.78% | 73.27% | 74.60% |

**Ω-035 decision:** reproduced. Local composition resists the misleading global cue in the synthetic false-cue condition. It does not outperform whole-episode retrieval on the edgewise hybrid. The shuffled-memory control reduces composition accuracy on false-cue B from 96.41% to 73.27%. This is a synthetic result, not a general law of memory.

## Ω-036 full grid

- 12 nodes; 3 modules of 4 nodes.
- 18 variable undirected within-module edges.
- Two stored templates.
- Observation noise 2%.
- 500 seeds per scenario/coverage.
- Coverage: 15%, 30%, 50%.
- Scenarios: all A, all B, module hybrid, false A cue with true B, edgewise hybrid.

This is 15 condition cells × 500 seeds = **7,500 trials**.

### Re-run results (mean edge accuracy)

| Coverage | Scenario | Baseline | Whole | Edgewise | Compatibility |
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

**Important limitation:** the 3-module partition is supplied to the algorithm. This is not a test of discovering module boundaries. The compatibility method is worse than edgewise selection at low and medium coverage; it narrowly wins on module hybrid at 50% coverage.

## Combined conclusion

**10,300 deterministic trials** were executed across Ω-035 and Ω-036. The rerun values match the repository reports to the displayed precision.

The evidence supports a conditional rule:

- Local edge selection is more robust when observations are sparse or the target is mixed at edge level.
- Module-level compatibility can help when enough observations support a coherent module.
- The appropriate assembly scale must not be hard-coded in the next experiment.

No result here demonstrates biological memory, physical law, or autonomous discovery of structural levels. Ω-037 should test scale selection without giving the module partition to the algorithm, and should include shuffled-memory, shuffled-boundary, and null-structure controls.

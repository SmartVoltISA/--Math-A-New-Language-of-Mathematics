# Ω–PLEC TIME / POSSIBILITY 004 — Reversible Regime Retrieval

**Status:** Completed exploratory computational experiment; two independent executions byte-identical. Not a physical laboratory experiment.

## Question

Can a small library of previously observed transition-rule snapshots partially restore performance when a prior regime returns, without being told when the regime changes?

## Design

- 300 independent seeds, 24 binary nodes, 360 transitions per seed (108,000 transitions).
- Regimes: W0 (steps 0–99) → W1 (100–199) → W0 return (200–279) → novel W2 (280–359).
- Every predictor receives the same full node-state vector and external field.
- Adaptive edge weights use the same online update as TIME / POSSIBILITY 003.
- Retrieval model stores W0 plus adaptive-matrix snapshots every 40 transitions, retaining at most 8 matrices.
- At each prediction it scores stored matrices and the current adaptive matrix on the preceding 8 transitions using mean log loss, then selects the lowest-loss candidate. No regime labels are supplied.

## Results

Mean node-wise one-step classification error; 95% t intervals across 300 seed-level phase means:

| Phase | Fixed W0 | Plain edge adaptation | Snapshot-bank selector |
|---|---:|---:|---:|
| Baseline W0 | 14.253% [14.138, 14.367] | 14.583% [14.466, 14.701] | 14.578% [14.460, 14.696] |
| Changed W1 | 26.244% [26.035, 26.453] | 22.695% [22.523, 22.866] | 22.695% [22.523, 22.866] |
| Return W0 | 14.147% [14.023, 14.270] | 16.065% [15.923, 16.207] | **15.276% [15.140, 15.413]** |
| Novel W2 | 25.347% [25.079, 25.615] | 21.973% [21.747, 22.200] | 21.971% [21.745, 22.198] |

Paired differences:

- Return phase: bank selector improves on plain adaptation by **0.788 pp**, 95% CI [+0.729, +0.847].
- Return phase: bank selector remains worse than fixed W0 by **1.130 pp**, 95% CI [1.069, 1.190] additional error.
- Changed and novel phases: bank selector is effectively identical to plain adaptation.
- The selector chose a stored model in 34.78% of return-phase steps, compared with 2.01% in the changed phase and 2.60% in the novel phase.

## Interpretation

The snapshot bank partially reduces the damage caused by online adaptation when the original W0 regime returns. It does not fully restore fixed-W0 performance. The selector does not meaningfully improve tracking of changed or novel regimes over plain edge adaptation.

This is a useful partial result: a rudimentary regime library helps but is insufficient. Better change detection, evidence accumulation, or reversible plasticity may be needed. The result does not show that PLEC is a new physical mechanism.

## Limitations

- Synthetic network, not measured physical data.
- Model bank increases memory capacity; memory and compute budgets are not matched to plain adaptation.
- Candidate selection uses the preceding 8 transitions; this introduces finite detection delay and can be noisy.
- Snapshots are saved every 40 transitions, a fixed engineering choice rather than an optimized or preregistered setting.
- Full node states are observed; partial-observation performance is unknown.
- The transition matrices and regime schedule are generated synthetically.

## Conclusion

A small history-derived model bank improves return recovery relative to plain adaptation, but does not restore the original model's accuracy. This supports separating fast adaptation from retrieval/reversibility. It does not establish PLEC as a physical law or unique explanation.

Next test: explicit change-point detection and reversible dual-timescale rules under matched memory/compute budgets, including abrupt and gradual changes and partial observations.

## Reproducibility

Runner: \`omega_plec_time_possibility_004.py\`  
Summary: \`omega_plec_time_possibility_004_summary.json\`

Two independent executions produced byte-identical outputs.

- Raw CSV SHA-256: \`5e5eac303ae53c0fedf69e4c89124171ee594816d55c779655a5954f4c8eaead\`
- Summary JSON SHA-256: \`24837597ce8460d4623161d703ea0a9f29f82d6a9b032f6eb898fd37b7f15157\`

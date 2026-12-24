# Ω–PLEC TIME / POSSIBILITY 003 — Protocol and Implementation Notes

**Protocol status:** Frozen implementation description after exploratory tuning; not preregistered.  
**Question:** Can adaptive relational transition weights improve prediction when a system's transition rule changes, and can they restore performance when a previous rule returns?

## Design

- 24 binary nodes, q_i ∈ {-1,+1}.
- 360 transitions per seed.
- 300 independent seeds (84000–84299).
- External field sampled from {-1,-0.5,0,0.5,1}.
- Stochastic transition probability:
  sigmoid((bias_i + 0.85*h + (W*q)_i)/0.22).
- Four phases: W0 for steps 0–99; W1 for 100–199; W0 for 200–279; W2 for 280–359.
- W0, W1, W2 are independently generated sparse directed signed matrices with four nonzero incoming weights per node and phase-specific scales 0.75, 1.0, 0.9.

## Models

1. Fixed full-state predictor: uses W0 throughout.
2. Global adaptive predictor: learns one scalar multiplier of W0.
3. Relational adaptive predictor: updates edge-specific W by online logistic gradient descent, with L2 shrinkage toward W0.
4. True-rule oracle: uses the actual W for each phase; reference only.

All models receive identical complete node-state vectors, external field, and one-step outcome feedback. Prediction is scored before update.

## Frozen update constants

- Edge learning rate: 0.001.
- Edge shrinkage coefficient: 0.08.
- Global learning rate: 0.003.
- Global shrinkage coefficient: 0.05.
- Logistic noise scale: 0.22.

## Primary metric

Mean node-wise one-step classification error, first averaged within each seed and phase, then summarized across seeds with 95% t confidence intervals.

## Interpretation boundaries

This experiment tests one synthetic adaptive-relational mechanism. It does not test a universal physical law and does not uniquely identify PLEC. Parameter counts and compute budgets of global and edge adaptation differ. Future comparisons must match capacity and compute, include partial observation, and test reversible retrieval separately from online plasticity.

## Reproducibility

Run:
python omega_plec_time_possibility_003.py

Dependencies: numpy, pandas, scipy.

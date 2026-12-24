# Ω–PLEC TIME / POSSIBILITY 004 — Protocol

**Status:** Exploratory protocol record, not preregistered.

## Hypothesis

A bank of previously observed transition-rule snapshots, selected using recent predictive loss, will reduce the return penalty caused by online relational adaptation.

## System

- 24 binary nodes; 360 transitions; 300 seeds (97000–97299).
- Transition probability: sigmoid((bias_i + 0.85*h + (W*q)_i)/0.22).
- Regime sequence: W0 for 0–99, W1 for 100–199, W0 for 200–279, W2 for 280–359.
- Same complete state and field observations for all predictors.

## Compared predictors

1. Fixed W0.
2. Plain online edge adaptation.
3. Snapshot-bank selector: W0 plus adaptive snapshots every 40 steps, maximum bank size 8; candidate with lowest mean log loss on preceding 8 transitions selected for current prediction.

## Adaptive update

- Edge learning rate 0.001.
- L2 shrinkage toward W0: 0.08.
- Logistic scale: 0.22.

## Primary endpoint

Node-wise one-step classification error, averaged within seed and phase; report 95% t intervals across seeds and paired contrasts.

## Limits

The model bank has greater memory cost than plain adaptation. Selection window and snapshot cadence are fixed design choices. The system is synthetic, fully observed, and does not represent measured material physics. This experiment tests one candidate retrieval mechanism, not PLEC as a universal law.

## Reproducibility

Run \`python omega_plec_time_possibility_004.py\` with numpy, pandas and scipy.

# TIME / POSSIBILITY 005 — Protocol

**Status:** Executed computational simulation; 120 independent seeds. Synthetic network, not a physical laboratory experiment.

## Question
Does a selector over fast and slow adaptive relational models improve tracking and recovery when transition rules change and later return?

## System
- 24 binary nodes, 360 transitions per seed.
- 120 independent seeds (105000–105119), 43,200 transitions total.
- Directed sparse coupling matrices with four nonzero incoming relations per node.
- Regime schedule: W0 (0–99), W1 (100–199), W0 return (200–279), novel W2 (280–359).
- External field sampled from {-1, -0.5, 0, 0.5, 1}.
- Logistic stochastic transition probability.

## Models
1. Fixed baseline W0.
2. Single-timescale adaptive relational matrix, learning rate 0.001.
3. Fast adaptive matrix, learning rate 0.002.
4. Slow adaptive matrix, learning rate 0.0002.
5. Dual-timescale selector: selects baseline, fast, or slow candidate by lowest mean binary log loss over the preceding 12 transitions. Before 12 transitions, baseline is selected.

All candidates receive the same full node-state and field observations. The dual selector has greater model storage and selection computation; budgets are not matched.

## Primary endpoint
Node-wise one-step classification error, averaged by seed and phase. Report mean and 95% t interval across 120 seed-level phase means. Secondary: selector choice proportions and paired dual-selector minus single-adaptive error.

## Limitations
- Synthetic transition network with known controlled regime schedule in the simulator.
- The selector is not told the regime schedule, but the simulator uses abrupt changes.
- No partial-observation test or real material measurements.
- Model-bank storage and compute exceed single-model adaptation.
- Hyperparameters are fixed for this run but not independently preregistered.
- The result is evidence about this implementation only, not a PLEC-specific or universal physical law.

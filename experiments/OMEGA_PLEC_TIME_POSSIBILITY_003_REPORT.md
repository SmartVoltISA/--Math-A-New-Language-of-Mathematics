# Ω–PLEC TIME / POSSIBILITY 003 — Adaptive Transition-Rule Test

**Status:** Exploratory computational experiment; independent 300-seed batch completed. Not a physical laboratory experiment.  
**Model:** Synthetic stochastic binary network with changing directed couplings.

## Executive result

300 independent seeds; 24 binary nodes; 360 transitions per seed; 108,000 transitions total. Each seed follows four regimes:

- steps 0–99: baseline coupling matrix W0;
- 100–199: changed coupling matrix W1;
- 200–279: return to W0;
- 280–359: novel coupling matrix W2.

All predictors receive the same complete node-state vector and external field at each step.

Mean node-wise classification error (95% t interval across seed-level phase means):

| Phase | Fixed full-state W0 | Global scalar adaptation | Relational edge adaptation | True-rule oracle |
|---|---:|---:|---:|---:|
| Baseline W0 | 14.201% [14.087, 14.314] | 14.203% [14.090, 14.317] | 14.523% [14.411, 14.636] | 14.201% [14.087, 14.314] |
| Changed W1 | 26.221% [25.999, 26.444] | 25.885% [25.666, 26.104] | **22.709% [22.528, 22.890]** | 13.482% [13.385, 13.578] |
| Return W0 | **14.265% [14.132, 14.398]** | 14.303% [14.170, 14.437] | 16.159% [16.012, 16.307] | 14.265% [14.132, 14.398] |
| Novel W2 | 25.130% [24.878, 25.382] | 24.345% [24.098, 24.592] | **21.948% [21.729, 22.167]** | 25.130% [24.878, 25.382] |

Paired improvement of relational adaptation over fixed W0 (positive = lower error):

- Changed W1: +3.513 percentage points; 95% CI [+3.402, +3.623].
- Return W0: −1.894 pp; 95% CI [−1.970, −1.818].
- Novel W2: +3.182 pp; 95% CI [+3.069, +3.295].
- Baseline W0: −0.323 pp; 95% CI [−0.366, −0.279].

## Interpretation

1. Edge-specific adaptive transition weights improve prediction after a changed or novel coupling regime in this synthetic network.
2. The same adaptation damages performance when the system returns to the original regime. Learned weights do not automatically restore W0.
3. A one-parameter global rescaling gives smaller gains than edge-specific adaptation on changed and novel regimes.
4. The true-rule oracle confirms that the changed regime is learnable in principle, while showing the gap between online adaptation and knowing the actual current rule.

This is a mixed result. It supports the usefulness of adaptive relational weights in changed regimes, but exposes a memory/reversibility problem on return. It does not establish PLEC as a physical law or show superiority to established adaptive system-identification methods.

## Model

For node state vector q_t in {-1,+1}^24 and external scalar field h_t:

p(q_(t+1,i)=+1 | q_t,h_t) = sigmoid((b_i + 0.85 h_t + (W q_t)_i)/0.22).

The true W switches W0 → W1 → W0 → W2.

Compared predictors:

- Fixed full-state baseline: W0 held fixed.
- Global adaptation: one scalar s_t rescales W0.
- Relational adaptation: directed edge weights W_t updated online by logistic gradient descent with shrinkage toward W0.
- True-rule oracle: uses the actual current W for the phase; reference only, not a deployable learner.

All receive identical q_t, h_t, and q_(t+1) feedback. Prediction is scored before update.

## Validity limitations

- Synthetic network, not a measured magnetic material or other physical system.
- Relational model has many more adjustable parameters than the one-scalar global control. Parameter and compute budgets are not matched.
- Relational learner is initialized at W0 and regularized toward W0, giving it prior information about the baseline regime.
- Hyperparameters were chosen in an exploratory pilot and then frozen for this independent 300-seed batch. This is confirmatory only for the frozen implementation, not a preregistered test of the broad PLEC hypothesis.
- Complete node-state observations are available; partial observation remains untested.
- No explicit regime library, structural reset, or reversible plasticity mechanism was included.

## Main conclusion

The current candidate PLEC-like mechanism — adaptive relational transition weights — can help track changed and novel transition rules, but does not reliably recognize or restore a previously encountered rule. Adaptation and reversible memory must be separated.

Next test: compare (a) plain online edge adaptation, (b) explicit regime-state memory with validated retrieval, (c) reversible/dual-timescale edge adaptation, and (d) fixed full-state dynamics. Match parameter count and compute budget, hold out seeds, and evaluate change detection, return recovery, and novel-regime transfer.

## Reproducibility

Runner: \`omega_plec_time_possibility_003.py\`  
Summary: \`omega_plec_time_possibility_003_summary.json\`

Full raw local output is 8.6 MB and is retained outside this repository because it exceeds the connector's simple contents-upload size limit. Its SHA-256 is:

\`20be52229e20921d0f2cf6c4042ec663616d1a05b7200a64b9862c2eb672597e\`

Two independent executions produced byte-identical raw CSV and summary JSON outputs. Summary JSON SHA-256:

\`a9d8ccb0125f98e322ad51a6597e1c10730508d2cef14532a4caaa2da1779de1\`


## Correction note — oracle regime lookup

A post-run audit found that the true-rule oracle used a phase-index lookup for the final novel regime, incorrectly selecting W0 rather than W2. The lookup has been corrected to map regime labels explicitly: 0→W0, 1→W1, 2→W2. Learner predictions and all fixed/global/relational error results are unchanged. The corrected novel-regime oracle error is 14.136% (95% CI [14.013%, 14.259%]). Corrected raw CSV SHA-256: `d944ec8e7332f445a8c0ad569a5b831faba9f9c81570e221da7d8e0c71f5b18b`. Corrected summary JSON SHA-256: `77a750eb265f0b254e1c4cd350911ee75a773b4721707bcb23e97e1ac68c5bff`.

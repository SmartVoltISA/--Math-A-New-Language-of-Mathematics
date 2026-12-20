# Ω-014 — Context Stability Detection: Independent Calibration and Silent Drift

**Status:** executed locally; synthetic experiment; exploratory result, not a general causal-identification theorem.

## Question

Can a sham comparison estimate context instability well enough to prevent hidden-state drift from being mistaken for an observed-node causal edge? What happens when hidden state changes but is observationally silent?

## Design

- 6 observed binary nodes and 2 latent binary nodes.
- Each observed target has 1–3 randomly selected visible parents and a random Boolean truth table in which every selected input is essential.
- In the observable-drift condition, some latent nodes are parents of observed targets. In the silent-drift condition, latent nodes have no outgoing influence on observed outputs.
- Hidden-state flip probabilities: 0, 0.05, 0.15, 0.30.
- Independent measurement-noise probabilities: 0, 0.01, 0.03; missing observations: 5%.
- 300 paired trials per system.
- Calibration: 10 independent systems, seeds 1000–1009, stable hidden context only.
- Test: 20 independent systems, seeds 2000–2019. No test seed is used for calibration.
- Sham disagreement measures change from baseline to a comparison with hidden drift but no observed intervention.
- Candidate-edge intervention disagreement is measured with the same drifted hidden context on both intervention branches.
- Score = intervention disagreement rate − sham disagreement rate.
- Decision threshold for each noise level = 99th percentile of non-edge scores on independent stable calibration systems.
- Precision–recall curves are computed on test scores across 101 score thresholds and retained in OMEGA_014_RESULTS.json.

## Calibration thresholds

| Measurement noise | Calibrated score threshold |
|---:|---:|
| 0% | 0.0000 |
| 1% | 0.0236 |
| 3% | 0.0328 |

The zero-noise threshold is exactly zero in this finite calibration sample; this is a property of this synthetic setup, not a universal threshold.

## Test results

Each cell reports precision / recall at the independently calibrated threshold.

### Observable hidden drift

| Hidden flip probability | 0% noise | 1% noise | 3% noise |
|---:|---:|---:|---:|
| 0% | 1.000 / 1.000 | 0.960 / 1.000 | 0.922 / 1.000 |
| 5% | 1.000 / 1.000 | 0.975 / 1.000 | 0.948 / 1.000 |
| 15% | 1.000 / 1.000 | 0.975 / 1.000 | 0.952 / 1.000 |
| 30% | 1.000 / 0.983 | 0.975 / 0.971 | 0.950 / 0.962 |

Mean sham disagreement rose with drift: approximately 0.000–0.150 across the tested conditions. At the strongest drift and noise, recall fell slightly; the control did not eliminate all missed edges.

### Observationally silent hidden drift

| Hidden flip probability | 0% noise | 1% noise | 3% noise |
|---:|---:|---:|---:|
| 0% | 1.000 / 1.000 | 0.945 / 1.000 | 0.934 / 1.000 |
| 5% | 1.000 / 1.000 | 0.972 / 1.000 | 0.968 / 1.000 |
| 15% | 1.000 / 1.000 | 0.972 / 1.000 | 0.968 / 1.000 |
| 30% | 1.000 / 1.000 | 0.972 / 1.000 | 0.968 / 1.000 |

In the silent condition, changing latent bits did not change observed outputs. The sham statistic therefore stayed at the measurement-noise baseline and did not reveal that latent state had changed. This is expected: a change with no observable consequence is not identifiable from these observations.

## Interpretation

1. **Supported in this testbed:** sham comparisons help separate observable hidden-context drift from measured intervention effects. Test precision remained at least 0.922 and recall at least 0.962 in the observable-drift sweep.
2. **Not supported:** the method does not detect observationally silent hidden-state changes. It cannot infer an unobservable variable merely because it exists in the generator.
3. **Not proven:** this does not establish general causal discovery, arbitrary mechanism discovery, or recovery of latent nodes. The Boolean system family, intervention operator, node count, and measurement process are specified by the experiment.
4. **Calibration limitation:** only 10 calibration systems and 20 test systems were used, with 300 trials per system. The 99th-percentile threshold is a finite-sample estimate; uncertainty intervals and broader seed sweeps remain necessary.
5. **Important distinction:** full precision–recall curves are saved in the machine-readable results file. The table operating point is selected using calibration data, not optimized on the test set.

## Reproduction

Run:

    python omega_context_stability_detection_014.py

The script writes OMEGA_014_RESULTS.json, including all 24 condition combinations and their 101-point precision–recall curves.

## Decision

**Ω-014: PARTIAL SUPPORT.** Keep the sham-control concept as a useful context-stability diagnostic in this synthetic regime. Do not promote it to a universal hidden-state detector. The silent-drift result establishes an observational limit: a hidden change that leaves all observed outputs unchanged cannot be detected from those outputs alone.

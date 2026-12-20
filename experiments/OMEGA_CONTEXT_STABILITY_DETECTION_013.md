# Ω-013 — Context Stability Detection Before Causal Commitment

**Status:** executed locally; deterministic synthetic experiment.  
**Canonical status:** experimental; Ω-Math v0.9 unchanged.

## Question

Can a system detect that the context of paired interventions is unstable, using sham comparisons, and reduce false causal-edge claims when latent state changes between paired observations?

## Protocol

- 6 observed binary nodes and 2 latent binary nodes.
- Three independently generated Boolean systems (1–3 inputs per node).
- 4,000 paired trials per system and condition.
- Measurement noise: 2%; missing measurements: 5%.
- Stable condition: hidden bits are held fixed between baseline and comparison.
- Drift condition: each hidden bit independently flips with probability 15% before the comparison branch.
- Each trial includes a sham comparison (no intended observed-node intervention) and observed-node intervention comparisons.
- Context instability is estimated from sham disagreement per target.
- A candidate edge is accepted only when its observed disagreement rate exceeds max(0.08, sham disagreement + 0.08).

## Executed results

| Epoch | Condition | Precision | Recall | False positives | False negatives | Exact graph |
|---|---|---:|---:|---:|---:|---|
| 0 | Stable | 100% | 100% | 0 | 0 | Yes |
| 0 | Hidden drift | 100% | 100% | 0 | 0 | Yes |
| 1 | Stable | 100% | 77.78% | 0 | 2 | No |
| 1 | Hidden drift | 100% | 77.78% | 0 | 2 | No |
| 2 | Stable | 100% | 77.78% | 0 | 2 | No |
| 2 | Hidden drift | 100% | 77.78% | 0 | 2 | No |

Mean sham disagreement:
- Stable context: approximately 3.89%.
- Hidden drift: approximately 8.65%.

The sham statistic rises under hidden-state drift in this seeded run. The thresholding rule prevented false-positive edges in all six condition/epoch combinations, but missed some true edges in epochs 1 and 2.

## Interpretation

The sham comparison provides an empirical instability signal. When sham outcomes disagree more often, the detector raises the edge-acceptance threshold. This is a useful guard against false causal claims.

However, this is not a general proof that context drift can always be detected. A hidden change that does not affect the measured outputs may remain invisible. The detector also trades recall for precision: uncertain effects are left unconfirmed rather than forced into the graph.

## Limitations

1. Synthetic deterministic Boolean systems.
2. Only two latent bits and a specified 15% independent drift process.
3. Sham comparisons and intervention pairs share the same baseline state in this protocol.
4. The threshold margin (0.08) is selected by the experimenter, not learned universally.
5. No claim is made that the number or identity of latent nodes was inferred.
6. The detector may miss drift that is observationally silent or confounded with measurement noise.
7. Results are based on three seeded systems; broader multi-seed replication is required.

## Decision

**Narrow pass:** sham comparisons detected increased context instability on average and the conservative threshold prevented false-positive edges in this run.

**Not proven:** universal drift detection, hidden-node reconstruction, or guaranteed causal identification under arbitrary changing contexts.

## Next falsification step

Run a broad preregistered seed sweep, vary drift probability and measurement noise, include observationally silent hidden drift, and calibrate the abstention threshold on separate calibration seeds. Report precision–recall curves rather than a single threshold.

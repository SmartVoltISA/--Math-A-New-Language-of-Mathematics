# Ω-011 — Paired Passive Observation vs Intervention

**Status:** executed locally; deterministic synthetic benchmark.  
**Canonical status:** experimental; does not modify Ω-Math v0.9.

## Question

Does passive observation recover the same dependency structure as controlled intervention when latent variables exist? Can paired interventions distinguish direct observed effects from correlations induced by hidden state?

## Protocol

- 6 observed binary nodes and 2 latent binary nodes.
- Each node has a randomly generated Boolean truth table with 1–3 essential inputs.
- 160 independent passive trajectories, 50 transitions each (8,000 transition samples).
- Passive learner sees only the six observed input/output channels.
- Candidate models use arbitrary Boolean truth tables with 0–3 observed parents.
- A separate intervention arm samples 5,000 full system states. For each state, it flips one observed node at a time while holding every other observed and latent bit fixed.
- Seeds are fixed. No measurement noise is added in this experiment, isolating the identifiability issue.

## Executed results

### Passive predictive model

Mean test accuracy across six observed targets: **99.00%**.

The selected observational dependency graph contained:
- 12 true visible edges;
- 5 false-positive edges;
- 1 missed visible edge.

Thus:
- precision: **70.59%**;
- recall: **92.31%**;
- exact visible graph: **No**.

High predictive accuracy did not imply exact causal graph recovery.

### Paired intervention graph

The paired intervention arm recovered:
- true positive visible edges: **13**;
- false positives: **0**;
- false negatives: **0**;
- precision: **100%**;
- recall: **100%**;
- exact visible graph: **Yes**.

The generator contains four observed targets with at least one latent parent. The experiment identifies direct effects among observed variables but does not reconstruct the identities or number of latent nodes from observations alone.

## Interpretation

The comparison supports a narrow but important distinction:

1. Passive observation can produce excellent predictions while confusing direct dependencies with correlated proxies.
2. A paired intervention can identify direct effects of observed variables when the rest of the system state, including latent state, is held fixed.
3. This does not establish that hidden variables are identifiable. It establishes that intervention can separate some visible causal effects from passive correlations under controlled conditions.

## Limitations

- Synthetic deterministic Boolean system.
- The intervention operator and observed node set are known to the experimenter.
- Latent state is held fixed in each paired comparison; a real experiment may not permit this.
- The candidate visible parent count is limited to three for the passive learner.
- No noise, measurement error, or temporal mechanism changes are included.
- The result does not infer the number of hidden nodes.

## Decision

**Pass:** paired interventions recover the complete direct graph among observed variables in this generated system, while passive predictive fitting does not.

**Not proven:** general latent-variable discovery, universal causal reconstruction, or recovery without controlled access to the system.

## Next falsification step

Introduce measurement noise, hidden-state drift between paired interventions, changing mechanisms, and unknown intervention effects. Test whether the method correctly degrades confidence rather than falsely claiming exact recovery.

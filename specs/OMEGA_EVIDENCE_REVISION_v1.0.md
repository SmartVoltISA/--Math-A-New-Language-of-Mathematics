# Ω-EVIDENCE-REVISION v1.0 — Candidate Mechanism

**Status:** EXPERIMENTALLY SUPPORTED IN Ω-011; candidate mechanism, not canonical Ω-Math v0.9.
**Date:** 2026-12-20

## Purpose

Revise accepted knowledge when persistent contradictory evidence accumulates, while resisting transient noise and preserving the history of prior accepted versions.

## State model

Each knowledge claim maintains:
- `claim_id`: stable identity of the proposition;
- `accepted_version`: currently accepted content;
- `provenance`: source and dependency lineage for each observation;
- `candidate_version`: proposed alternative, not yet accepted;
- `evidence_ledger`: observations supporting and contradicting each version;
- `revision_history`: immutable sequence of promotions, demotions, and supersessions;
- `status`: ACCEPTED, UNDER_REVIEW, SUPERSEDED, or UNRESOLVED.

## Processing cycle

1. Receive an observation and preserve its original source and timestamp.
2. Resolve its provenance lineage; do not count copied reports as independent evidence.
3. Compare it with the accepted claim.
4. If consistent, add support with source-dependence metadata.
5. If contradictory, create or update a candidate version.
6. Accumulate evidence using reliability and independence, not raw report count.
7. Run a predefined verification protocol, including negative controls where applicable.
8. Promote only when the preregistered evidence threshold and verification conditions are met.
9. Preserve the former accepted version as SUPERSEDED; never erase its history.
10. If evidence is insufficient or sources are dependent/contradictory, retain UNDER_REVIEW or UNRESOLVED.

## Ω-011 tested parameterization

In the binary synthetic model:
- observations were 90% accurate;
- candidate support required 40 net supporting observations;
- a likelihood-ratio threshold of 100 was required;
- a short 30-observation coherent burst was rejected;
- sustained A→B→A change was followed with two accepted revisions on average.

These values are experiment-specific parameters, not universal constants.

## Safety and epistemic constraints

- Number of reports is not number of independent sources.
- Repeated copies of one source must not be treated as independent corroboration.
- Contradiction does not automatically invalidate accepted knowledge.
- Accepted knowledge remains revisable.
- Every revision must retain its evidence, provenance, decision rule, and prior version.
- Lack of sufficient evidence must produce UNRESOLVED, not a forced guess.
- A candidate mechanism cannot silently rewrite canonical Ω-Math definitions.

## Candidate invariant

`accepted knowledge = current best-supported version + provenance + revision history`

No claim is permanently true merely because it was once accepted.

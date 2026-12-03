# Whole–Part Protocol 002 — Measurement and Smoke Audit 001

**Date:** 2026-12-03  
**Status:** Development audit; NOT confirmatory evidence  
**Protocol:** WHOLE_PART_MEMORY_PROTOCOL_002.md  
**Runner:** run_whole_part_memory_protocol_002.py

## 1. Measurement defect found and corrected

The earlier runner calculated a Brier score by comparing a rewiring score to a random removal label sampled from that same score. This is circular: it evaluates calibration against the stochastic rule that generated the target, not prediction of an independent future relation. The Brier endpoint is withdrawn. The corrected runner removes the metric entirely. No prior Brier result is evidence for functional memory.

The active primary endpoint remains perturbation recovery: mean absolute deviation of the global order parameter from the pre-perturbation baseline over steps 180–299.

## 2. Partition-validity defect found and corrected

A local development probe without a connectedness guard produced 18 invalid partition runs out of 24 (3 seeds × 4 memory modes × 2 feedback settings). The failures occurred in adaptive conditions after graph fragmentation made the Fiedler partition invalid/degenerate.

The runner was amended to reject a proposed edge replacement if the resulting graph is disconnected. On rejection, the original edge is restored. The graph is not silently repaired or reconnected. This guard is recorded as protocol amendment 002-B and defines the connected-graph model domain.

## 3. Post-amendment smoke probe

A local development implementation of the amended update logic was run for 3 seeds × 4 memory modes × 2 feedback settings, 300 steps each.

| Check | Result |
|---|---:|
| Runs attempted | 24 |
| Invalid partition runs | 0 |
| Final edge-count minimum | 120 |
| Final edge-count maximum | 120 |
| Non-finite recovery metrics | 0 |

All 24 development runs completed. This is a small smoke probe, not a confirmatory sample.

## 4. Verification boundary

The corrected runner, protocol amendments, and this audit have been committed to GitHub and read back successfully. The exact stored runner has not yet been executed from a clean checkout. The smoke probe was executed against a local reconstruction of the amended algorithmic logic. It does **not** establish that the exact GitHub-stored file has been executed from a clean checkout.

Before the full run:
1. Read back and verify the final runner and protocol from GitHub.
2. Execute the exact stored runner with `--self-test`.
3. Execute the exact stored runner with `--smoke`.
4. Inspect all raw records, invalid counts, edge-count ranges and recovery metrics.
5. Freeze source SHA, Python/NumPy versions and seeds.
6. Only then run the 100-seed-per-cell exploratory/confirmatory design according to the protocol status.

## 5. Decision

**Measurement correction:** completed.  
**Connectedness guard:** implemented in runner and documented as pre-execution amendment.  
**Local development smoke:** 24/24 valid.  
**Exact stored-runner execution:** not yet verified.  
**Full experiment:** not run.  
**Scientific conclusion:** none; H1/H2 remain untested.

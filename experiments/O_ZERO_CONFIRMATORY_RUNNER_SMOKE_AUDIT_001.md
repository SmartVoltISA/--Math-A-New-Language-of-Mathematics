# Ω-0 Confirmatory Runner — Implementation Smoke Audit 001

**Status:** Development smoke audit; NOT confirmatory evidence  
**Date:** 2026-12-03  
**Protocol:** O_ZERO_CONFIRMATORY_PROTOCOL_001.md  
**Runner:** run_o_zero_confirmatory_001.py  
**Scope:** Implementation invariants and small-graph behavior only

## 1. Purpose

Check that the planned A–E runner architecture can construct graph-derived partitions, propose/replay degree-preserving double-edge swaps, preserve edge and degree counts, and apply a frozen cut without increasing that cut.

This audit does not execute the preregistered 128/256-node, 100-seed-per-cell experiment. It does not test the scientific hypothesis.

## 2. Development checks executed

A local development prototype of the runner logic was tested on small synthetic graphs.

| Check | Result |
|---|---|
| Deterministic binary partition from normalized-Laplacian Fiedler vector | PASS |
| Degree sequence unchanged by accepted 2-switches | PASS |
| Edge count unchanged by accepted 2-switches | PASS |
| Frozen-boundary swaps do not increase frozen cut | PASS |
| Replay of accepted swap sequence | PASS |
| ARI identity check | PASS |
| Smoke run: 3 seeds × 5 blocks × 5 conditions | 75 condition-block records |
| Invalid runs in smoke sample | 0 |

The local smoke run is explicitly non-confirmatory. It used a small graph configuration (N=32, target mean degree 6), 3 seeds and 5 blocks. These values are not part of the confirmatory sample.

## 3. Diagnostic observation

In the small smoke sample, the boundary-conditioned proposal set was the limiting condition for matched swap counts. Mean matched successful swaps were approximately 2.3 per block, despite a nominal cap of 10. The boundary-conditioned arm reduced the frozen cut, while the degree-preserving random and shuffled controls did not systematically do so.

This is an implementation diagnostic, not evidence for H1: the graph size and seed count are small, the intervention budget is often low, and the smoke sample was used during development.

The protocol was therefore clarified before any confirmatory run:
- up to 5,000 proposals per adaptive arm;
- maximum 10 successful swaps per block;
- boundary/shuffled proposal search samples directly from the corresponding frozen cut edges;
- the matched budget is the minimum feasible count across B–E;
- zero-matched blocks are recorded but excluded from the primary paired endpoint;
- a seed must have at least 10 informative blocks out of 20 to enter the primary analysis; low-information seeds remain reported.

## 4. Repository implementation

The A–E runner is stored at:

`experiments/run_o_zero_confirmatory_001.py`

It requires NumPy and provides:

```bash
python experiments/run_o_zero_confirmatory_001.py --self-test
python experiments/run_o_zero_confirmatory_001.py --smoke
```

The default invocation is reserved for the preregistered run and writes raw seed/block/condition rows to CSV. Do not use the default invocation until code, environment and seeds are frozen and the final protocol has been reread.

Condition F (state-homophily benchmark) is explicitly deferred to a separate secondary protocol; it is not included in this A–E runner.

## 5. Verification boundary

The local development prototype passed its unit/invariant checks and smoke run. The GitHub-stored runner was created and read back, but the exact stored file has not yet been executed in the repository environment. Therefore this audit does not claim a verified repository execution.

## 6. Decision

**Implementation status:** A–E runner committed; development prototype smoke checks passed; exact stored-runner execution still required.

**Scientific status:** no confirmatory experiment has been run; H1 remains untested.

Next gate: execute the stored runner's `--self-test` and `--smoke` from a clean repository checkout, verify the output, then freeze the implementation before the confirmatory run.

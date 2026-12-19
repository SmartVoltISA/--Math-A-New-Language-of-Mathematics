# Ω-Math — Binary Runtime Adapter 001

**Status:** IMPLEMENTED IN REPOSITORY / LOCAL PACKAGE EXECUTION NOT VERIFIED IN THIS ENVIRONMENT  
**Target:** existing Ω-Math v1 reference parser, IR and runtime  
**Canonical impact:** none.

## Design

The adapter is deliberately a lowering layer, not a second interpreter:

`binary source → strict relation-bit validation → legacy parser → validated IR → canonical runtime`

Only `relation SRC DST BIT [KEY]` declarations are translated:
- bit `0` → legacy sign `+1`
- bit `1` → legacy sign `-1`

All other syntax is passed unchanged to the existing parser. The resulting IR and execution use the canonical implementation. This preserves one semantic runtime and avoids semantic drift.

## Included checks

The test module checks:
- bit/sign mapping and invalid bit rejection;
- exact IR equality for equivalent binary and signed programs;
- equal runtime query results;
- absence rejection;
- rejection of signed literals in the binary relation form;
- preservation of entity declarations;
- unchanged ambiguity rejection for parallel edges.

## Verification boundary

The adapter and test suite are committed, but this execution environment cannot resolve GitHub to obtain a complete local checkout, and the GitHub connector exposes file operations rather than a Python execution environment. Therefore the repository package tests have **not** been run here. No PASS claim is made for runtime integration until the test suite is executed in a real checkout.

Run from the repository root:

```bash
python -m pytest tests/test_binary_adapter.py -q
```

Then run the full suite:

```bash
python -m pytest -q
```

## Promotion gate

This adapter is a first executable bridge for the current textual subset, not full binary-native runtime conformance. The existing parser still owns the canonical semantics. The candidate is not promoted to canonical until tests pass in CI/local execution and all relevant parser/runtime/cross-repository consumers are covered.

# Ω-Math — Adaptive Boundary Gate Audit 009

**Date:** 2026-12-19  
**Status:** PASS — 30-seed adaptive/fixed comparison and unstructured-anchor control  
**Scope:** finite synthetic boundary-control model; not a universal or ontological claim.

## Question

Can a system adapt the permeability of its boundary according to incoming information, preserving an internal state more effectively than a fixed-permeability interface?

## Experimental design

- 60 signal sources, each represented by a noisy 4-dimensional signal.
- Three latent signal families are generated from orthogonal prototypes with Gaussian noise (sigma 0.50).
- The system begins with a six-source coherent anchor from one family. This is an explicit initial condition; the controller is not told the anchor's semantic family label.
- In the unstructured-anchor control, the six initial sources are sampled randomly across families.
- Each run performs 5,000 incoming-signal events; 30 independent seeds are used per regime.
- The internal memory compares each incoming signal by cosine similarity.
- Adaptive permeability moves toward a sigmoid of similarity, with threshold 0.72. The internal memory is updated in proportion to the current permeability.
- Fixed control uses permeability 0.5 for every source.
- Hidden family labels are used only after simulation to score memory alignment and gate selectivity.

## What the mechanism receives

The update rule sees:
1. its current internal memory vector;
2. the incoming signal;
3. the current permeability for that source.

It does not receive family labels, source membership labels, or a target classification.

## Executed results

Mean values over 30 independent seeds:

| Metric | Adaptive gate, coherent anchor | Fixed gate, coherent anchor | Adaptive gate, unstructured anchor |
|---|---:|---:|---:|
| Alignment to anchor family | **0.705** | 0.593 | — |
| Mean alignment to other families | **0.321** | 0.549 | — |
| Target separation | **0.384** | 0.044 | 0.112 |
| Gate for anchor-family signals | 0.304 | 0.500 | — |
| Gate for other-family signals | 0.158 | 0.500 | — |
| Gate selectivity | **0.146** | 0.000 | — |

The adaptive gate increases alignment to the anchor family and decreases alignment to other families relative to the fixed gate. The unstructured-anchor control has substantially weaker target separation.

The gate values are permeabilities, not probabilities of semantic correctness. Their separation indicates differential admission, not perfect rejection.

## Acceptance checks

All four programmed checks passed:
- adaptive gating improves target separation over the fixed gate by more than 0.15;
- adaptive gating develops positive selectivity between matching and other-family signals;
- an unstructured anchor produces substantially weaker separation;
- the fixed gate has zero gate selectivity by construction.

## Interpretation

### 1. Boundary permeability can adapt to signal compatibility

A single fixed interface treats every source equally. The adaptive interface changes its permeability according to compatibility with the current internal memory.

### 2. An internal anchor is necessary in this test

The coherent initial anchor provides a reference state. Without it, the model has no justified basis for preferring one signal family over another. The unstructured-anchor control confirms that the result weakens substantially.

### 3. This is not yet spontaneous boundary emergence

The experiment demonstrates adaptive gating around an explicitly supplied internal anchor. It does not demonstrate that the system invents its own core, boundary, or criterion of identity from a blank state.

## Decision

The experiment supports this limited mechanism:

`internal reference → compare incoming signal → adapt permeability → selectively update memory`

A candidate architectural principle is that **a boundary can regulate information flow according to its effect on internal organization**.

Do not promote this to a universal Ω law. The next test should make the internal reference itself adaptive and compare whether the system can maintain a useful identity under changing environmental statistics, without being told which signals belong to it.

## Reproduction

```bash
python experiments/omega_adaptive_boundary_gate_audit_009.py
```

# Ω-024 — Factorial Separation of Memory and Adaptive Relations

**Status:** exploratory computational experiment; script and report committed and fetched back. Metrics below are reported from the experiment run.

## Question

Which mechanism contributes to reconstruction of internal temporal order: memory, adaptive relations, or their interaction?

## Design

Six coupled phase variables, 700 update steps, 60 seeds per condition. No clock variable is supplied to the system. The experimenter retains the update index as ground truth for pairwise ordering.

Four factorial conditions:
1. neither memory nor relation adaptation;
2. memory only;
3. adaptive relations only;
4. memory and adaptive relations.

For each trajectory, a linear classifier predicts which of two snapshots occurred later. It is tested using state differences alone, state plus memory differences, and a shuffled-memory control. A separate rate robustness test scales all intrinsic phase rates by 0.5, 1 and 2.

Memory: m[t+1]=0.94m[t]+0.06x[t]. Adaptive relations update slowly using an outer product of state and either memory (when enabled) or state (when memory is off). When enabled, memory also contributes to the interaction drive.

## Interpretation limits

This design separates the presence/absence of memory and adaptive relation updates, but memory also contributes directly to the system's coupling in the memory-enabled conditions. It therefore estimates effects of the full memory mechanism, not an isolated passive storage register. Adaptive relations without memory use state-based adaptation.

The classifier receives snapshots and their internal variables, not the external timestamp. However, the model is still iterated in discrete simulation steps; this does not derive physical time from first principles.

## Decision

Use the factorial results to distinguish main effects and interaction patterns. Do not infer that physical time is created by memory. A stronger follow-up should freeze the dynamics and vary only readout features to isolate stored history from causal influence on the trajectory.

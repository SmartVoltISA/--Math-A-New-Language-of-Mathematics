# Ω-031 — Memory as Archive vs Adaptive Relation Mechanism

**Status:** Executed locally; 50 seeded repetitions  
**Question:** Does memory that updates relations from recent experience adapt better to a changed environment than a static archive?

## Preregistered design

- Eight source/target nodes; 5,000 events per run.
- One shared source-event stream and one shared observed target stream are supplied to both learners.
- First regime: source node i maps to target (i−1) mod 8.
- At event 2,500, the mapping changes to target (i−3) mod 8.
- 10% of target observations are replaced by a uniformly random target.
- Archive learner: cumulative counts, relation graph frozen at the regime change.
- Adaptive learner: exponential decay 0.02 per event and online relation updates.
- Both predict before incorporating the current target observation.
- 50 seeds: 3100–3149.
- Learners receive event order, not physical timestamps.

## Executed results

| Metric | Result |
|---|---:|
| Expected pre-shift accuracy for a correctly learned mapping | 0.912500 |
| Archive post-shift accuracy, mean | 0.012296 |
| Archive post-shift accuracy, SD | 0.001912 |
| Adaptive post-shift accuracy, mean | 0.899416 |
| Adaptive post-shift accuracy, SD | 0.005443 |
| Adaptive new-edge probability mass after 100 events | 0.783294 |
| After 500 events | 0.917569 |
| After 1,000 events | 0.910345 |
| After 2,000 events | 0.908360 |
| After 2,500 events | 0.919591 |

The archive keeps assigning almost all probability to obsolete relations. The adaptive learner transfers its probability mass to the new mapping and maintains prediction accuracy close to the noisy-data ceiling.

## Interpretation

**Supported in this synthetic setup:** A memory mechanism that decays old evidence and updates relations can adapt to a regime change much better than a frozen cumulative archive.

**Not established:** This does not show that biological memory or physical time works this way. The adaptive rule, decay coefficient, event stream, and change point were designed by the experimenter. The experiment demonstrates a useful computational distinction between storage and active adaptation, not a universal law.

## Important caveat

The archive baseline is intentionally frozen at the shift. A cumulative archive that is allowed to recompute its graph after the shift would adapt eventually, but more slowly because old observations remain in its denominator. That is a separate comparator and should be tested in Ω-032.

## Reproduction

```bash
python experiments/omega_memory_as_organizing_mechanism_031.py
```

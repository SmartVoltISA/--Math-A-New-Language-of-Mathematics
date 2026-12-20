# Ω-034 — Contextual Retrieval and False-Context Control

**Status:** Executed synthetic experiment; 60 paired seeds.

## Question

Can a system reactivate an earlier relation structure when context returns, distinguish partial return from full return, and avoid retrieving a misleading episode when the context merely resembles an old one?

## Design

Eight source nodes, two deterministic relation maps A and B, and 8% random target noise. Five consecutive phases of 1,000 events each:

1. Learn A.
2. Learn B.
3. Return to A.
4. Partial return: half the sources follow A, half B.
5. False lookalike: context signature is very close to A, but the true mapping is B.

Three policies receive the same event stream:

- **Current:** decaying working memory only (decay 0.985).
- **Context retrieval:** retrieve an episodic graph when cosine similarity of context signatures is at least 0.75; retrieved graph receives weight 3.
- **Gated retrieval:** same retrieval, but use the episodic prior only when at least 3 of the last 5 observations for that source agree with the retrieved relation.

The first two phases create episodic records for A and B. Accuracy is measured across all events in each phase. There are 60 independent seeds.

## Results

Mean accuracy across 60 runs:

| Phase | Current memory | Context retrieval | Gated retrieval |
|---|---:|---:|---:|
| Learn A | 92.15% | 92.25% | 92.15% |
| Learn B | 88.59% | 91.46% | 90.69% |
| Return A | 88.58% | 93.04% | 90.68% |
| Partial A/B | 90.70% | 90.70% | 90.70% |
| False lookalike (A-like cue, actual B) | 90.93% | 0.99% | 90.93% |

## Interpretation

**Positive result:** When context A genuinely returns, episodic retrieval improves accuracy over current working memory (93.04% vs 88.58%). Context retrieval also improves learning B in this setup.

**Critical failure:** A false context signature that closely resembles A causes ungated retrieval to select the wrong episode. Accuracy falls to 0.99%, far below current memory (90.93%).

**Value of validation:** The recent-evidence gate rejects the misleading episode in the false-lookalike phase and retains baseline accuracy (90.93%). However, it does not fully preserve the benefit of retrieval on genuine return A (90.68% vs 93.04%).

**Partial return:** The similarity threshold rejects the partial signature (cosine similarity about 0.707, below 0.75); the system falls back to current memory. It does not reconstruct a composite A/B structure from two episodes.

## Conclusion

The experiment supports a bounded claim: episodic retrieval can accelerate reactivation when context is sufficiently diagnostic, but similarity alone is unsafe. A validation mechanism can prevent a catastrophic false recall, at the cost of some missed beneficial recall.

This does not establish a general memory law. Context signatures, threshold, memory decay, retrieval weight, and validation rule are experimenter-defined. The model is synthetic and does not test physical time.

## Reproduction

```bash
python experiments/omega_contextual_memory_reactivation_034.py
```

# Ω-020 — Active Discrimination of Observationally Equivalent Models

**Status:** executed locally; synthetic controlled experiment.

## Research question

Can an experimenter distinguish two candidate models that make the same passive predictions, by choosing an intervention whose outcomes differ between the models?

## Candidate explanations

- **Model A — direct causal:** X → Y.
- **Model B — latent common cause:** U → X and U → Y.

In passive observations, X = U and Y = U. Thus both candidate models predict X = Y and cannot be distinguished from the passive data alone.

## Preregistered intervention

Flip X while holding the latent U fixed across paired branches:

- Model A predicts that Y flips with X.
- Model B predicts that Y remains determined by U.

Decision rule: select Model A if the mean paired output-change rate exceeds 0.5; otherwise select Model B.

Test conditions:
- 200 independent random seeds per world/noise condition.
- 500 passive samples and 200 paired intervention trials per system.
- Independent bit-flip measurement noise: 0%, 1%, 5%, 10%.
- Negative control: change an unrelated variable while leaving X, U and the mechanism for Y untouched.

## Results

| Measurement noise | Direct-causal world: output changes | Common-cause world: output changes | Correct selection |
|---:|---:|---:|---:|
| 0% | 100.00% | 0.00% | Both |
| 1% | 98.09% | 1.91% | Both |
| 5% | 90.66% | 9.35% | Both |
| 10% | 82.29% | 17.71% | Both |

At all tested noise levels, the mean intervention effect remained on the correct side of the preregistered 0.5 decision boundary in all 200 systems per condition.

Negative-control output-change rates were approximately 0%, 2.03%, 9.78%, and 18.00% at the four noise levels. These values are consistent with paired measurement noise and do not indicate a causal effect of the unrelated variable.

## Interpretation

1. Passive fit alone cannot select between these two explanations: both fit the observational relationship.
2. The intervention is informative because the models make different counterfactual predictions under do(X).
3. This is an example of **active model discrimination**: choose an action for its expected ability to separate candidate explanations, not merely to collect more of the same observations.
4. The experiment does not establish general causal discovery. It tests one deliberately constructed pair of binary models, with a known and correctly implemented intervention operator.
5. In a physical system, intervention may be unsafe, costly, or impossible. In such cases, the system must seek a safe proxy experiment or abstain.

## Connection to Ω-Math and the language bridge

A model is a symbolic structure that maps observations to predictions and proposed actions. The intervention is the bridge from the symbolic model to the physical system; the measured outcome returns as evidence that can revise the model.

This yields a testable loop:

**physical state → observation → symbolic representation → competing models → chosen intervention → physical result → model revision.**

The symbol is not the physical object. Its value is in preserving a testable mapping to observations and actions. A language is therefore not only a naming system; it can be an operational interface between abstraction and the world, provided its symbols have explicit semantics and its predictions can be tested.

## Decision

**Ω-020: SUPPORTS ACTIVE DISCRIMINATION IN THIS TESTBED.** When passive evidence leaves two models equivalent, a deliberately chosen intervention can separate them. Retain this as an experimental principle, not as a universal theorem.

## Reproduction

Run:

    python omega_active_model_discrimination_020.py

The script writes OMEGA_020_RESULTS.json.

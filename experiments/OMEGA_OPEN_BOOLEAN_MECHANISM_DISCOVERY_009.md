# Ω-009 — Open Boolean Mechanism Discovery with Latent Inputs

**Status:** executed locally; deterministic synthetic experiment.  
**Canonical status:** experimental only; Ω-Math v0.9 unchanged.

## Research question

Can a learner infer an unknown binary transition mechanism without being told a named operator such as XOR, AND, OR, or majority? Can it identify when observed channels are insufficient because unobserved variables influence the target, and abstain rather than force a confident answer?

## Protocol

- Generator: 10 binary variables; learner receives only 8 observed channels. Two channels are latent and never supplied to the learner.
- 1,800 transitions across three changing regimes of 600 transitions each.
- Every target has a randomly generated Boolean truth table with 1–3 inputs. The learner is not told the truth tables or named mechanism family.
- Candidate learner searches arbitrary truth tables for every subset of 0–3 observed non-self inputs.
- Input states are independently randomized at every transition (active probing).
- Measurements: 1% independent bit flips and 8% missing values.
- Per target and regime: first 360 observations are split into 60% training, 20% validation, 20% internal test. The remaining 240 transitions are not used in fitting; the code reports test performance on the internal test split.
- Identification threshold: validation accuracy >= 88%; otherwise return ABSTAIN.
- Negative control: shuffle output labels relative to input rows in the training data, then evaluate on the original held-out pairs.
- Counterfactual checks flip each observed input bit, but are scored only for targets whose true parents are all observed. Targets with latent parents are excluded because their true output cannot generally be predicted from observed inputs alone.

## Executed results

| Regime | Identified observed targets | True targets with latent parents | Exact observed graph + truth table recovered |
|---|---:|---:|---:|
| 0 | 2/8 | 7/8 | 1 |
| 1 | 5/8 | 3/8 | 4 |
| 2 | 7/8 | 2/8 | 5 |

Across identified targets and internal test splits:
- Mean held-out node accuracy: **81.80%**.
- Shuffled-pair negative-control accuracy: **57.31%**.
- Counterfactual accuracy for cases with fully observed true parents: **100% across 23,040 checks**.

The model abstained more often in the first regime, where seven of eight observed targets had at least one latent parent. It identified more targets in later regimes, where fewer targets depended on latent channels. This pattern is consistent with partial observability limiting recoverability, but the small synthetic design does not establish a universal law.

## Interpretation

This experiment broadens the candidate mechanism family from four named operators to arbitrary Boolean truth tables of up to three inputs. It also introduces latent channels that are not visible to the learner and an explicit abstention threshold.

The learner recovered several fully observed mechanisms exactly and predicted counterfactual outcomes in the subset where all true parents were observed. When hidden inputs affected a target, prediction and graph recovery were often poor and the learner frequently abstained.

## Critical limitations

1. The maximum arity of three is supplied to the learner; higher-order rules are outside the search space.
2. The learner knows there are eight observed channels. It does **not** infer the total number of variables or discover the existence/count of latent channels independently.
3. The generator is synthetic and uses independently randomized inputs, not passive natural trajectories.
4. Arbitrary truth-table search is a defined model class, not unrestricted mechanism discovery.
5. The validation search considers many candidate input subsets; finite-sample selection bias remains possible.
6. The 88% abstention threshold is a design choice, not a calibrated probability of correctness.
7. Counterfactual scoring excludes targets with latent parents. It therefore does not demonstrate causal recovery under hidden confounding.
8. The reported mean test accuracy is averaged over per-node test accuracies; abstaining models may still have a reported test score as a diagnostic, not as accepted predictions.

## Decision

**Partial pass:** unrestricted named operators are no longer required; arbitrary Boolean truth tables within arity <=3 can be learned in some fully observed cases. Latent inputs degrade identification, and abstention provides a useful failure signal.

**Not proven:** unknown total node-count discovery, arbitrary arity, passive identification, causal uniqueness, or universal emergence of relations from a binary substrate.

Keep Ω-009 experimental. Do not modify canonical Ω-Math.

## Next falsification steps

1. Increase arity beyond three and test whether model selection remains stable.
2. Vary the number of latent variables without telling the learner.
3. Remove randomized probing and quantify when the mechanism becomes non-identifiable.
4. Calibrate abstention thresholds on separate calibration regimes.
5. Compare multiple equivalent truth tables and explicitly report observational equivalence.
6. Test online detection of changes without fixed regime boundaries.

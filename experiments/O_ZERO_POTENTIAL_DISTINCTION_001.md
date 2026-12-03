# Ω-0 Potential Distinction 001 — Zero Activity and Latent Possibility

**Status:** Executed finite model distinction / exploratory formalization  
**Date:** 2026-12-03  
**Checks:** 8/8 PASS  
**Runner:** `o_zero_potential_distinction_001.py`  
**Admission:** No change to Ω-Math core primitives or operator registry.

## 1. Research question

Can a state with zero currently observed activity still possess possible future transitions?

Can two states with the same zero activity differ in their available possibilities?

## 2. Minimal typed model

Declare a state as:

`s=(x,a(s),A(s),q(s))`

where:

- `x` is the declared system state;
- `a(s)` is a measured current activity observable;
- `A(s)` is the set of admissible next transitions under a declared transition rule;
- `q(s)` is an optional separately defined stored-capacity variable.

For this finite audit, define a minimal possibility indicator:

`P_count(s)=|A(s)|`.

This is only a count of admissible transitions. It is not physical energy, probability, agency, or a universal measure of potential. For continuous or weighted transition spaces, cardinality may be uninformative or infinite; a measure, cost, probability distribution, or other structure would have to be declared.

## 3. Finite witness

Two states have identical measured activity:

- Latent state: `a=0`, with three admissible transitions.
- Terminal state: `a=0`, with no admissible transitions.

Thus:

`a(s_latent)=a(s_terminal)=0`

but:

`P_count(s_latent)=3
e0=P_count(s_terminal)`.

A third state has zero activity, one admissible release transition and separately declared stored capacity `q=5`. This illustrates why stored capacity must not be silently identified with either current activity or the number of possible transitions.

## 4. Executed checks

| Check | Result |
|---|---|
| Same zero activity for latent and terminal states | PASS |
| Latent state has admissible transitions | PASS |
| Terminal state has no admissible transitions | PASS |
| Equal activity does not imply equal potential count | PASS |
| Stored capacity differs from current activity | PASS |
| Possibility depends on the declared transition rule | PASS |
| Zero activity is not a complete state description | PASS |
| Active states may also retain future options | PASS |

The runner prints all eight checks and the two potential counts.

## 5. Interpretation

The finite example supports a precise distinction:

**Zero current activity does not entail zero admissible possibility.**

However, possibility is not contained in the numeral zero alone. It is defined relative to:
- the state space;
- the transition rule;
- constraints and boundary conditions;
- the chosen horizon and notion of admissibility;
- any measure used to quantify the option set.

Changing the transition rule can change `A(s)` while leaving the measured activity unchanged. Therefore the potential count in this model is relational and model-dependent, not an intrinsic property of the number zero.

## 6. Candidate Ω-0 research statement

A zero-valued observable may coexist with a nonempty set of admissible transitions, provided the declared system state and transition rule allow them.

This is a conditional model statement, not a universal law. It does not assert that every zero state contains hidden energy or that potential must be released.

## 7. Required next tests

1. **Constraint sensitivity:** vary boundary conditions while holding current activity at zero; measure changes in admissible transitions.
2. **Whole–part feedback:** let a macro-structure change the admissible transition set of parts, then let part transitions alter the macro-structure.
3. **Cost and accessibility:** distinguish formally possible transitions from reachable, stable, and physically realizable transitions.
4. **Potential measure:** compare counts only in finite spaces; for weighted or continuous spaces, preregister a valid measure.
5. **Negative control:** keep the state and activity fixed while shuffling or removing the structural constraints that supposedly create the potential.

## 8. Limits and decision

This audit does not derive physical energy, mass, force, rigidity, light, attraction or repulsion. It does not establish a new primitive or universal theory of potential.

**Decision:** retain “zero activity with nonzero admissible possibility” as a separate Ω-0 research line. Do not collapse it into zero resultant, absence, equilibrium, or stored energy.

**Evidence class:** Executed finite model distinction.  
**Outcome:** 8/8 PASS.  
**Promotion:** No new primitive, theorem, or physical law.

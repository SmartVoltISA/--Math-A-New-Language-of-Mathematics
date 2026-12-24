# Ω × PLEC — Zero/Boundary Bridge Audit 001

**Date:** 2026-12-24  
**Status:** exploratory formal audit. Finite algebra checks were executed. Graph-dynamics values previously stated in chat are not reproducibly verified.  
**Layer:** research experiment only; canonical Ω-Math semantics are unchanged.

## 1. Research question

Can a three-direction sign construction called PLEC be combined coherently with the Ω distinction between numeric zero and a boundary/transition operator?

The symbols are S = {+, -, |}. This note treats PLEC as a provisional working construction, not as an established or accepted new mathematical theory. Its primary definition and provenance still require independent verification.

## 2. Working operations used in this audit

Cyclic multiplication of signs:

- + × + = +
- + × − = −
- + × | = |
- − × − = |
- − × | = +
- | × | = −

Magnitudes multiply as ordinary positive integers. Equivalently, encode signs by indices 0, 1, 2 and add indices modulo 3.

The addition rule audited here is a magnitude-dominance rule:

1. Same signs: add magnitudes and retain the sign.
2. Different signs: subtract the smaller magnitude from the larger and retain the sign of the larger term.
3. Equal magnitudes with different signs: return numeric zero.
4. Numeric zero is the additive identity.

This is the specific working rule reconstructed for this audit. It is not asserted to be the canonical or unique PLEC definition.

## 3. Keep the zeros typed

Do not conflate:

- 0_n: numeric zero / additive identity in a declared algebra;
- Ω₀: proposed boundary or transition operator;
- vector equilibrium: a sum of nonzero vectors equals the zero vector;
- absence: no element or relation exists in the declared domain.

A zero result does not imply that its nonzero components were absent or destroyed.

Ω₀ is not yet formally specified. Before implementation it needs a domain, codomain, input state, transition rule, observables, and invariants. Until then it is a research label, not an executable primitive.

## 4. Exact finite arithmetic audit

The reproducible standard-library runner is omega_plec_zero_bridge_audit_001.py.

The nonzero test domain is the 12 signed values with signs {+, −, |} and magnitudes 1 through 4.

### 4.1 Addition associativity

All 12³ = 1,728 ordered triples were checked for (a+b)+c = a+(b+c).

Result:
- 324 counterexamples;
- 18.75% of tested triples violate associativity.

Counterexample:

((+1)+(-1))+|1 = |1

but

+1+((-1)+|1) = +1.

Therefore this chosen addition is not associative and cannot serve as ring addition.

### 4.2 Multiplication associativity

The same 1,728 nonzero triples were checked.

Result: zero counterexamples. The cyclic sign multiplication with ordinary magnitude multiplication is associative on the tested domain.

### 4.3 Left distributivity

All 13³ = 2,197 triples from the finite domain including numeric zero were checked for a(b+c) = ab+ac.

Result: zero counterexamples in this finite exhaustive check.

This is not yet a general proof over all positive magnitudes. A proof should be written before claiming unrestricted distributivity. A likely proof route is that multiplication by a fixed signed magnitude scales all magnitudes by the same positive factor and permutes the three sign labels, preserving magnitude comparison and cancellation.

### 4.4 Algebraic conclusion

Under these working rules:
- multiplication is associative;
- finite left-distributivity passes on the declared bounded domain;
- addition is not associative.

Thus this structure is not a ring under these operations. Any algebraic classification must state its axioms and domain explicitly.

## 5. Three directions as cube roots of unity

A separate geometric representation uses:

1, ω, ω², where ω = exp(2πi/3),

with ω³ = 1 and 1 + ω + ω² = 0.

These are three unit directions separated by 120 degrees. Their vector sum is zero.

Important: ordinary complex addition is not the same operation as the magnitude-dominance addition in Section 2. The sum 1+ω is not one of the original three unit rays. The complex plane permits resultant vectors in other directions.

Therefore the cube-root representation is a valid geometric embedding of three directions and a valid equilibrium example, but it does not validate the working PLEC addition table.

## 6. Candidate Ω × PLEC architecture

1. State layer: the three labels +, −, |, with magnitudes or vector amplitudes explicitly typed.
2. Interaction layer: declared addition, multiplication, coupling, or graph-update rules.
3. Boundary layer: Ω₀, once formally defined, evaluates a declared boundary/transition condition.
4. Memory layer: optional retention of a prior state with a specified decay or expiry rule.
5. Feedback layer: optional influence of a state on subsequent transitions or graph edges.
6. Aggregate layer: groups, components, cycles, or higher-level structures derived from the lower-level graph.

Do not silently identify a state label with a physical force, a graph component with a physical object, or a zero resultant with absence.

## 7. Graph-dynamics hypotheses — not results

- H1: a third state can arise from interactions of initially binary states without being seeded initially.
- H2: memory can increase the lifetime of the third state relative to a no-memory control.
- H3: local feedback can create connected third-state components beyond matched random seeding.
- H4: a lower-level third-state structure can alter transition conditions at a higher level.
- H5: effects depend on topology, degree distribution, modularity, and update schedule.

### Required controls

- no-third-state / no-birth control;
- matched-rate random-seeding control;
- shuffled-state or shuffled-memory control where applicable;
- identical initial graphs and binary states across paired arms;
- multiple independent seeds;
- synchronous and asynchronous updates;
- fixed stopping rule and preregistered metrics.

### Required metrics

At minimum: final fraction of | nodes; time to first |; lifetime of each | episode; largest connected component; component-size distribution; transition rate by local neighborhood; consensus/fragmentation; sensitivity to graph size and topology; effect size and uncertainty across seeds.

A third state appearing is not sufficient evidence of organization. Organization requires a preregistered structural measure and comparison against matched controls.

## 8. Audit of graph-simulation numbers previously stated in chat

Earlier assistant messages reported:
- 120-node graph runs with 25%, 9.2%, and 42.5% third-state comparisons;
- a later 0.1%–0.4% comparison;
- a subsequent feedback result of 6.3% and 15.2%;
- a sweep over memory durations and feedback thresholds.

These values are **not accepted as executed experimental results** in this repository. No corresponding source runner, complete parameter manifest, random seeds, raw outputs, or execution log was available to reproduce them during this audit. They are preserved only as prior conversational claims, not evidence. Do not cite them, compare them statistically, or use them to support H1–H5.

The next graph study must be preregistered and executed from a committed runner, with raw machine-readable outputs and a separate audit report.

## 9. Preregistered next study: Ω × PLEC Graph 001

**Hypothesis:** a formally specified Ω-boundary transition rule, combined with persistence or feedback, may generate connected third-state structures more often than matched random seeding.

**Null:** conditional on the same number and timing of third-state births, Ω-boundary placement has no advantage over random placement on the primary structural metrics.

Experimental arms:
A. Binary baseline; third state disabled.  
B. Boundary-only birth; no memory and no feedback.  
C. Boundary birth + finite memory.  
D. Boundary birth + feedback.  
E. Matched random-birth control.  
F. Shuffled-boundary / shuffled-memory controls.

Design requirements:
- implement and unit-test the transition rule first;
- fix topology families and graph sizes before execution;
- use paired initial conditions across arms;
- register seeds and parameter grid;
- define synchronous/asynchronous updates;
- set a fixed horizon and stopping rule;
- store per-seed raw outputs as JSON or CSV;
- report all runs, including failed or degenerate runs;
- compare against random controls using preregistered metrics;
- do not promote a result to a universal law.

Promotion gate: mark a result “Supported in the tested synthetic model” only if the runner is committed and independently rerunnable, all preregistered arms and controls execute, the primary effect exceeds matched random control with uncertainty reported, the effect survives a topology and scale change, and failure regimes are documented.

## 10. Current decision

Retain Ω × PLEC as an exploratory research extension. Do not alter canonical Ω-Math v0.9 or treat PLEC as validated new arithmetic.

Established by this audit:
- the specified magnitude-dominance addition is non-associative on the tested finite domain;
- the specified cyclic multiplication is associative on the tested finite domain;
- finite left-distributivity passed on the declared bounded domain;
- three cube-root directions sum to the zero vector under ordinary complex addition;
- cube-root vector addition and magnitude-dominance PLEC addition are different operations.

Still open:
- primary definition and provenance of PLEC;
- general algebraic proof/classification;
- formal definition of Ω₀;
- reproducible graph simulations;
- emergence, persistence, feedback, and cross-scale claims.

## 11. Method

Define → derive → implement → execute → verify → compare → falsify/support → record.

This record separates definitions, finite executed checks, hypotheses, and unverified prior statements in accordance with the repository research protocol.

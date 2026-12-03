# Ω-Math Extension — Ω-0 Boundary, Reference and Interaction v1.2

**Status:** Canonical research extension / formalization proposal  
**Supersedes:** v1.1 as the current formulation; v1.1 is retained as history.  
**Scope:** typed relational configurations, scoped boundaries, cross-boundary interaction, balance and boundary feedback.

## 1. Purpose and admission boundary

This extension formalizes selected ideas clarified in SYSTEM-FOUNDATION/FACT_PROCESS_RELATION_WHOLE_v1.1.md.

It does not add a primitive value, primitive type, operator, or parser construct to the Ω-Math v0.9 core. It supplies model-level definitions that can be instantiated when a particular system declares its domain, organizational level, reference frame and transition rules.

The core domains remain:

EntityState = {0,1}

RelationState = {−1,+1}

They remain disjoint. Absence of a relation remains absence from the declared relation domain, not a zero-valued relation.

## 2. Scoped reference is not a universal zero

A reference is selected relative to a task and model. A statement that a quantity is zero is incomplete until the quantity, scope, boundary, and convention are declared.

Keep distinct:
1. count-zero within a declared scope;
2. absence of an entity or relation from a declared domain;
3. zero resultant under a declared combination/sign convention;
4. a selected reference or initial condition;
5. a boundary/interface between selected domains;
6. a neutral or transition state, if the model explicitly defines one.

These meanings are not interchangeable. A reference boundary is not automatically the numerical value zero in every variable.

## 3. Boundary as a relational cut

Let a finite relational configuration be C=(E,D_R,R), where each relation has declared source and target entities.

For a selected organizational level, choose a partition:

E = I ⊔ O

where I is the internal domain and O is the external domain relative to that selection.

Define the cross-boundary relation set:

∂_R(I) = { r ∈ D_R | (src(r) ∈ I ∧ dst(r) ∈ O) ∨ (src(r) ∈ O ∧ dst(r) ∈ I) }

This is a derived cut in the declared relational configuration, not a new entity or relation value. For directed models, the orientation of each crossing relation is retained; direction must not be erased by the cut notation.

A model may attach a declared interaction rule to the crossing relations. That rule can permit, block, delay, transform, transmit or reflect influence. Those are model-specific mechanisms, not properties implied by the existence of a cut alone.

The boundary descriptor may be represented as bookkeeping:

B = (I, O, ∂_R(I), κ)

where κ is an optional, explicitly declared rule governing cross-boundary interaction. This tuple is a derived model descriptor, not a new Ω-Math primitive.

## 4. Organizational level and nested boundaries

The same domain may be internal at one level and external at another. A larger system may contain a smaller system, and its boundary may intersect or couple to boundaries of other subsystems.

Accordingly, a boundary is indexed by its selected system and organizational level: B_(L,S), where L identifies the organizational level and S the selected system/scope.

No universal single boundary is assumed. Comparisons between boundaries require compatible declarations of level, scope and relation domain.

## 5. Zero resultant and active interaction

For a model with signed contributions f_i, a zero resultant may be expressed under the declared convention as:

Σ_i f_i = 0

This does not imply:

∀i, f_i = 0

Opposing or otherwise cancelling contributions may remain nonzero. The equation says only that the selected aggregate is zero under the chosen composition rule.

The model must keep separate:
- the resultant;
- the individual contributions and their interaction;
- any separately defined stored-energy or stability measure.

No inference about maximum energy, stability, resilience or recovery follows from a zero resultant alone.

## 6. Boundary feedback and changing configuration

A boundary can be affected by the interactions it regulates. To represent this, declare a joint system state containing the relational configuration and the boundary descriptor:

X_t = (C_t, B_t)

Then declare a transition rule:

X_(t+1) = T(X_t, u_t)

or, for a nondeterministic model:

X_(t+1) ∈ N(X_t, u_t)

A boundary-feedback claim is meaningful only if the transition rule permits interaction across ∂_R(I_t) to alter C_t, B_t, or both, and the altered boundary in turn changes subsequent admissible interactions.

This is a representational pattern, not a universal causal law. Causal interpretation still requires the intervention semantics specified by the core language.

## 7. Whole–part reciprocity

For a system decomposed into parts and relations, the model should retain both directions of dependence:

parts → relations/configuration → whole-level behavior

and

whole-level constraints → admissible part states and relations

This is not a claim that the whole is an extra entity or that it acts independently of its realization. A formal model must identify the variables and dependencies that implement each direction.

The same principle applies to boundary organization: part-level changes may alter a whole-level boundary, while whole-level constraints may change the possible states and interactions of parts.

## 8. Balanced states do not determine one next transition

A balanced aggregate does not select a unique successor. A model may test, among other possibilities:
- internal reorganization of states, roles or relations;
- altered coordination across the selected boundary;
- renewed divergence or incompatibility;
- combinations of these outcomes.

These are candidate outcome classes, not operators or inevitable laws. They become mathematically distinguishable only after observables, transition rules and classification criteria are declared.

## 9. Relation to paths and time

A time-indexed sequence of boundary descriptors, B_0, B_1, ..., B_n, may be recorded as an observed trajectory of a changing boundary. It does not redefine the core PATH object and does not imply that every path is a boundary trajectory.

The sequence supplies order only. Physical duration requires an independently calibrated duration map. A competitive or oppositional interpretation such as “struggle through time” is valid only for a model that explicitly defines such a mechanism.

## 10. Required declarations for a concrete model

Before using this extension in a derivation or experiment, declare:
1. the system and organizational level;
2. the internal and external domains;
3. the relation domain and orientation convention;
4. the boundary cut and any cross-boundary interaction rule;
5. the meaning of every zero-valued quantity;
6. the aggregate/resultant rule, if balance is claimed;
7. the transition rule and admissible inputs;
8. observables that distinguish boundary change from internal reorganization;
9. null model, metrics and negative controls for empirical tests.

## 11. Semantic safeguards

- boundary ≠ entity;
- boundary ≠ relation value;
- boundary cut ≠ material membrane by default;
- absence ≠ zero relation;
- zero resultant ≠ absence of interaction;
- balance ≠ stability or resilience by definition;
- reference ≠ absolute beginning of time;
- ordered boundary trajectory ≠ every possible path;
- interaction ≠ causality without declared intervention semantics;
- whole-level description ≠ an additional independent entity.

## 12. Status and limits

This extension provides definitions and a formalization template for selected relational models. It does not prove that every system has a boundary variable of this form, that boundaries universally regulate exchange, or that Ω-0 is a universal physical law.

The definitions are suitable for model construction. Their explanatory and predictive value remains to be tested against explicit alternatives and empirical observations.

**Evidence class:** Definition / formalization proposal / research hypothesis.  
**Status:** CANONICAL RESEARCH EXTENSION v1.2; no change to primitive domains, operator registry, surface syntax or conformance contract.

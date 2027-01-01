# Ω-Math — A New Language of Mathematics

Ω-Math is an experimental typed mathematical language built from four primitive values with two different roles:

- `0, 1` — states of entities;
- `−1, +1` — states of relations.

The central research question is whether structure, dynamics, memory, geometry, time and higher-order phenomena can be represented or derived from relations between distinguishable entities.

This repository is a formal research program. It does not assume that nature is proven to have this ontology.

## Core distinction

`EntityState ∈ {0,1}`

`RelationState ∈ {−1,+1}`

These are disjoint typed domains. Relation absence is a domain condition, not a third relation value.

## Binary relation encoding audit

An exhaustive finite audit of an equivalent typed-binary encoding is recorded in [`experiments/BINARY_RELATION_ENCODING_AUDIT_001.md`](experiments/BINARY_RELATION_ENCODING_AUDIT_001.md), with a standard-library runner at [`experiments/binary_relation_encoding_audit_001.py`](experiments/binary_relation_encoding_audit_001.py). The audit preserves relation polarity as a typed bit and keeps absence outside the relation-value domain; it does not replace the canonical v0.9 signed notation.

## Unified binary carrier audit

A second exhaustive finite audit tests one shared binary carrier `B={0,1}` with role-typed interpretation for entity and relation fields. The report is [`experiments/UNIFIED_BINARY_CARRIER_AUDIT_002.md`](experiments/UNIFIED_BINARY_CARRIER_AUDIT_002.md), and the standard-library runner is [`experiments/unified_binary_carrier_audit_002.py`](experiments/unified_binary_carrier_audit_002.py). The audit preserves semantic role/type and keeps relation absence outside the relation-value domain. It is an equivalent-encoding result for the tested finite semantics, not a physical ontology claim; canonical v0.9 remains unchanged.

## Minimal object

An elementary Ω-relation is:

`eᵢ —rᵢⱼ→ eⱼ`, where `rᵢⱼ ∈ {−1,+1}`.

A finite configuration is:

`C = (E,D_R,R)`

where `D_R` is the explicit domain of present relations and `R:D_R→{−1,+1}`.

A state may additionally contain explicitly retained variables:

`S=(C,M,X)`.

## Research layers

1. Foundation — entities, relations, distinction, typing.
2. Language — syntax, semantics and operator discipline.
3. Algebra — legal typed operations and relation composition.
4. Structure — paths, cycles, connectivity, boundaries and invariants.
5. Transformation — changes, symmetry, quotient and structural loss.
6. Quantification — transformation costs and derived distance/geometry.
7. Dynamics — transition, order and causality.
8. Memory — retained state with demonstrated functional effect.
9. Emergence — validated higher-level organization.
10. Self-reference / consciousness — explicit hypothesis layers, never primitives.

## Working chain

`distinction → relation → configuration → structure → path → transformation → invariant → equivalence → quotient → metric candidate → dynamics → memory → self-model → feedback → emergence`

This is a research decomposition, not a theorem.

## v0.9 canonical closure

The v0.9 frontier pass closes the remaining **language-design** gaps while preserving explicit boundaries around mathematics not yet derived and physical interpretation.

Canonical integration records:

- `FRONTIER_CLOSURE_v0.9.md` — frontier decisions.
- `STATUS_v0.9.md` — current status.
- `V09_SYNCHRONIZATION_AUDIT.md` — canonical/legacy synchronization map.
- `QUOTIENT_GEOMETRY_CONDITIONS.md` — conditions for quotient-induced distance.
- `WORK_COMPLETION_STANDARD_v1.0.md` — mandatory completion and final-verification protocol.

Path concatenation is the primary sequential operation:

`P ⧺ Q`.

Exact path equality is admitted as representation identity. The empty path is the identity for path concatenation. Primitive relation composition, relation identity and relation inverse remain non-primitive.

Finite-horizon behavioral equivalence extends to infinite horizon by:

`s≈∞s' ⇔ ∀h∈ℕ₀, s≈ₕs'`.

Nondeterministic successor sets are first-class, while branching equivalence is parameterized by explicitly declared task semantics.

## Reference textual language

The semantic core and concrete textual surface are deliberately separated. `LANGUAGE_SPEC.md` remains the canonical semantic specification for v0.9; `LANGUAGE_SYNTAX_v1.0.md` fixes the reference textual grammar.

The reference parser supports entity and signed-relation declarations, explicit empty paths, node-defined non-empty paths, path concatenation, and queries for incidence, entity distinction, sign summary, cycles and exact path equality.

The parser is intentionally strict: ambiguous parallel relations in a node-defined path are rejected instead of silently selecting one; singleton paths are rejected and empty paths must use `epsilon(entity)`.

The machine-readable operator inventory is `omega_math/operator_registry.py`. The runtime/IR boundary is documented in `LANGUAGE_RUNTIME_BRIDGE_v1.1.md`; IR v1.1 provides a validated in-memory `CALL` bridge for runtime operators whose operands are executable rules, predicates or dynamics.

This is intentional: runtime availability does not automatically imply textual syntax. A future textual encoding must be declarative, typed and lowerable to validated IR rather than serializing arbitrary Python.

## Offline conformance

The repository includes `tools/conformance.py`, an independent deterministic conformance runner that requires neither network access nor GitHub Actions nor pytest.

From the repository root:

```text
python tools/conformance.py
python tools/conformance.py --json
```

The runner checks, among other things:

- canonical operator registry uniqueness and runtime symbol coverage;
- the boundary between textual surface syntax and `CALL`-backed runtime operators;
- typed entity/relation domains and empty-path identity;
- IR validation and `CALL` execution;
- parser behavior, including rejection of ambiguous parallel relations and singleton non-empty paths;
- representative runtime operators and rejection of unknown operators.

`PASS` means every declared conformance probe passed. `FAIL` means the implementation contradicted a probe. `INVALID` means the runner itself could not establish a valid execution environment.

This runner is a local verification layer; it does not replace the broader experimental and mathematical verification records.

## Reduction principle

For a task `F` and reduction `Q`, behavior/task sufficiency requires:

`Q(x)=Q(y) ⇒ F(x)=F(y)`.

If this implication fails, the reduction is information-losing for that task. **Compression is not equivalence.**

## Transformation-derived geometry

For admissible transformations `𝒯(S,S')` with declared cost `c`, define the candidate distance:

`d_c(S,S') = inf{c(T):T∈𝒯(S,S')} .`

A metric is accepted only when its axioms follow for the declared domain and transformation family. Quotient-induced distance is additionally conditional; it is not automatically a pseudometric for an arbitrary equivalence relation.

This is a mathematical construction, not a derivation of physical space.

## Mathematical extensions

- `extensions/RELATIONAL_GEOMETRY_POLARITY_PROJECTION_v1.0.md` — formal bridge for polarity, sinusoid/circle/helix projections, cycle vs spiral, multiscale mappings, relational geometry, feedback and the provisional tuple `G=(R,B,S,T,M,P,V)`; conceptual status, no core changes.
- `experiments/run_whole_part_memory_exploratory_001.py` and `experiments/WHOLE_PART_MEMORY_EXPLORATORY_001.md` — 2×2 exploratory model comparing macro feedback and retained relational memory; 100 seeds per condition, 400 records; memory benefit not demonstrated, no confirmatory claim.
- `experiments/WHOLE_PART_MEMORY_PROTOCOL_002.md`, `experiments/run_whole_part_memory_protocol_002.py`, and `experiments/WHOLE_PART_MEMORY_PROTOCOL_002_SMOKE_AUDIT_001.md` — preregistered follow-up with endogenous graph partitions, functional/shuffled/no-memory controls and perturbation recovery; circular Brier endpoint withdrawn, connectedness guard added; local 24-run smoke probe passed, exact stored-runner execution still pending.
- `experiments/OMEGA_ZERO_WHOLE_PART_FULL_RUN_001.md` — full 400-seed Ω-0 endogenous-boundary run (40,000 condition-block rows) and 100-seed × 7-arm combined whole–part/memory/boundary-feedback run (700 runs); reports primary contrasts, eligibility, fragmentation and limitations. Boundary feedback changes the declared toy-model recovery metric; incremental aligned-memory benefit over boundary-only is not demonstrated; no spontaneous-boundary or universal-law claim.

The v0.9 core is closed for its declared minimal typed-language domain. New mathematical results from Ω-Lab are integrated as **extensions**, not silently promoted into primitives.

Canonical extension register:

- `extensions/O_ZERO_BOUNDARY_REFERENCE_PRINCIPLE_v1.2.md` — scoped reference, relational boundary cuts, zero resultant, boundary feedback and organizational levels; formalization template, not a new primitive.
- `extensions/O_ZERO_REFERENCE_SPACE_AND_DIMENSION_v1.0.md` — dimension-aware zero claims; distinguishes scalar/vector cancellation, displacement/path, geometric measure, chain cycles, projection and reference-space structure; research framework, not a new primitive or physical law.
- `extensions/O_ZERO_INVARIANTS_AND_DIMENSION_v1.0.md` — preservation and loss of zero, displacement, length, measure, closure and cycles under origin changes, coordinate maps, embeddings and projections; conditional invariance protocol.
- `experiments/O_ZERO_BRIDGE_INVESTIGATION_001.md` — explicit comparison of graph cycles, partition cuts, chain-complex cycles and dynamic feedback; finite checks, counterexamples and conditions for boundary-driven structural change.
- `experiments/O_ZERO_ADAPTIVE_BOUNDARY_SIM_001.md` — exploratory adaptive-voter simulation comparing fixed topology, random-target rewiring and boundary-conditioned rewiring; includes limitations and confirmatory controls.
- `experiments/O_ZERO_CONFIRMATORY_PROTOCOL_001.md` — preregistered design for an endogenous graph-derived boundary test with matched degree-preserving controls, shuffled-boundary controls, predictive endpoints and explicit falsification gates; full 4-setting × 100-seed execution is recorded in `OMEGA_ZERO_WHOLE_PART_FULL_RUN_001.md`.
- `experiments/run_o_zero_confirmatory_001.py` — A–E implementation for graph-derived Fiedler partitions and matched degree-preserving edge-swap controls; self-test passed. Full-run report documents the optimized faithful local execution method and its source-fidelity boundary.
- `experiments/analyze_o_zero_confirmatory_001.py` — seed-level paired analysis of informative blocks, bootstrap confidence intervals, sign-flip permutation tests and Holm correction for the two primary contrasts.
- `experiments/O_ZERO_CONFIRMATORY_RUNNER_SMOKE_AUDIT_001.md` — development smoke audit and implementation limits; no confirmatory data or scientific conclusion.

- `extensions/CONSERVATION_AND_OPERATOR_SELECTION.md` — positive quadratic conservation and metric-skew operator selection.
- `extensions/SPECTRAL_RELATIONAL_DYNAMICS.md` — spectral classes and dynamical mode taxonomy.
- `extensions/LOCAL_RELATIONAL_PROPAGATION.md` — local graph propagation and dispersion.
- `extensions/DISSIPATION_VS_CONSERVATION.md` — conservative, dissipative and unstable operator classes.
- `extensions/RELATIONAL_CIRCULATION.md` — oriented cycles, circulation and feedback.
- `extensions/VECTOR_RELATIONAL_OPERATORS.md` — conditional curl-sector selection in a restricted isotropic first-order class.
- `extensions/SCALE_AND_TIME.md` — separation of ordinal succession, dimensionless interval and physical duration.
- `extensions/TWO_FIELD_COUPLED_VECTOR_SYSTEM.md` — two-field transverse system selected by locality, isotropy and positive quadratic conservation within the declared class.
- `extensions/TWO_FIELD_COUPLING_AUDIT.md` — executed numerical consistency audit of the two-field reduction.
- `extensions/VARIATIONAL_HAMILTONIAN_AUDIT.md` — Hamiltonian/variational structural audit, including pairing and operator-adjointness conditions.
- `extensions/BOUNDARY_FLUX_AND_GLOBAL_CONSERVATION.md` — finite-domain boundary-flux condition for global conservation.
- `extensions/TRANSVERSE_CONSTRAINT_AND_POISSON_AUDIT.md` — invariant transverse sector, longitudinal zero modes and Poisson degeneracy.
- `extensions/REDUCED_TRANSVERSE_SYMPLECTIC_THEOREM.md` — conditional nondegeneracy after explicit transverse and zero-mode reduction on `T³`.
- `extensions/MATHEMATICAL_EXTENSION_STATUS_v1.2.md` — status after the Hamiltonian and transverse-constraint gates.
- `extensions/MATHEMATICAL_EXTENSION_STATUS_v1.3.md` — canonical status after the reduced transverse symplectic gate.

The current mathematical bridge is:

`local distinction → local relation → operator → conservation/constraint → spectrum → mode → propagation → field structure`.

The two-field gate is closed conditionally: after positive field-space normalization, the minimal nontrivial transverse sector has the form

`∂t E = ω curl B`

`∂t B = -ω curl E`.

The Hamiltonian audit establishes that the full operator is skew-adjoint because field-space `J` is skew while spatial curl is self-adjoint under the admissible L2 pairing. Global conservation on finite domains depends on boundary flux.

The transverse condition is not derived: divergence is conserved, so divergence-free data define an invariant sector while longitudinal components remain zero-frequency modes. The unrestricted Hamiltonian/Poisson operator is generally degenerate because curl has a kernel.

Under the explicit reduced domain `T³ + transverse nonzero Fourier sector + ω ≠ 0`, curl is invertible and the two-field Hamiltonian operator becomes nondegenerate, yielding a conditional symplectic operator representation. This does not automatically generalize to arbitrary domains or topologies.

These are mathematical selection and structural results within restricted classes, not derivations of Maxwell theory or electromagnetism.

Every arrow is conditional on explicitly declared mathematical assumptions. No extension is a claim that physical laws have been derived.

## Ω-0 research trail

The current dimension-aware Ω-0 research sequence is:

1. `extensions/O_ZERO_BOUNDARY_REFERENCE_PRINCIPLE_v1.2.md` — scoped reference, relational cuts and boundary feedback.
2. `extensions/O_ZERO_REFERENCE_SPACE_AND_DIMENSION_v1.0.md` — declare the space, dimension, structure, reference, object and observable before interpreting zero.
3. `extensions/O_ZERO_INVARIANTS_AND_DIMENSION_v1.0.md` — determine which properties survive admissible transformations and which are representation-dependent.
4. `experiments/O_ZERO_INVARIANCE_CHECK_001.md` — executed exact finite checks for origin translation, cancellation, scaling, reflection and projection.
5. `experiments/O_ZERO_BRIDGE_INVESTIGATION_001.md` — executed finite structural comparison of graph cycles, partition cuts, chain cycles and feedback, including counterexamples and a conditional state/graph co-evolution model.
6. `experiments/O_ZERO_TYPED_ZERO_AUDIT_001.md` and `experiments/typed_zero_audit_001.py` — executed 10-check typed-zero audit distinguishing additive identity, cancellation, absent relations, zero observables, operator kernels, chain cycles, projection collapse and empty vs closed paths.
7. `experiments/O_ZERO_POTENTIAL_DISTINCTION_001.md` and `experiments/o_zero_potential_distinction_001.py` — finite model distinguishing zero current activity from a nonempty set of admissible future transitions (latent possibility) and from a terminal state.
6. `experiments/O_ZERO_ENDOGENOUS_BOUNDARY_MEMORY_001.md` — exploratory 100-seed × 3-arm test of interaction-history-based rewiring against no-memory and shuffled-memory controls; no reliable aligned-memory advantage or stable endogenous-boundary effect was demonstrated.

Check 001 passed all six preregistered mathematical consistency checks. Bridge Investigation 001 confirmed the explicit triangle graph-to-chain mapping, counterexamples separating cuts from cycles, and scalar feedback cases with decay, oscillation and divergence. These are standard mathematical consequences in declared examples, not evidence of a new physical law.

Adaptive Boundary Simulation 001 is an exploratory 50-seed toy-model comparison. Boundary-conditioned rewiring eliminated discordant edges and fragmented the graph; the random-target control also nearly eliminated discordance but required more successful rewires on average. This is consistent with state-homophilic adaptive rewiring and is not evidence of a new Ω-0 mechanism. The comparison is not preregistered and does not use an independently measured boundary.

The full preregistered Ω-0 design has now been executed across all four graph settings and 100 seeds per setting; see `experiments/OMEGA_ZERO_WHOLE_PART_FULL_RUN_001.md`. Three settings met the informative-seed threshold; N=128, k=8 did not (4/100 eligible). The result supports the control utility of an explicitly graph-derived boundary under boundary-directed rewiring, not spontaneous boundary emergence. The combined whole–part experiment found a strong boundary-feedback effect on its declared recovery metric, but no incremental aligned-memory benefit over boundary-only. The stored Whole–Part Protocol 002 runner remains defective and its historical protocol has not been executed. A clean-checkout execution of the exact Ω-0 runner remains a separate reproducibility gate.


Endogenous Boundary Memory 001 is a completed exploratory negative/inconclusive result: the inferred spectral partition was measured after the fact, not supplied to the update rule; aligned memory was statistically indistinguishable from shuffled memory on the reported structural measures. The initial ring-backbone graph already contained structure, so this is not a test from a structureless substrate. Do not promote this mechanism into SPACE as validated self-organization.

Typed Zero Audit 001 passed all 10 finite checks. It reinforces the Ω-0 rule that every zero claim must declare its typed object, domain/codomain, operation or map, reference and scope. A zero output does not by itself imply an absent or zero input structure. This is a consistency audit, not a new primitive or universal law.

Potential is tracked as a separate research line: zero current activity can coexist with admissible future transitions, but this depends on the declared state space, transition rule and constraints. It is not inferred from the numeral zero alone and is not identified with physical energy.

The operator/boundary follow-up is recorded in:
- `experiments/OMEGA_OPERATOR_MATRIX_DYNAMIC_BOUNDARY_AUDIT_001.md` — executed finite incidence/block-operator audit in 2D/3D/4D, kernel decomposition, orthogonal basis-change check, coarse aggregation, and exploratory boundary-conditioned dynamics.
- `experiments/omega_operator_matrix_dynamic_boundary_audit_001.py` — NumPy runner for the matrix checks and 100-seed synthetic boundary-feedback comparison.

The block operator is `O = [[0, Bᵀ], [B, 0]]`, where `B` is an oriented graph incidence matrix. For a connected graph, `ker(O) = ker(B) ⊕ ker(Bᵀ)`: one constant vertex mode plus the cycle-flow space. This is a typed finite-graph construction, not a universal zero operator. The exploratory dynamic-boundary model shows model-specific functional sensitivity only; it does not establish spontaneous boundary emergence or a physical law.

A follow-up covariance and boundary-definition sensitivity audit is recorded in:
- `experiments/OMEGA_OPERATOR_COVARIANCE_BOUNDARY_THRESHOLD_AUDIT_002.md` — non-orthogonal similarity checks and a 100-seed boundary-threshold sweep.
- `experiments/omega_operator_covariance_boundary_threshold_audit_002.py` — reproducible NumPy runner.

The follow-up preserves the distinction between invertible coordinate changes (operator similarity) and non-injective projections (information loss). It also shows that the synthetic boundary-feedback result depends on the operational boundary threshold; no universal boundary mechanism is inferred.

A cross-dimensional boundary-feedback probe is recorded in:
- `experiments/OMEGA_OPERATOR_MULTIDIM_BOUNDARY_SIM_003.md` — 2D, 3D and 4D periodic-grid simulations with aligned-boundary, shuffled-boundary and no-boundary controls.
- `experiments/omega_operator_multidim_boundary_sim_003.py` — reproducible NumPy runner (100 initial-noise seeds per arm and dimension).

In the declared toy models, damping diffusion across the currently detected sign cut preserved a nonempty interface relative to the two controls. The initial states already contained two domains, so this does not establish spontaneous boundary emergence.

A further random-initial-field probe is recorded in:
- `experiments/OMEGA_OPERATOR_ENDOGENOUS_BOUNDARY_PROBE_004.md` — 2D/3D/4D runs with no prescribed initial partition or external forcing; sign boundaries are inferred from random initial states and compared under aligned, shuffled and unrestricted coupling.
- `experiments/omega_operator_endogenous_boundary_probe_004.py` — reproducible NumPy runner (100 seeds per arm and dimension).

The aligned-boundary arm preserved substantially more sign-cut edges than both controls in this declared bistable reaction-diffusion model. The initial random field already contains distinctions, and the rule explicitly reduces cross-boundary diffusion; this is not evidence of boundary emergence from a perfectly uniform state or of a universal law.


A fifth falsification audit removes the bistable reaction term and external forcing:
- `experiments/OMEGA_OPERATOR_DIFFUSION_ONLY_BOUNDARY_AUDIT_005.md` — diffusion-only comparison across 2D/3D/4D periodic grids, four boundary conductances, 100 seeds per cell, paired bootstrap intervals and sign-flip tests.
- `experiments/omega_operator_diffusion_only_boundary_audit_005.py` — reproducible NumPy runner with boundary-weight sweep and time-course outputs.

Audit 005 finds that boundary-conditioned diffusion still delays sign-boundary loss in the tested finite models without bistable reaction. At boundary conductance 1, aligned and unrestricted diffusion coincide. The result is state-dependent diffusion feedback, not autonomous boundary creation or a physical-law claim.

## Method

`define → derive → implement → execute → verify → compare → falsify → record`

Every serious claim states its status: Definition, Derivation, Executed, Supported, Hypothesis, Theorem, Counterexample, or Rejected.

## Completion rule

Work is not considered `DONE` merely because the main change has been implemented.

The required sequence is:

`make → write → reread → verify → synchronize → validate → self-contain → declare DONE`

In compact form:

`DONE = IMPLEMENTED + WRITTEN + VERIFIED + SYNCHRONIZED + SELF-CONTAINED`

The actual stored artifact must be reread after the final write. Empty definitions, placeholders, broken references, stale indexes, unverified claims, or information required only from the conversation prevent a `DONE` status.

The full process standard is `WORK_COMPLETION_STANDARD_v1.0.md`.

## Important rules

Ω-Math must not become a new notation for old mathematics by assumption.

Do not silently identify:

- entity state with relation state;
- absence with a relation value;
- path with a scalar;
- observation with identity;
- stability with emergence;
- correlation with causality;
- connectivity with physical space;
- transformation irreversibility with physical irreversibility;
- transformation cost with physical energy;
- transition count with physical duration.

## Current boundaries / research frontiers

The formal language is closed for its declared domain. The following remain external, conditional, or open research layers:

- unrestricted primitive relation collapse;
- rich/task-independent path equivalence;
- general quotient geometry without compatibility assumptions;
- probability;
- physical time;
- physical energy;
- physical ontology;
- task-independent emergence;
- causal self-model;
- independent physical predictions;
- general bounded-domain symplectic reduction;
- Hodge/topological harmonic sectors;
- full infinite-dimensional functional-analytic domain specification;
- canonical/unique variational formulation;
- broader textual surface coverage for the semantic operator inventory.

The mathematical extensions add conditional operator, spectral, propagation, Hamiltonian and scale results without removing these boundaries.

## Repository structure

See the canonical documents, mathematical extensions and experiment records in the repository. v0.8 closure documents are retained as historical records; v0.9 documents define the core frontier status; `extensions/` contains post-closure mathematical structures and results.

## Status

**Ω-Math v0.9 — formally complete as a minimal typed relational language for its declared domain, with a registered and audited mathematical extension layer v1.3, a fixed reference surface syntax v1.0, an implemented language-runtime bridge v1.1, and an independent offline conformance runner.**

This is not a claim of universal mathematical completeness or a completed physical theory.


## Structural role recovery audit

A third finite audit tests whether entity/relation roles can be recovered from unlabeled incidence structure, and whether a flat binary payload identifies semantic role. The report is [STRUCTURAL_ROLE_RECOVERY_AUDIT_003.md](experiments/STRUCTURAL_ROLE_RECOVERY_AUDIT_003.md), with a standard-library runner at [structural_role_recovery_audit_003.py](experiments/structural_role_recovery_audit_003.py). It demonstrates a four-cycle incidence counterexample where the two role classes are interchangeable until one role is anchored. This is a formal identifiability result; canonical v0.9 remains unchanged.


## Structural class discovery audit

A fourth finite audit tests whether unlabeled incidence patterns can be partitioned into stable structural classes using iterative color refinement and bipartite decomposition. The report is [STRUCTURAL_CLASS_DISCOVERY_AUDIT_004.md](experiments/STRUCTURAL_CLASS_DISCOVERY_AUDIT_004.md), with a standard-library runner at [structural_class_discovery_audit_004.py](experiments/structural_class_discovery_audit_004.py). It finds structural classes in an irregular incidence graph, preserves the two-way semantic ambiguity without an anchor, retains the symmetric four-cycle as a limitation control, and rejects a triangle as non-bipartite. Canonical v0.9 remains unchanged.


## Ω-005 self-organization audit

A fifth simulation tests whether local similarity-guided rewiring can organize a random network into detectable communities from 16-bit activity signatures, without supplying semantic role labels or hidden group labels to the rewiring rule. It includes random-rewiring and no-group-signal controls, spectral partition evaluation, and a 10% edge-deletion/recovery test. The executed protocol and results are in [OMEGA_SELF_ORGANIZATION_AUDIT_005.md](experiments/OMEGA_SELF_ORGANIZATION_AUDIT_005.md), with the runner at [omega_self_organization_audit_005.py](experiments/omega_self_organization_audit_005.py). The result supports this mechanism only in the tested synthetic setup; it does not establish emergence from information-free bits or a universal Ω law.


## Ω-006 endogenous correlation audit

A sixth simulation starts from independent random binary node states and a random graph, with no supplied prototypes, group labels, or correlated input signals. It compares adaptive state-dependent edge memory, fixed local interaction, and an uncoupled random-state null. Across 40 seeds, adaptive memory generated strong edge agreement and near-global collective order. The result supports endogenous correlation in this finite model, not emergence of semantic roles or a universal law. See [OMEGA_ENDOGENOUS_CORRELATION_AUDIT_006.md](experiments/OMEGA_ENDOGENOUS_CORRELATION_AUDIT_006.md) and [omega_endogenous_correlation_audit_006.py](experiments/omega_endogenous_correlation_audit_006.py).


## Ω-007 adaptive binary community audit

A seventh finite simulation tests the balance between state copying and adaptive edge rewiring in an initially connected random graph with independent random binary node states. It compares consensus-dominant and rewiring-dominant regimes, plus mutation controls. The report is [OMEGA_ADAPTIVE_BINARY_COMMUNITY_AUDIT_007.md](experiments/OMEGA_ADAPTIVE_BINARY_COMMUNITY_AUDIT_007.md), and the NumPy runner is [omega_adaptive_binary_community_audit_007.py](experiments/omega_adaptive_binary_community_audit_007.py). Results support plural internally coherent components in the tested adaptive-voter setup; this is not a universal-law or novelty claim. Canonical v0.9 remains unchanged.


## Ω-008 boundary integrity and recovery audit

A finite 30-seed experiment compares interface-only information exchange with direct cross-boundary core-state coupling between two initially organized modules. It also tests post-damage reconnection using current binary-state similarity, without hidden module labels or the deleted-edge list. The executed results and limitations are recorded in [OMEGA_BOUNDARY_INTEGRITY_RECOVERY_AUDIT_008.md](experiments/OMEGA_BOUNDARY_INTEGRITY_RECOVERY_AUDIT_008.md), with a NumPy runner at [omega_boundary_integrity_recovery_audit_008.py](experiments/omega_boundary_integrity_recovery_audit_008.py). The result supports a limited interface/core separation hypothesis in this synthetic setup; it is not a universal law. Canonical v0.9 remains unchanged.


## Ω-009 adaptive boundary gate audit

A 30-seed finite experiment compares adaptive versus fixed information permeability around an explicitly supplied coherent internal anchor, with an unstructured-anchor control. The adaptive gate becomes selective based on similarity between incoming signals and internal memory. The report is [OMEGA_ADAPTIVE_BOUNDARY_GATE_AUDIT_009.md](experiments/OMEGA_ADAPTIVE_BOUNDARY_GATE_AUDIT_009.md), with a NumPy runner at [omega_adaptive_boundary_gate_audit_009.py](experiments/omega_adaptive_boundary_gate_audit_009.py). The result supports adaptive gating in this synthetic setup, but does not demonstrate spontaneous emergence of the core or boundary. Canonical v0.9 remains unchanged.


## Ω-010 identity adaptation audit

A 50-seed finite simulation compares rigid, fully open, and adaptive candidate-memory policies under an environment schedule p0 → p1 → p0, plus an unstructured random-noise control. The adaptive policy keeps novel coherent inputs in candidate memory until eight mutually coherent observations justify promotion. Results and limitations are in [OMEGA_IDENTITY_ADAPTATION_AUDIT_010.md](experiments/OMEGA_IDENTITY_ADAPTATION_AUDIT_010.md), with a NumPy runner at [omega_identity_adaptation_audit_010.py](experiments/omega_identity_adaptation_audit_010.py). This is a tested candidate mechanism, not a universal law. Canonical v0.9 remains unchanged.


## Ω-011 evidence-weighted knowledge revision audit

A 100-seed comparison tests fixed, naive immediate-revision, and evidence-weighted candidate policies under a sustained A→B→A environmental change and a 30-observation transient B burst. The candidate policy requires 40 net supporting observations and a likelihood-ratio threshold of 100 before revising accepted knowledge. Executed results and limitations are in [OMEGA_EVIDENCE_WEIGHTED_REVISION_AUDIT_011.md](experiments/OMEGA_EVIDENCE_WEIGHTED_REVISION_AUDIT_011.md), with a NumPy runner at [omega_evidence_weighted_revision_audit_011.py](experiments/omega_evidence_weighted_revision_audit_011.py). This is a finite synthetic result, not a universal truth-detection method. Canonical v0.9 remains unchanged.


## Ω Evidence Revision v1.0 and Ω-012 provenance audit

Registered [OMEGA_EVIDENCE_REVISION_v1.0.md](specs/OMEGA_EVIDENCE_REVISION_v1.0.md) as a candidate mechanism (not canonical v0.9). Ω-012 tests whether ten reports from one shared causal root are incorrectly counted as ten independent confirmations. The report is [OMEGA_PROVENANCE_INDEPENDENCE_AUDIT_012.md](experiments/OMEGA_PROVENANCE_INDEPENDENCE_AUDIT_012.md), with a NumPy runner at [omega_provenance_independence_audit_012.py](experiments/omega_provenance_independence_audit_012.py). In 5,000 seeds, naive duplicate counting falsely promoted a one-batch shared-root burst in 19.78% of trials; provenance-aware scoring did so in 0%. This is a finite synthetic result, not a general truth detector.


## Ω-013 provenance graph and revision audit

Ω-013 tests directed source lineage, derivative confirmation, contradictory roots, unknown provenance and append-only knowledge revision. A is independent; B is an opposing source; C claims to confirm A but descends from B; D supplies independent observations; E tests revision while retaining prior evidence. In 5,000 synthetic seeds, one root plus ten copies remained one independent root, unknown lineage stayed UNRESOLVED, balanced contradiction stayed UNRESOLVED, and the revision sequence moved from ACCEPT_NOT_H to ACCEPT_H in 79.24% of runs after sixteen new independent observations. See [OMEGA_PROVENANCE_GRAPH_REVISION_AUDIT_013.md](experiments/OMEGA_PROVENANCE_GRAPH_REVISION_AUDIT_013.md) and [omega_provenance_graph_revision_audit_013.py](experiments/omega_provenance_graph_revision_audit_013.py). This validates only the declared synthetic structure, not open-world truth detection. Ω-Math v0.9 remains unchanged.


## Shared binary carrier candidate

The exhaustive finite audit [OMEGA_BINARY_FOUNDATION_EQUIVALENCE_AUDIT_003.md](experiments/OMEGA_BINARY_FOUNDATION_EQUIVALENCE_AUDIT_003.md) tests a shared carrier `B={0,1}` for entity and relation fields, preserving role typing, relation-domain absence, ordered paths, incidence, cycles, concatenation and path polarity summaries. The runner is [omega_binary_foundation_equivalence_audit_003.py](experiments/omega_binary_foundation_equivalence_audit_003.py). The candidate syntax and promotion gate are recorded in [OMEGA_SHARED_BINARY_CARRIER_CANDIDATE_v0.1.md](specs/OMEGA_SHARED_BINARY_CARRIER_CANDIDATE_v0.1.md). This is an equivalent-encoding candidate only: canonical Ω-Math v0.9 and its signed parser remain unchanged pending full runtime/parser/cross-repository differential conformance.


## Binary runtime adapter

A first binary-surface adapter now lowers typed relation bits into the existing signed parser/IR and executes them through the canonical runtime (no parallel evaluator). It accepts relation bits `0/1`, readable path arrows, and `concat Q P R`; invalid/absent relation values remain rejected. See [OMEGA_BINARY_RUNTIME_ADAPTER_001.md](experiments/OMEGA_BINARY_RUNTIME_ADAPTER_001.md), [binary_adapter.py](omega_math/binary_adapter.py), and [test_binary_adapter.py](tests/test_binary_adapter.py). Repository tests have been authored but have not yet been executed in this environment; canonical promotion remains blocked pending local/CI test execution and full conformance.


## Ω × PLEC Graph 001 — exploratory pilot (2026-12-24)

A finite exploratory graph-dynamics pilot compares local mixed-neighborhood birth, four-step persistence, local feedback, and per-arm matched-random placement controls. It covers N=64 and N=128, 100 paired seeds per size, 60 updates, and 1,400 arm-runs. The result is **not preregistered** and does not validate a physical law or canonical Ω mechanism. The most promising provisional effect is increased time-averaged connectedness under TTL=4 persistence; final connected components do not improve over matched controls. See:

- [Pilot report](experiments/OMEGA_PLEC_GRAPH_001_PILOT.md)
- [Runner](experiments/omega_plec_graph_001.py)
- [Summary metrics](experiments/omega_plec_graph_001_summary.json)

Run the committed runner to regenerate per-seed CSV and summary outputs locally. The generated raw CSV is not committed in this revision.


## Ω × PLEC Graph 002 — endogenous conflict-boundary pilot (2026-12-24)

A 72-cell exploratory factorial simulation compares a local conflict-balanced birth rule for `|` against matched-random placement with identical per-step birth counts and TTL. It spans ER-like, small-world and modular topologies; N=64/128/256; TTL=1/2/4/8; synchronous and asynchronous updates; 10 paired seeds per cell (1,440 arm-runs). The mean paired difference in time-sampled largest-component fraction was +0.01368; the effect rose with TTL. The protocol was recorded after execution, so this is not preregistered or confirmatory. The graph is fixed; no edge-growth or physical-law claim is made. See [report](experiments/OMEGA_PLEC_GRAPH_002_REPORT.md), [protocol record](experiments/OMEGA_PLEC_GRAPH_002_PROTOCOL.md), [runner](experiments/omega_plec_graph_002.py), and [summary](experiments/omega_plec_graph_002_summary.json). Raw per-seed CSV was generated locally but is not committed in this revision; it can be regenerated with the runner.
0

## Ω × PLEC Graph 004 — Structural Memory Test (2026-12-24)

An 80-step exploratory simulation with 1,260 arm-runs tests whether locally placed edge changes persist after the state that caused them disappears, and whether those changes affect a later rechallenge phase. It spans ER, small-world and four-community modular topologies; N=64/128; 30 paired seeds per topology-size cell; transient, persistent and feedback rewiring; and matched random controls. All 540 local-vs-random paired comparisons matched birth counts and successful edge-swap counts exactly. During rechallenge, persistent local rewiring exceeded its matched random control by 2.031 percentage points; feedback local rewiring exceeded its matched random control by 2.405 percentage points. These are exploratory toy-model results, not evidence of a universal memory law or physical self-organization. See [report](experiments/OMEGA_PLEC_GRAPH_004_REPORT.md) and [summary](experiments/omega_plec_graph_004_summary.json). Raw CSV remains local and is not committed.

## Ω × PLEC Graph 005 — Structural Memory (2026-12-24)

A 100-step exploratory simulation with 900 arm-runs tests whether edge-weight traces left by prior `|` states affect a later probe after all node states are erased. It spans ER, small-world and four-community modular topologies; N=64/128; 30 paired seeds per topology-size cell; STATIC, local persistent, matched-random persistent, local decaying and matched-random decaying arms. Training birth schedules and per-step edge-update budgets were matched exactly; local and random arms also retained equal total reinforcement mass. The primary paired result (LOCAL_PERSIST minus RANDOM_PERSIST) for time-averaged probe LCC was +0.006684, with 95% t interval [-0.001824, +0.015192], which includes zero. Persistent weights in either placement exceeded STATIC on the time-averaged metric, but final-step LCC showed no reliable persistence advantage. Thus the pilot does not establish that localized structural memory is superior to matched random memory or that the graph autonomously maintains itself. See [report](experiments/OMEGA_PLEC_GRAPH_005_REPORT.md), [runner](experiments/omega_plec_graph_005.py), and [summary](experiments/omega_plec_graph_005_summary.json). Raw CSV is available as a conversation artifact, not committed in this revision.


## Ω × PLEC Graph 006 — Adaptive Structural Memory (2026-12-24)

A 1,680-run exploratory simulation tests whether topology-aligned adaptive edge memory outperforms a shuffled memory map with the same weight distribution and matched update counts. It spans ER, small-world and four-block modular graphs; N=64/128; 40 seeds per topology-size cell; seven arms; two probe phases separated by a 15-step no-birth washout. The primary phase-2 mean-LCC contrast (LOCAL_ADAPTIVE − SHUFFLED_ADAPTIVE) was +0.391 percentage points, 95% paired t interval [−0.356, +1.139], so the primary hypothesis was not confirmed. The secondary final-step LCC contrast was +1.042 pp, 95% interval [+0.359, +1.724], and requires replication. Both adaptive arms exceeded STATIC, but topology-aligned memory did not show a reliable pooled advantage over the shuffled map. The runner separates state and edge-placement random streams and checks matched update counts and memory mass. This is a finite exploratory toy-model result, not a universal law or physical mechanism. See:

- [Protocol](experiments/OMEGA_PLEC_GRAPH_006_PROTOCOL.md)
- [Report](experiments/OMEGA_PLEC_GRAPH_006_REPORT.md)
- [Runner](experiments/omega_plec_graph_006.py)
- [Summary](experiments/omega_plec_graph_006_summary.json)

Raw per-seed CSV is retained as a conversation artifact and can be regenerated with the committed runner; it is not committed in this revision.


## Ω × PLEC Graph 007 — High-Replication Structural Memory Test (2026-12-24)

A 1,800-run high-replication simulation tests whether adaptive edge memory aligned with its local interaction history improves later connectedness relative to a shuffled memory map with the same weight distribution and exactly matched per-step edge-update budgets. It spans ER, Watts–Strogatz small-world and four-block modular graphs; N=64/128; 100 seeds per topology-size cell; STATIC, LOCAL_ADAPTIVE and SHUFFLED_ADAPTIVE arms; two 40-step probe phases separated by a 15-step no-birth washout. The primary phase-2 mean-LCC contrast (LOCAL_ADAPTIVE − SHUFFLED_ADAPTIVE) was +0.705 percentage points, paired t 95% interval [+0.271, +1.139], bootstrap interval [+0.272, +1.141], paired sign-flip p=0.00156 (600 pairs). The effect is heterogeneous: ER is null-like, small-world is positive, and modular results vary by size. LOCAL_ADAPTIVE also generated more births, a possible mediator. This supports a conditional synthetic-model result, not a universal or physical law. See [protocol](experiments/OMEGA_PLEC_GRAPH_007_PROTOCOL.md), [report](experiments/OMEGA_PLEC_GRAPH_007_REPORT.md), [runner](experiments/omega_plec_graph_007.py), and [summary](experiments/omega_plec_graph_007_summary.json). Raw CSV is retained locally as a conversation artifact and is not committed in this revision.


## Ω × PLEC Time / Possibility 001 — Hysteretic hidden-state audit (2026-12-24)

A reproducible 100-ensemble, 12-hysteron Preisach-like simulation tests whether different reachable internal configurations with the same scalar macrostate respond differently to identical future fields. Across 500,000 sampled histories, 12,033 same-macrostate pairs were tested; all had at least one divergent future response on the declared 41-point probe grid. This supports hidden-state aliasing/path dependence of the coarse observable in this synthetic rate-independent model. It does not establish PLEC as a new physical law, and the full internal state is sufficient for deterministic prediction without retaining the raw path. The model does not test rate-dependent kinetics or laboratory measurements. See [protocol](experiments/OMEGA_PLEC_TIME_POSSIBILITY_001_PROTOCOL.md), [report](experiments/OMEGA_PLEC_TIME_POSSIBILITY_001_REPORT.md), [runner](experiments/omega_plec_time_possibility_001.py), [summary](experiments/omega_plec_time_possibility_001_summary.json), [raw ensemble results](experiments/omega_plec_time_possibility_001_ensemble_results.csv), and [manifest](experiments/OMEGA_PLEC_TIME_POSSIBILITY_001_MANIFEST.json).


## Ω × PLEC Time / Possibility 002 — Finite-rate hysteresis (2026-12-24)

A 40-ensemble, 12-hysteron kinetic extension tests coarse-state aliasing and dwell-time dependence. Across 40,000 histories, 64,504 same-coarse-bin configuration pairs were probed; 61,537 (95.36%) showed at least one differing future response. With the same initial state and monotone field path, changing dwell from 0.01 s to 0.2 s changed final summed response by 11.95 on average, while the ideal rate-independent relay control had zero duration effect. This is a synthetic finite-rate hysteron result, not laboratory data and not a PLEC-specific proof. The complete internal mode/relaxation state remains sufficient for deterministic prediction. See [protocol](experiments/OMEGA_PLEC_TIME_POSSIBILITY_002_PROTOCOL.md), [report](experiments/OMEGA_PLEC_TIME_POSSIBILITY_002_REPORT.md), [runner](experiments/omega_plec_time_possibility_002.py), [summary](experiments/omega_plec_time_possibility_002_summary.json), [raw results](experiments/omega_plec_time_possibility_002_ensemble_results.csv), and [manifest](experiments/OMEGA_PLEC_TIME_POSSIBILITY_002_MANIFEST.json).


## Ω / PLEC — Time, Transition and Possibility (mathematical working note v0.1)

A provisional formalization separates observable macrostate (y=G(z)), full internal state (z), input history, dwell duration and the reachable next-state set. It distinguishes history encoded in internal state from raw history archives, and event order from finite physical duration. The note consolidates TIME / POSSIBILITY 001–002 without promoting the hypothesis into canonical Ω-Math or a physical law: [mathematical note](extensions/OMEGA_PLEC_TIME_TRANSITION_POSSIBILITY_MATH_v0.1.md).


## Ω × PLEC Time / Possibility 003 — Adaptive transition-rule test (2026-12-24)

A 300-seed, 24-node synthetic stochastic network experiment (108,000 transitions) compares a fixed full-state transition rule, one-parameter global adaptation, edge-specific relational adaptation, and a true-rule oracle. The true coupling regime follows W0 → W1 → W0 → W2. Relational adaptation lowers prediction error versus fixed W0 by 3.513 percentage points in the changed regime and 3.182 pp in a novel regime, but increases error by 1.894 pp when the original W0 regime returns. This mixed result suggests adaptive relations can track changed rules but do not automatically restore prior rules. The experiment is synthetic, exploratory in its broad hypothesis, and does not establish a physical law or uniquely identify PLEC. Parameter/compute budgets are not matched. See [protocol](experiments/OMEGA_PLEC_TIME_POSSIBILITY_003_PROTOCOL.md), [report](experiments/OMEGA_PLEC_TIME_POSSIBILITY_003_REPORT.md), [runner](experiments/omega_plec_time_possibility_003.py), and [summary](experiments/omega_plec_time_possibility_003_summary.json).


## Ω × PLEC Time / Possibility 004 — Reversible regime retrieval (2026-12-24)

A 300-seed, 24-node synthetic network experiment tests whether a small bank of prior transition-rule snapshots can restore performance when an earlier regime returns. The selector compares stored matrices and the current adaptive matrix using the preceding eight transitions. It improves return-phase prediction over plain edge adaptation by 0.788 percentage points (95% CI [+0.729, +0.847]) but remains 1.130 pp worse than fixed W0. It provides no material gain in changed or novel regimes. This is a partial synthetic result, not a physical law; memory/compute budgets are not matched. See [protocol](experiments/OMEGA_PLEC_TIME_POSSIBILITY_004_PROTOCOL.md), [report](experiments/OMEGA_PLEC_TIME_POSSIBILITY_004_REPORT.md), [runner](experiments/omega_plec_time_possibility_004.py), and [summary](experiments/omega_plec_time_possibility_004_summary.json).


## Ω × PLEC Time / Possibility 005 — Dual-timescale reversible adaptation (2026-12-24)

A 120-seed, 24-node synthetic stochastic network experiment (43,200 transitions) compares fixed baseline rules, single-timescale adaptation, fast and slow adaptive models, and a selector over baseline/fast/slow candidates using the preceding 12 transitions. The selector improves one-step classification error over single-timescale adaptation by 0.261 pp in the baseline phase, 0.987 pp in the changed phase, 1.371 pp on return to the prior regime, and 0.699 pp in a novel regime. It frequently selects the baseline model on return and the fast model in changed/novel phases, but does not fully restore baseline accuracy. This is a conventional model-selection ensemble with greater memory/compute, not a PLEC-specific or physical-law result. See [protocol](experiments/OMEGA_PLEC_TIME_POSSIBILITY_005_PROTOCOL.md), [report](experiments/OMEGA_PLEC_TIME_POSSIBILITY_005_REPORT.md), [runner](experiments/omega_plec_time_possibility_005.py), and [summary](experiments/omega_plec_time_possibility_005_summary.json). Raw CSV is retained as a separate experiment artifact with SHA-256 recorded in the report.


## Ω-ZERO Classifier v0.1

A typed prototype for calculating selected zero conditions without conflating distinct mathematical objects. It covers scalar function roots, zero vectors, zero matrices, balance cancellation and exact cycle closure. The generic zero-set schema is

`Z_F = {x ∈ X | F(x) = 0_Y}`

with finite count `N₀(F;X)=|Z_F|` when the zero set is finite and enumerable.

- [Classifier implementation](experiments/omega_zero_classifier_v0_1.py)
- [Specification, executed checks and limitations](experiments/OMEGA_ZERO_CLASSIFIER_V0_1.md)

The development checks passed 11/11 examples. This is a finite implementation check, not a proof of completeness or a universal zero operator. The current abstraction is a typed zero-set schema; a universal Ω operator remains unproven.


## Ω-ZERO v0.2 — Geometry, Topology and Transformation Audit

A standard-library runner executes 17 finite checks covering metric/pseudometric zero, translation, scaling, reflection, degenerate area, path displacement, chain boundary, graph cycle versus cut, projection collapse, singular maps and cancellation. The report records the distinctions and limits; no universal operator is claimed.

- experiments/omega_zero_geometry_topology_audit_002.py
- experiments/OMEGA_ZERO_GEOMETRY_TOPOLOGY_AUDIT_002.md

Recorded local run: 17/17 PASS. This is a finite consistency audit, not a completeness proof or a new theorem.

## Ω-ZERO Registry v0.1

A typed registry prototype records 13 zero-condition classes. Each record declares its object, domain, operator/map, codomain zero or equality condition, reference, scope, invariants, admissible transformations and a counterexample. The standard-library runner validates the registry schema; this does not establish an exhaustive taxonomy or a universal zero operator.

- [Registry runner](experiments/omega_zero_registry_v0_1.py)
- [Registry specification and limits](experiments/OMEGA_ZERO_REGISTRY_V0_1.md)

Recorded local schema validation: 13 records, PASS. Cross-class unification remains unproven.



## Ω-ZERO Cross-Class Test 001

A finite deterministic audit compares selected bridges and non-equivalences across the typed zero registry. It tests 12 cases: vector-to-norm, metric versus pseudometric, displacement versus path length, chain cycles as operator kernels, singular maps, cancellation, measure-zero versus empty, projection loss, function roots, and cycle closure. The local runner passed 12/12. This is a finite consistency audit, not a universal theorem or a complete cross-product over all registry classes.

- [Cross-class runner](experiments/omega_zero_cross_class_test_001.py)
- [Cross-class report and limitations](experiments/OMEGA_ZERO_CROSS_CLASS_TEST_001.md)

Decision: retain typed distinctions. The tested bridges are standard mathematical relationships in declared examples; no universal Ω zero operator is established.


## Ω-ZERO Transformation Composition Audit 001

A 12-check finite deterministic audit tests typed zero-set inverse-image composition, injective versus singular maps, projection information loss, cancellation, path displacement, quotient equality and isometry preservation. The local runner passed 12/12. The result is a finite consistency audit, not a universal zero operator or physical law.

- [Report](experiments/OMEGA_ZERO_TRANSFORMATION_COMPOSITION_001.md)
- [Runner](experiments/omega_zero_transformation_composition_001.py)


## Ω-ZERO Observer Test 001

A finite deterministic audit compares several observation maps on the same source configurations. It distinguishes source zero from observer-relative zero and tests when a family of observers can recover distinctions hidden by a single projection. The runner passes 13/13 checks. This is a finite consistency result, not a universal observer or physical-law claim.

- [Report](experiments/OMEGA_ZERO_OBSERVER_TEST_001.md)
- [Runner](experiments/omega_zero_observer_test_001.py)


## Ω Interaction Geometry Memory Audit 001

A finite deterministic two-dimensional toy model compares unordered second-moment geometry memory with directed transition memory. The runner checks order invariance, chronology sensitivity, response dependence, and observer-relative zero on a nonzero response. The stored runner passes 8/8 checks. This is an algebraic consistency demonstration; memory influence is explicitly built into the response map and does not establish autonomous memory formation, predictive advantage or a physical law.

- [Audit report](experiments/OMEGA_INTERACTION_GEOMETRY_MEMORY_001.md)
- [Python runner](experiments/omega_interaction_geometry_memory_001.py)


## Ω-ZERO Wave / Observer Bridge 001

A finite deterministic audit compares observer-relative zero, real-sum compensation and destructive cancellation of two complex amplitudes. It passed 10/10 local checks. The cases share the typed zero-set schema (Z_F=F^{-1}({0})), but their mechanisms remain distinct: projection kernel, additive cancellation and phase-dependent amplitude cancellation. This is a mathematical bridge, not a quantum-mechanical derivation or physical-law claim.

- [Audit report](experiments/OMEGA_ZERO_WAVE_OBSERVER_BRIDGE_001.md)
- [Python runner](experiments/omega_zero_wave_observer_bridge_001.py)


## Ω-ZERO Wave Observer 002 — Multi-Wave / Multi-Observer Audit

A finite deterministic complex-vector audit tests full multi-wave cancellation, component cancellation, observer-kernel zeros, phase cancellation in one channel, and joint versus redundant observers. The local runner passed 12/12 checks. It demonstrates that component/phase cancellation and observer-relative zero can coexist, while independent observers can expose a residual hidden from one observer. The shared typed zero-set schema remains a classification framework, not a single causal mechanism or quantum derivation.

- [Audit report](experiments/OMEGA_ZERO_WAVE_OBSERVER_002.md)
- [Python runner](experiments/omega_zero_wave_observer_002.py)


## Ω-ZERO General Observer Theorem 001

A finite exact audit formalizes the sum-map kernel and joint-observer kernel for arbitrary finite numbers of contributions and linear observers. The general recoverability criterion is that the joint observer is injective: on the full space, its kernel is trivial (equivalently, its matrix has full column rank); on a declared attainable subspace (U), the exact condition is (U\cap\ker(P^*)=\{0\}). The runner's 12 representative exact checks passed locally. This is standard linear algebra under stated assumptions, not a new theorem or physical-law claim.

- [Audit report](experiments/OMEGA_ZERO_GENERAL_OBSERVER_001.md)
- [Python runner](experiments/omega_zero_general_observer_001.py)


## Ω-ZERO Nonlinear Observer 001

A finite exact audit studies nonlinear observer collisions, zero preimages and domain-restricted recoverability. For an arbitrary observer (P^*:D\to W), exact recovery on (D) is equivalent to injectivity, or equivalently every output fibre contains at most one state. The runner passed 12/12 exact checks. This generalizes the linear kernel criterion conceptually, but is a standard injectivity characterization, not a new theorem; noisy/stable inversion remains a separate question.

- [Audit report](experiments/OMEGA_ZERO_NONLINEAR_OBSERVER_001.md)
- [Python runner](experiments/omega_zero_nonlinear_observer_001.py)


## Ω-ZERO Stability / Robust Observer 001

- Runner: [`experiments/omega_zero_stability_observer_001.py`](./experiments/omega_zero_stability_observer_001.py)
- Report: [`experiments/OMEGA_ZERO_STABILITY_OBSERVER_001.md`](./experiments/OMEGA_ZERO_STABILITY_OBSERVER_001.md)
- Scope: injectivity versus stable reconstruction under measurement noise; lower-Lipschitz bound.


## Ω-ZERO Multi-Observer Stability 001

- Runner: [`experiments/omega_zero_multi_observer_stability_001.py`](./experiments/omega_zero_multi_observer_stability_001.py)
- Report: [`experiments/OMEGA_ZERO_MULTI_OBSERVER_STABILITY_001.md`](./experiments/OMEGA_ZERO_MULTI_OBSERVER_STABILITY_001.md)
- Scope: complementary versus redundant observers; combined identifiability and stability.


## Ω-ZERO Engine v1.0 — Detection and Qualification

First integrated typed detection/qualification prototype. Supports exact and tolerance-qualified zeros, cancellation, vector/matrix zero, metric/pseudometric distinction, determinant zero and observer collisions. Requires structured typed input; unsupported or incomplete cases remain explicitly unclassified.

- [Engine](experiments/omega_zero_engine_v1.py)
- [Specification and limits](experiments/OMEGA_ZERO_ENGINE_V1.md)


## Ω-ZERO Engine v1.1 — automatic detection and multi-observer qualification

The v1.1 prototype adds automatic detection over a finite documented input grammar, keeps competing candidate mechanisms, and compares observer-labelled outputs. It retains dimension/scale metadata without pretending to infer geometry or physical laws from labels. The local deterministic suite passed 19/19 checks.

- [Engine](experiments/omega_zero_engine_v1_1.py)
- [Specification, tests and limitations](experiments/OMEGA_ZERO_ENGINE_V1_1.md)


## Ω-GEOMETRY Observer v0.1 — multi-plane projection audit

A sampled circular helix is projected onto XY, XZ, and YZ planes. The prototype preserves shared parameter correspondence and distinguishes a discarded coordinate from actual collisions on the sampled curve. Local deterministic suite: 13/13 PASS.

- [Engine](experiments/omega_geometry_observer_v0_1.py)
- [Specification and limitations](experiments/OMEGA_GEOMETRY_OBSERVER_V0_1.md)


## Ω-GEOMETRY Observer v0.2 — arbitrary planes and scale windows

Adds orthonormal bases for arbitrary observation planes, orthographic projection, sampled plane sections, and parameter-window comparisons labelled local/middle/global. The 16 deterministic tests passed. The report explicitly limits scale labels to parameter windows and sections to sampled points.

- [Engine](experiments/omega_geometry_observer_v0_2.py)
- [Specification and limitations](experiments/OMEGA_GEOMETRY_OBSERVER_V0_2.md)


## Ω-GEOMETRY Observer v0.3 — continuous cuts and synchronized reconstruction

Adds interpolated segment-plane intersections, synchronized reconstruction from XY/XZ projections with YZ consistency checking, and explicit witnesses of single-projection ambiguity. The 16 deterministic self-tests are included in the runner. The report limits claims to piecewise-linear sampled curves and synchronized views.

- [Engine](experiments/omega_geometry_observer_v0_3.py)
- [Specification and limitations](experiments/OMEGA_GEOMETRY_OBSERVER_V0_3.md)


## Ω-GEOMETRY Observer v0.4 — 4D-to-3D projections

Adds four-dimensional point representations, coordinate projections XYZ/XYW/XZW/YZW, synchronized reconstruction and consistency checks, and orthographic projection onto arbitrary 3D hyperplanes in 4D. The local deterministic test suite passed 15/15 checks.

- [Engine](experiments/omega_geometry_observer_v0_4.py)
- [Specification and limitations](experiments/OMEGA_GEOMETRY_OBSERVER_V0_4.md)


## Ω-GEOMETRY Observer v0.5 — 4D rotations and invariant audit

Adds coordinate-plane rotations in 4D, inverse-rotation checks, norm and pairwise-distance invariants, XYZ projection-change measurement, and local/middle/global parameter windows. The 16 deterministic tests passed locally.

- [Engine](experiments/omega_geometry_observer_v0_5.py)
- [Specification and limitations](experiments/OMEGA_GEOMETRY_OBSERVER_V0_5.md)

## Ω-GEOMETRY Observer v0.6 — orthogonal transforms and observer identifiability

Extends v0.5 with arbitrary compositions of orthogonal 4×4 matrices, determinant/orientation checks, transpose-based inverse recovery, and multiple coordinate observers. A finite audit demonstrates that distinct 4D points can collide under one 3D projection while another observer distinguishes them. The standard-library runner passed 23/23 deterministic checks locally, including order-independent matching of full 4D point sets under a known transform. No physical-observer or global reconstruction claim is made.

- [Engine](experiments/omega_geometry_observer_v0_6.py)
- [Specification, tests and limitations](experiments/OMEGA_GEOMETRY_OBSERVER_V0_6.md)

## Ω-GEOMETRY Observer v0.7 — joint observation and reconstruction

Adds a joint-observer rank/nullity criterion for 4D identifiability, least-squares reconstruction from multiple 3D linear observations, redundant-observer noise probes, and finite point-set matching. The standard-library runner passed 25/25 deterministic checks locally. Full rank establishes uniqueness in the declared noiseless linear model; numerical stability and general nonlinear reconstruction remain open.

- [Engine](experiments/omega_geometry_observer_v0_7.py)
- [Specification, tests and limitations](experiments/OMEGA_GEOMETRY_OBSERVER_V0_7.md)


## Ω-GEOMETRY Observer v0.8 — stable reconstruction and conditioning

Replaces normal-equation reconstruction with Householder QR least squares and adds singular-value/condition-number diagnostics. The local standard-library deterministic suite passed 31/31 checks. For the tested XYZ+XYW coordinate observer pair, the condition number is approximately 1.4142. The singular-value diagnostic is computed through AᵀA and is therefore not a substitute for direct SVD in ill-conditioned cases.

- [Engine](experiments/omega_geometry_observer_v0_8.py)
- [Specification, tests and limitations](experiments/OMEGA_GEOMETRY_OBSERVER_V0_8.md)


## Ω-GEOMETRY Observer v0.9 — near-dependence and noise amplification

A controlled observer family remains full rank for every ε>0 while becoming increasingly ill-conditioned as ε approaches zero. With a fixed 10⁻⁶ perturbation in the weakly observed channel, the reconstruction error rises from 10⁻⁵ at ε=10⁻¹ to 1 at ε=10⁻⁶. At ε=0 the rank falls to 3 and W is unobservable. The standard-library runner contains 15 deterministic checks. This is a synthetic linear-algebra result; singular-value diagnostics via AᵀA have limits for extreme conditioning.

- [Engine](experiments/omega_geometry_observer_v0_9.py)
- [Specification, results and limitations](experiments/OMEGA_GEOMETRY_OBSERVER_V0_9.md)


## Ω-GEOMETRY Observer v1.0 — geometry-aware observer placement

Adds ideal 3D hyperplane observers defined by normals in 4D and a deterministic candidate-grid search for the next observer minimizing the stacked system's condition number. In a controlled near-parallel example, the condition number improves from 20.0748 to 1.72777 after adding the selected observer normal (0,0,0,1). The local standard-library runner passed 21/21 checks. This is a finite-grid numerical design result, not a continuous global optimum or physical sensor validation.

- [Engine](experiments/omega_geometry_observer_v1_0.py)
- [Specification, results and limitations](experiments/OMEGA_GEOMETRY_OBSERVER_V1_0.md)


## Ω-GEOMETRY Observer v1.1 — adaptive sequential observation

Adds a greedy adaptive loop that repeatedly evaluates candidate 4D hyperplane observers, accepts a new observer only when it improves the combined condition number, and stops at a target, observer budget, or minimum relative gain. In the controlled near-parallel case, the condition number falls from 20.0748 to 1.72777 after adding normal (0,0,0,1), reaching target 2.0 in one step. The local standard-library suite passed 22/22 checks. Search is finite-grid and greedy; diagnostics via AᵀA are not direct SVD certification.

- [Engine](experiments/omega_geometry_observer_v1_1.py)
- [Specification, results and limitations](experiments/OMEGA_GEOMETRY_OBSERVER_V1_1.md)



## Ω-GEOMETRY Observer v1.2 — heterogeneous noise and cost-aware selection

Adds observer-specific noise levels and costs, weighted least-squares reconstruction, weighted information diagnostics, and greedy observer selection by minimum-information gain per unit cost. The controlled design example completes rank 3→4 and reduces the condition number to 2.23607 at total cost 2. A deterministic unequal-noise comparison gives reconstruction errors 0.26288 (weighted) versus 0.76035 (unweighted). Local deterministic suite: 28/28 PASS. Noise is assumed independent and isotropic within each observer; the search is finite-grid and greedy, and the Gram-matrix diagnostic has limits under extreme ill-conditioning. No physical sensor validation is claimed.

- [Engine](experiments/omega_geometry_observer_v1_2.py)
- [Specification, results, tests and limitations](experiments/OMEGA_GEOMETRY_OBSERVER_V1_2.md)


## Ω-GEOMETRY Observer v1.3 — full covariance and Monte Carlo validation

Extends observer noise from one scalar variance to a full positive-definite 3×3 covariance matrix, including unequal channel variances and within-observer correlations. Uses Cholesky whitening and generalized least squares; predicts reconstruction covariance as F⁻¹ when the joint design has full rank. The adaptive selector adds a correlated-noise observer and completes rank 3→4 with condition number 1.48507 at total cost 2. A seeded 20,000-trial Gaussian Monte Carlo run gives 1.48% relative Frobenius difference between empirical and predicted covariance. Local deterministic suite: 26/26 PASS. Observer errors are assumed independent across observers; covariance is known and synthetic, and no physical calibration is claimed.

- [Engine](experiments/omega_geometry_observer_v1_3.py)
- [Specification, results, verification and limitations](experiments/OMEGA_GEOMETRY_OBSERVER_V1_3.md)


## Ω-GEOMETRY Observer v1.4 — active information and fault diagnostics

Adds active observer selection by posterior-covariance reduction per cost, leave-one-out predictive Mahalanobis contradiction checks, covariance inflation for flagged observations, and single-observer failure audits. In the controlled design, three observers were added within total cost 4; the final condition number was 1.41421 and posterior covariance trace 0.10250. The design remained rank 4 after any one observer was removed. A seeded 20,000-trial Monte Carlo run gave 1.7336% relative difference between empirical and predicted covariance. Local deterministic suite: 31/31 PASS. Contradiction flags can spread when one bad measurement contaminates leave-one-out estimates; covariance inflation is heuristic, not reliable fault isolation. No physical validation is claimed.

- [Engine](experiments/omega_geometry_observer_v1_4.py)
- [Specification, results, tests and limitations](experiments/OMEGA_GEOMETRY_OBSERVER_V1_4.md)


## Ω-GEOMETRY Observer v1.5 — single-fault hypotheses and robust reconstruction

Adds explicit all-healthy and per-observer single-fault hypotheses. Each candidate fault is excluded from the GLS state estimate; predictive Mahalanobis residuals and a score margin determine whether isolation is justified. In a controlled four-observer test, the injected corruption at observer index 2 was correctly isolated; robust reconstruction recovered the known state to about 1.37×10⁻¹⁵. The four-observer design remained rank 4 after any one observer was removed. A seeded 20,000-trial Monte Carlo run gave 2.2593% relative difference between empirical and predicted covariance. Local deterministic suite: 14/14 PASS. The detector assumes at most one faulty observer and known covariance; multiple faults, real sensor faults and calibrated false-positive/negative rates remain unvalidated.

- [Engine](experiments/omega_geometry_observer_v1_5.py)
- [Specification, results, tests and limitations](experiments/OMEGA_GEOMETRY_OBSERVER_V1_5.md)


## Ω-GEOMETRY Observer v1.6 — bounded multi-fault hypotheses and abstention

Extends v1.5 with explicit healthy, single-fault and two-fault subset hypotheses. The detector scores retained observers only, requires rank-4 reconstruction, checks excluded observers with predictive Mahalanobis residuals, and abstains when evidence is insufficient. Five deterministic checks pass, including one- and two-fault isolation, rank-deficient abstention, and a shared state transition accepted as a new state. Across four seeded synthetic campaigns (1,350 eligible six-observer geometries), exact single-fault isolation was 79.56%, exact two-fault isolation 86.81%, clean false isolation 1.04%, and clean abstention 2.81%. These rates are specific to the declared synthetic distribution and are not physical sensor performance claims. Common-mode bias versus real state change remains unidentifiable from one simultaneous snapshot.

- [Engine](experiments/omega_geometry_observer_v1_6.py)
- [Specification, results, tests and limitations](experiments/OMEGA_GEOMETRY_OBSERVER_V1_6.md)


## Ω-GEOMETRY Observer v1.7 — temporal consistency and drift diagnostics

Adds leave-one-observer-out temporal residuals and classifies transient outliers, persistent contradictions and drift evidence without automatically excluding an observer. A shared state change is treated as a new reconstructed state rather than an individual sensor fault. Four deterministic checks passed. In a seeded 160-trial synthetic campaign, transient outliers were detected in 159/160 cases, linear drift in 160/160, and shared state changes without individual fault candidates in 157/160; clean false persistent-fault flags were 0/160 in this specific setup. These are not calibrated real-world rates. Common-mode bias remains unidentifiable from a real state change without an external reference.

- [Engine](experiments/omega_geometry_observer_v1_7.py)
- [Specification, results, tests and limitations](experiments/OMEGA_GEOMETRY_OBSERVER_V1_7.md)


A sixth audit moves the diffusion-only boundary test from periodic grids to heterogeneous-degree graphs:
- `experiments/OMEGA_OPERATOR_IRREGULAR_GRAPH_BOUNDARY_AUDIT_006.md` — 30-seed exploratory comparison on connected preferential-attachment graphs, including an endpoint-degree-pair-matched null.
- `experiments/omega_operator_irregular_graph_boundary_audit_006.py` — reproducible NumPy runner.

Audit 006 reports higher finite-time sign-boundary retention for the aligned conductance rule than for the degree-pair-matched and unrestricted controls in the tested graph family. It does not test graph rewiring or establish universal boundary emergence.


A seventh audit separates topology adaptation from conductance adaptation:
- `experiments/OMEGA_OPERATOR_ADAPTIVE_TOPOLOGY_REWIRING_AUDIT_007.md` — degree-preserving boundary-aligned rewiring compared with random rewiring matched for successful-swap count and timing, plus frozen topology.
- `experiments/omega_operator_adaptive_topology_rewiring_audit_007.py` — reproducible NumPy runner with connectivity and degree-sequence invariant checks.

Audit 007 reports that the explicitly boundary-aligned rewiring rule reduces sign-disagreeing edges beyond the matched random rewiring control in the tested synthetic graph family. This is a designed adaptive algorithm, not evidence of universal or spontaneous physical self-organization.


A further experiment replaces sign-directed rewiring with a local feature-similarity objective:
- `experiments/OMEGA_OPERATOR_LOCAL_SIMILARITY_REWIRING_AUDIT_008.md` — degree-preserving local-similarity rewiring compared with a successful-swap-count-matched random control and frozen topology.
- `experiments/omega_operator_local_similarity_rewiring_audit_008.py` — reproducible NumPy runner.

In the tested synthetic Barabási–Albert graphs, local similarity rewiring reduced the final sign-boundary fraction relative to both controls. The result is conditional on the chosen local feature and objective; it is not evidence of universal self-organization.


A ninth audit compares local-state, local-memory and multiscale feature scopes for degree-preserving adaptive rewiring:
- `experiments/OMEGA_OPERATOR_LOCAL_MEMORY_MULTISCALE_REWIRING_AUDIT_009.md` — 20-seed exploratory comparison against frozen topology, reporting boundary fraction, state variance and sign entropy.
- `experiments/omega_operator_local_memory_multiscale_rewiring_audit_009.py` — reproducible NumPy runner.

Audit 009 finds that all three adaptive variants retain more finite-time state diversity than frozen topology in the tested synthetic graphs. Multiscale features do not outperform current-only features on the primary boundary endpoint. A clean accepted-swap-count-matched random rewiring null remains an explicit next requirement.


Audit 010 evaluates local memory, two-hop/multiscale features and global spectral connectivity:
- `experiments/OMEGA_OPERATOR_MEMORY_SCALE_GLOBAL_STRUCTURE_AUDIT_010.md` — exploratory 10-seed analysis with memory-duration sensitivity, random degree-preserving matched-count topology control, sign entropy and algebraic connectivity.
- `experiments/omega_operator_memory_scale_global_structure_audit_010.py` — NumPy/NetworkX runner.

The result is deliberately mixed: adaptive local rewiring lowers sign-boundary fraction and retains sign diversity, but it also lowers algebraic connectivity relative to the fixed topology. Memory and multiscale features do not outperform the simple local feature set on the primary boundary endpoint. This motivates a constrained multi-objective operator rather than minimizing local feature distance alone.

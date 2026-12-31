# Ω-ZERO Registry v0.1

**Status:** executed finite schema-validation prototype.  
**Purpose:** classify zero claims without assuming that distinct mathematical zeros are interchangeable.

## Registry record contract

Each entry declares:
1. stable type key;
2. mathematical object;
3. domain or ambient space;
4. operator/map that produces the zero condition;
5. zero element in the codomain (or the equality condition);
6. reference and scope;
7. invariants;
8. admissible transformations;
9. at least one counterexample preventing overgeneralization.

The generic pattern is

`Z_F = F^{-1}(\{0_Y\})`,

where `F:X→Y` and `0_Y` is a specified zero element of the codomain. This is a classification template, not a claim that every zero is the same object or that a universal Ω operator has been derived.

## Registered classes

| Key | Zero condition | Critical distinction |
|---|---|---|
| scalar_root | `f(x)=0` | A root need not be the zero input. |
| zero_vector | `v=0_V` | The zero vector is tied to a vector-space structure. |
| zero_matrix | all entries are zero | A singular matrix need not be the zero matrix. |
| cancellation | sum equals additive identity | Nonzero contributions can cancel. |
| metric_zero | `d(x,y)=0 iff x=y` | Separation is part of the metric axiom. |
| pseudometric_zero | `d(x,y)=0` may hold for distinct points | A pseudometric can identify points only after quotienting. |
| zero_displacement | endpoint difference is zero | A closed path can have positive length. |
| zero_measure | `μ(A)=0` | A measure-zero set need not be empty. |
| chain_cycle | boundary of a chain is zero | A nonzero cycle can have zero boundary. |
| operator_kernel | `T(v)=0_W` | A nonzero input may lie in the kernel. |
| projection_collapse | projected values are equal | Equality after projection does not imply source equality. |
| cycle_closure | start state equals end state | A nonempty closed path is not an empty path. |
| zero_determinant | `det(A)=0` | Singularity does not mean every matrix entry is zero. |

## Execution

Run from the repository root:

```bash
python experiments/omega_zero_registry_v0_1.py
```

Recorded local result:
- 13 records registered;
- required fields present;
- keys unique;
- invariants and admissible transformations declared;
- metric/pseudometric separation conditions explicitly distinguished;
- schema checks: PASS.

## Interpretation

The registry validates the completeness of required fields for these 13 declared records. It does **not** prove that the catalogue is exhaustive, that the entries form a complete taxonomy, or that all zero phenomena reduce to one structure.

The entries are not all instances of the same mathematical construction:
- some are equations with a codomain zero;
- some are identity/equality conditions;
- some are kernels or boundaries;
- some are losses of distinction under a map;
- some are geometric or topological closure conditions.

The commonality is currently methodological: every claim must declare its object, map/operator, target zero or equality condition, reference, scope and transformation rules.

## Next falsification gate

Expand the registry only when a candidate class has a precise type and a counterexample boundary. Then test whether proposed cross-class mappings preserve declared invariants. A mapping that loses a distinction must be recorded as a quotient/projection or information loss, not silently called equivalence.

No universal zero operator, new theorem, or physical law is claimed.

# Ω-Math Extension — Ω-0: Invariants Across Reference Changes and Dimensions v1.0

**Status:** Research formalization / mathematical comparison protocol  
**Depends on:** `O_ZERO_REFERENCE_SPACE_AND_DIMENSION_v1.0.md`  
**Related:** `O_ZERO_BOUNDARY_REFERENCE_PRINCIPLE_v1.2.md`, `RELATIONAL_CIRCULATION.md`, `SCALE_AND_TIME.md`, `VECTOR_RELATIONAL_OPERATORS.md`, `QUOTIENT_GEOMETRY_CONDITIONS.md`  
**Admission:** No change to Ω-Math primitives, operators, parser, runtime or conformance contract.

## 1. Research question

Which properties associated with zero, cancellation, path, closure and boundary belong to the represented structure, and which depend on:
- the selected origin/reference;
- the coordinate system;
- the mathematical structure placed on the space;
- the dimension of the space;
- an embedding, projection or other representation map;
- the observable and measurement rule?

The aim is not to force one meaning of zero across all spaces. The aim is to identify the exact conditions under which a property is preserved, changed or destroyed.

## 2. First distinction: coordinate change is not dimension change

A coordinate change describes the same mathematical object in another admissible coordinate representation. It does not, by itself, change the dimension of the underlying space.

An embedding places an object into another space. A projection or quotient may discard distinctions. These operations must be recorded separately.

Let (X) and (Y) be declared spaces and let (f:X\to Y) be the representation map.

- **Coordinate change:** normally a bijective admissible chart/coordinate transformation on the same underlying space.
- **Embedding:** an injective structure-preserving map, with the precise preserved structure stated.
- **Projection:** a map that may identify distinct states.
- **Quotient:** a construction that identifies states under a declared equivalence relation.

A comparison across dimensions is incomplete until the map (f) and its preservation properties are specified.

## 3. Reference-origin changes and displacement

In an affine space, positions are points, while displacements are vectors.

Choose an origin (o) to assign coordinates to points. If the origin changes by a translation (b), coordinates change as:

`x' = x-b`.

For two points (p,q), their displacement is:

`Δx = x(q)-x(p)`.

Under a common translation of origin:

`Δx' = (x(q)-b)-(x(p)-b)=Δx`.

Therefore displacement is independent of the chosen translational origin.

This does **not** mean every coordinate-dependent quantity is origin-independent. Position coordinates themselves change. The distinction is:

- position relative to an origin: reference-dependent;
- displacement between two points: invariant under common origin translation;
- metric length of that displacement: requires a metric and is preserved only under transformations that preserve that metric.

## 4. General linear coordinate transformations

For a vector representation:

`v' = A v`.

The zero vector is always mapped to zero:

`A0=0`.

If (A) is invertible, then:

`Av=0 ⇔ v=0`.

Thus invertible linear coordinate changes preserve whether a vector is zero.

If (A) is not injective, a nonzero vector can be mapped to zero. This is information loss, not proof that the original vector was zero.

For a metric represented by a positive-definite matrix (G), squared length is:

`||v||_G^2=v^T G v`.

If coordinates change by (v'=Av), the metric components must transform consistently:

`G'=A^{-T}GA^{-1}`.

Then the same geometric length is represented by:

`v'^T G'v'=v^T Gv`.

If coordinates are transformed but the metric is incorrectly held fixed, the computed length may change because the measurement structure has been changed rather than merely re-expressed.

## 5. Which properties survive which transformations?

The table is conditional on the stated structure and map.

| Property | Preserved under | Not guaranteed under |
|---|---|---|
| Equality of points | Bijective coordinate change | Non-injective projection |
| Zero vector / zero displacement | Invertible linear map; affine origin translation for displacement | Non-injective map can collapse nonzero vectors |
| Vector addition and cancellation | Linear maps | Arbitrary nonlinear maps |
| Metric length | Isometries; consistent tensor-coordinate transformation | General invertible linear maps without metric adjustment |
| Length up to scale | Similarities with declared scale factor | General affine maps |
| Area / volume | Transformations preserving the relevant measure; or known determinant scaling | General coordinate maps without Jacobian correction |
| Topological closedness | Homeomorphisms | Arbitrary continuous maps/projections |
| Cycle in a chain complex | Chain maps preserve cycles | Arbitrary maps not respecting boundary operators |
| Orientation | Orientation-preserving maps | Orientation-reversing maps can flip sign |
| Physical duration | Properly defined physical transformations and clock model | Arbitrary reparameterization of a trajectory |

This table is a comparison guide, not a universal classification of every possible mathematical space.

## 6. Length, area and volume scale differently

For a linear map (A:\mathbb R^n\to\mathbb R^n):

- (n)-dimensional volume scales by (|\det A|).
- In two dimensions, area scales by (|\det A|).
- In three dimensions, volume scales by (|\det A|).
- Length of a particular vector scales by (||Av||/||v||), when (v\ne0), and this factor can depend on direction.

Therefore one cannot infer preservation of length from preservation of zero displacement, or preservation of area from preservation of path closure.

A map may preserve the zero vector while stretching lengths and areas.

For a smooth coordinate transformation, local measure scaling is governed by the appropriate Jacobian determinant, subject to the declared measure and regularity assumptions.

## 7. Projection: a concrete loss of distinctions

Let:

`π(x,y) = x`.

Then:

`π(0,5)=0`

although:

`(0,5)\ne(0,0)`.

A nonzero two-dimensional displacement becomes zero in the one-dimensional projected coordinate.

This is a direct counterexample to the inference:

`zero in a projection ⇒ zero in the original space`.

The valid conclusion is only that the selected observable is zero.

Likewise, two distinct points may have the same projection. Any claim about identity, closure or intersection must state whether it concerns the original space or the projected representation.

## 8. Closed paths, cycles and boundary operators

Different notions of closure have different invariance conditions.

### 8.1 Closed path in a topological space

A path (γ:[0,1]\to X) is closed when:

`γ(0)=γ(1)`.

A homeomorphism preserves this endpoint equality. A non-injective projection can make an open path appear closed by identifying its endpoints.

### 8.2 Chain cycle

In a chain complex:

`∂_{k-1}∂_k=0`.

A chain (c) is a cycle when:

`∂_k c=0`.

A chain map (f_\#) commutes with the boundary operators:

`∂ f_\# = f_\# ∂`.

Therefore a chain map sends cycles to cycles:

`∂c=0 ⇒ ∂(f_\#c)=f_\#(∂c)=0`.

However, a non-injective chain map may map a nonzero cycle to the zero chain. Preservation of the cycle condition does not guarantee preservation of nontriviality.

### 8.3 Relational cut

The relational cut from Ω-0 v1.2 is a cut induced by a declared partition of entities and a relation domain. It is not automatically the same as the chain-complex boundary operator.

A translation between these constructions must define the chain groups, boundary map and correspondence from relational configurations.

## 9. Dimension comparison: what can and cannot be held constant

A single process cannot simply be declared “the same” in 1D, 2D, 3D and 4D without specifying a representation map.

A controlled comparison should distinguish:

1. **Intrinsic object:** the structure being studied.
2. **Ambient space:** the space in which it is represented.
3. **Embedding:** how the object is placed into that space.
4. **Projection:** which information is discarded.
5. **Observable:** which property is measured.
6. **Invariant:** what the map is required to preserve.

Examples:

- A line segment can be embedded in a plane or in 3D without changing its intrinsic one-dimensional character.
- A planar closed curve can be embedded in 3D while retaining its topology and length if the embedding is isometric.
- A curve in 3D does not automatically enclose a unique surface or volume.
- A closed curve in 4D does not automatically bound a uniquely selected 3D region.
- A fourth coordinate is not physical time unless a physical spacetime structure and operational interpretation are independently specified.

The dimension of the ambient representation and the intrinsic dimension of the object are not the same notion.

## 10. Worked comparison: the same square under different maps

Take a square of side (s=5) in Euclidean 2D.

- Perimeter: (P=4s=20).
- Area: (A=s^2=25).
- A traversal around its boundary returns to the start, so net displacement is zero.

Now apply a uniform scaling (A=2I):

- net displacement remains zero;
- perimeter becomes (40);
- area becomes (100).

Apply a reflection:

- lengths and area remain unchanged;
- orientation sign reverses.

Apply a projection that collapses one coordinate:

- some distinct points become identical;
- area may collapse to zero in the projected representation;
- the original square has not thereby become a zero-area object.

The example demonstrates that zero displacement, path length, area, orientation and projection behavior are distinct observables.

## 11. Four-dimensional caution

For Euclidean (mathbb R^4), a linear transformation scales four-dimensional volume by (|\det A|).

For physical spacetime, the metric is not the Euclidean metric. In special relativity, Lorentz transformations preserve the Minkowski interval, not ordinary Euclidean four-dimensional distance.

A closed spatial trajectory at different times is not a closed spacetime path. Any statement about temporal closure must specify the spacetime event, causal structure and physical clock interpretation.

No physical conclusion follows merely from calling a model “four-dimensional”.

## 12. Test protocol for Ω-0 invariants

For every candidate property (P), test it under a declared family of transformations (\mathcal F).

Record:

1. the original space and its structure;
2. the object and typed observable (P);
3. the transformation (f\in\mathcal F);
4. whether (f) is bijective, injective, isometric, measure-preserving, a chain map, or a projection;
5. the original value (P(x));
6. the transformed value (P'(f(x)));
7. the exact preservation law expected;
8. any information lost;
9. a counterexample if preservation fails.

Classify the result as:
- **Invariant:** value is preserved;
- **Covariant:** value changes by a known transformation law;
- **Representation-dependent:** no invariant meaning without additional structure;
- **Lost under projection:** distinctions are identified;
- **Undefined:** required structure is absent.

Do not compare raw numerical values when units, dimensions, codomains or measurement rules differ.

## 13. Falsification gates

The proposed Ω-0 interpretation gains no independent explanatory status if:
- every claimed invariant is already fully captured by a standard structure with no additional consequence;
- the claimed cross-dimensional relation fails under admissible maps;
- apparent zero/closure is produced solely by a non-injective projection;
- the result depends on an unacknowledged choice of origin, metric, orientation or measure;
- no operational distinction can be made between the proposed Ω-0 description and the established mathematical model.

A failure in one model does not refute all possible Ω-0 formulations; it refutes the specific claim under the declared assumptions.

## 14. Current conclusions

**Established mathematical facts within declared structures:**
- common origin translation leaves point-to-point displacement unchanged;
- linear maps send zero vectors to zero;
- invertible linear maps preserve whether vectors are zero;
- non-injective projections can collapse nonzero vectors or distinct points;
- isometries preserve metric lengths;
- measure scaling depends on the map and the declared measure;
- chain maps preserve the cycle condition;
- a nonzero chain may have zero boundary.

**Not established by this extension:**
- that all meanings of zero share one universal mechanism;
- that all cycles are geometrical circles;
- that all closed paths enclose area or volume;
- that dimension itself generates a new physical law;
- that Ω-0 is a universal law of nature.

## 15. Status

**Evidence class:** Definitions / standard mathematical consequences / explicit examples / research protocol.  
**Status:** Research extension v1.0.  
**Core impact:** None. No primitive, operator, parser syntax, runtime semantics or physical law is added.

**Working rule:** A property belongs to the represented structure only to the extent that it survives the admissible transformations declared for that structure. Otherwise it belongs to the chosen representation, observable or measurement convention.

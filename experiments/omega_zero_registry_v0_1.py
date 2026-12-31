#!/usr/bin/env python3
"""Ω-ZERO Registry v0.1: typed catalogue and consistency checks.

This registry classifies zero claims by object, map/operator, codomain zero,
reference, scope, invariants, admissible transformations and counterexamples.
It is a finite research catalogue, not a universal zero theory.
"""
from dataclasses import dataclass
from typing import Tuple

@dataclass(frozen=True)
class ZeroType:
    key: str
    object_type: str
    domain: str
    operator: str
    zero_target: str
    reference: str
    scope: str
    invariants: Tuple[str, ...]
    transformations: Tuple[str, ...]
    counterexample: str

RECORDS = (
    ZeroType("scalar_root","scalar input","X","f: X -> R","0 in R","declared function f and domain X","x is a root iff f(x)=0",("root membership under exact evaluation",),("domain-preserving reparameterization with transformed f",),"f(x)=0 does not imply x=0"),
    ZeroType("zero_vector","vector","V over field K","identity map id_V","zero vector 0_V","declared vector space basis-independent","vector equals additive identity",("zero-vector identity under linear isomorphism",),("linear isomorphisms",),"zero norm under a seminorm need not imply zero vector"),
    ZeroType("zero_matrix","matrix","K^(m x n)","identity map","zero matrix 0_(m x n)","declared dimensions and field","all entries are zero",("rank zero under invertible row/column changes",),("invertible row and column transformations",),"zero determinant does not imply zero matrix"),
    ZeroType("cancellation","finite scalar contributions","additive group","sum","additive identity 0","declared terms and grouping","total sum is zero",("sum under permutation and regrouping when defined",),("permutation; associative regrouping",),"nonzero terms can cancel"),
    ZeroType("metric_zero","pair of points","metric space (X,d)","d: X x X -> R_ge0","0 in R_ge0","declared metric d","d(x,y)=0 iff x=y",("point identity in a metric",),("isometries",),"this separation axiom does not hold for a pseudometric"),
    ZeroType("pseudometric_zero","pair of points","pseudometric space","d: X x X -> R_ge0","0 in R_ge0","declared pseudometric d","distinct points may have zero distance",("symmetry and triangle inequality",),("maps preserving pseudometric",),"zero distance need not identify the original points"),
    ZeroType("zero_displacement","path endpoints","affine/vector space","endpoint difference","zero displacement vector","chosen coordinate-independent displacement structure","start and end coincide in the affine sense",("displacement under common translation",),("common translations; invertible affine coordinate changes",),"zero displacement does not imply zero path length"),
    ZeroType("zero_measure","geometric set","measure space","measure mu","0 in measure codomain","declared measure and measurable set","set has measure zero",("measure invariance under declared measure-preserving maps",),("measure-preserving transformations",),"measure-zero sets may be nonempty"),
    ZeroType("chain_cycle","1-chain","chain complex","boundary operator partial_1","zero 0-chain","declared complex, orientation and coefficients","chain lies in kernel of boundary",("boundary squared is zero where complex defined",),("chain maps",),"zero boundary does not mean zero chain"),
    ZeroType("operator_kernel","vector input","linear map T: V -> W","T","zero vector 0_W","declared linear operator and spaces","input belongs to ker(T)",("kernel preserved under compatible isomorphisms",),("domain/codomain isomorphisms with conjugate map",),"nonzero input may map to zero"),
    ZeroType("projection_collapse","distinct source points","source and target spaces","projection pi","equal projected values","declared projection and observed coordinates","distinction is lost in representation",("projected value equality",),("post-composition maps",),"projected equality does not prove source equality"),
    ZeroType("cycle_closure","finite path","graph or state-transition system","endpoint comparison","same start/end state","declared graph, path and state identity","path is closed",("closure under cyclic re-indexing when permitted",),("cyclic re-indexing",),"closed nonempty path is not the empty path"),
    ZeroType("zero_determinant","square matrix","K^(n x n)","determinant","0 in K","declared square matrix over field","matrix is singular",("singularity under invertible basis changes",),("invertible basis changes",),"determinant zero does not mean matrix itself is zero"),
)

def validate(records):
    errors = []
    keys = set()
    for r in records:
        if r.key in keys:
            errors.append(f"duplicate key: {r.key}")
        keys.add(r.key)
        for field in (r.object_type, r.domain, r.operator, r.zero_target, r.reference, r.scope, r.counterexample):
            if not field.strip():
                errors.append(f"{r.key}: empty required field")
        if not r.invariants:
            errors.append(f"{r.key}: no invariant declared")
        if not r.transformations:
            errors.append(f"{r.key}: no transformation declared")
        if r.key == "metric_zero" and "iff" not in r.scope:
            errors.append("metric_zero: separation axiom not explicit")
        if r.key == "pseudometric_zero" and "may" not in r.scope:
            errors.append("pseudometric_zero: non-separation not explicit")
    return errors

def main():
    errors = validate(RECORDS)
    for r in RECORDS:
        print(f"REGISTERED | {r.key} | {r.object_type} | {r.operator} | target={r.zero_target}")
    if errors:
        for e in errors:
            print("FAIL |", e)
        return 1
    print(f"TOTAL_RECORDS: {len(RECORDS)}")
    print("SCHEMA_CHECKS: PASS")
    print("STATUS: CLASSIFICATION_SCHEMA_VALID; MATHEMATICAL_UNIFICATION_NOT_ESTABLISHED")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())

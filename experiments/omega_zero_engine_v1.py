#!/usr/bin/env python3
"""Ω-ZERO Engine v1.0: typed detection and qualification of declared zero cases."""
from dataclasses import dataclass, asdict
from typing import Any, Dict, List
import json, sys

SUPPORTED={"scalar_root","zero_vector","zero_matrix","cancellation","zero_displacement","cycle_closure","metric_zero","pseudometric_zero","operator_kernel","projection_collapse","zero_determinant","observer_collision"}

@dataclass
class Finding:
    detected_type: str
    qualification: str
    status: str
    evidence: Dict[str, Any]
    explanation: str
    cautions: List[str]

def _number(x):
    return isinstance(x,(int,float)) and not isinstance(x,bool)

def classify(case: Dict[str,Any]) -> Finding:
    if not isinstance(case,dict): raise TypeError("case must be a dictionary")
    kind=case.get("kind")
    if kind not in SUPPORTED:
        return Finding("unclassified","insufficient_evidence","NEEDS_TYPED_INPUT",{"kind":kind},"The declared mechanism is not supported by this engine version.",["Do not infer a zero type from a numeric value alone."])
    tol=case.get("tolerance",0.0)
    if not _number(tol) or tol<0: raise ValueError("tolerance must be a non-negative number")
    if kind in ("scalar_root","zero_displacement","cycle_closure","metric_zero","pseudometric_zero","operator_kernel","projection_collapse"):
        value=case.get("residual")
        if not _number(value):
            return Finding(kind,"insufficient_evidence","MISSING_RESIDUAL",{},"A numeric residual is required for this declared case.",["Supply residual and tolerance."])
        magnitude=abs(value)
        q="exact_zero" if magnitude==0 else "approximate_zero" if magnitude<=tol else "nonzero"
        cautions=[]
        if kind=="metric_zero" and q=="exact_zero" and case.get("distinct_points") is True:
            return Finding(kind,"contradictory_claim","AXIOM_CONFLICT",{"residual":value,"distinct_points":True},"A true metric cannot assign zero distance to distinct points.",["Either the distance is a pseudometric, the points are not distinct, or the claim is inconsistent."])
        if kind=="pseudometric_zero" and q=="exact_zero" and case.get("distinct_points") is True:
            cautions.append("Distinct points at zero pseudodistance are allowed; quotient identification may be relevant.")
        return Finding(kind,q,"CLASSIFIED",{"residual":value,"tolerance":tol},f"Residual magnitude is {magnitude}; qualification uses the declared tolerance.",cautions)
    if kind=="zero_vector":
        v=case.get("value")
        if not isinstance(v,list) or not v or not all(_number(x) for x in v):
            return Finding(kind,"insufficient_evidence","INVALID_VECTOR",{},"A non-empty numeric vector is required.",[])
        zero=all(x==0 for x in v); approx=all(abs(x)<=tol for x in v)
        return Finding(kind,"exact_zero" if zero else "approximate_zero" if approx else "nonzero","CLASSIFIED",{"value":v,"tolerance":tol},"Vector components checked componentwise.",["Componentwise tolerance is used; no norm or units are inferred."] if not zero and approx else [])
    if kind=="zero_matrix":
        m=case.get("value")
        if not isinstance(m,list) or not m or not all(isinstance(row,list) and row for row in m):
            return Finding(kind,"insufficient_evidence","INVALID_MATRIX",{},"A non-empty numeric matrix is required.",[])
        if len({len(row) for row in m})!=1 or not all(_number(x) for row in m for x in row):
            return Finding(kind,"insufficient_evidence","INVALID_MATRIX",{},"Matrix must be rectangular and numeric.",[])
        zero=all(x==0 for row in m for x in row); approx=all(abs(x)<=tol for row in m for x in row)
        return Finding(kind,"exact_zero" if zero else "approximate_zero" if approx else "nonzero","CLASSIFIED",{"shape":[len(m),len(m[0])],"tolerance":tol},"Every matrix entry checked.",["A zero determinant is not classified as a zero matrix."])
    if kind=="cancellation":
        terms=case.get("terms")
        if not isinstance(terms,list) or not terms or not all(_number(x) for x in terms):
            return Finding(kind,"insufficient_evidence","INVALID_TERMS",{},"A non-empty numeric contribution list is required.",[])
        total=sum(terms); q="exact_cancellation" if total==0 else "approximate_cancellation" if abs(total)<=tol else "not_cancelled"
        return Finding(kind,q,"CLASSIFIED",{"terms":terms,"sum":total,"tolerance":tol,"all_terms_zero":all(x==0 for x in terms)},"The sum is tested separately from whether individual contributions vanish.",["Cancellation does not mean that the individual contributions are absent."] if total==0 and any(x!=0 for x in terms) else [])
    if kind=="zero_determinant":
        det=case.get("determinant")
        if not _number(det): return Finding(kind,"insufficient_evidence","MISSING_DETERMINANT",{},"A numeric determinant is required.",[])
        q="exact_zero" if det==0 else "approximate_zero" if abs(det)<=tol else "nonzero"
        return Finding(kind,q,"CLASSIFIED",{"determinant":det,"tolerance":tol},"Determinant qualification; this does not classify the matrix itself as zero.",["Near-zero determinant can be scale-dependent; condition number is not assessed."])
    if kind=="observer_collision":
        x,y=case.get("state_a"),case.get("state_b"); oa,ob=case.get("output_a"),case.get("output_b")
        if x is None or y is None or oa is None or ob is None:
            return Finding(kind,"insufficient_evidence","MISSING_STATES_OR_OUTPUTS",{},"Two distinct source states and their observer outputs are required.",[])
        if x==y: return Finding(kind,"not_a_collision","SAME_SOURCE_STATE",{},"A collision requires distinct source states.",[])
        if oa==ob: return Finding(kind,"exact_observer_collision","CLASSIFIED",{"state_a":x,"state_b":y,"output":oa},"Distinct states produce exactly equal observer outputs.",["This establishes non-identifiability for this pair, not for the entire domain."])
        return Finding(kind,"distinguished","CLASSIFIED",{"state_a":x,"state_b":y,"output_a":oa,"output_b":ob},"The supplied observer outputs distinguish this pair.",[])
    return Finding("unclassified","insufficient_evidence","INTERNAL_UNREACHABLE",{},"No classifier branch matched.",[])

def tests():
    cases=[
    ("exact scalar root",{"kind":"scalar_root","residual":0},"exact_zero"),
    ("approximate residual",{"kind":"scalar_root","residual":1e-5,"tolerance":1e-4},"approximate_zero"),
    ("nonzero residual",{"kind":"scalar_root","residual":.2,"tolerance":1e-4},"nonzero"),
    ("zero vector",{"kind":"zero_vector","value":[0,0]},"exact_zero"),
    ("nonzero vector",{"kind":"zero_vector","value":[0,1]},"nonzero"),
    ("zero matrix",{"kind":"zero_matrix","value":[[0,0],[0,0]]},"exact_zero"),
    ("cancellation of nonzero terms",{"kind":"cancellation","terms":[5,-5]},"exact_cancellation"),
    ("zero sum from zero terms",{"kind":"cancellation","terms":[0,0]},"exact_cancellation"),
    ("non-cancelled sum",{"kind":"cancellation","terms":[5,-4]},"not_cancelled"),
    ("metric separation conflict",{"kind":"metric_zero","residual":0,"distinct_points":True},"contradictory_claim"),
    ("pseudometric distinct zero",{"kind":"pseudometric_zero","residual":0,"distinct_points":True},"exact_zero"),
    ("nonzero operator residual",{"kind":"operator_kernel","residual":2},"nonzero"),
    ("exact observer collision",{"kind":"observer_collision","state_a":[1,2],"state_b":[1,9],"output_a":1,"output_b":1},"exact_observer_collision"),
    ("distinguished observer states",{"kind":"observer_collision","state_a":[1,2],"state_b":[1,9],"output_a":1,"output_b":9},"distinguished"),
    ("unknown type",{"kind":"quantum_something","value":0},"insufficient_evidence"),
    ("missing evidence",{"kind":"cycle_closure"},"insufficient_evidence"),
    ("zero determinant not zero matrix",{"kind":"zero_determinant","determinant":0},"exact_zero")]
    passed=0
    for name,case,expected in cases:
        got=classify(case).qualification; ok=got==expected
        print(("PASS" if ok else "FAIL"),name,"expected=",expected,"got=",got); passed+=ok
    print(f"TESTS: {passed}/{len(cases)} PASS")
    if passed!=len(cases): raise SystemExit(1)

if __name__=="__main__":
    if len(sys.argv)>1 and sys.argv[1]=="--self-test": tests()
    else:
        try: print(json.dumps(asdict(classify(json.load(sys.stdin))),ensure_ascii=False,indent=2))
        except Exception as exc:
            print(json.dumps({"status":"INPUT_ERROR","error":str(exc)},ensure_ascii=False,indent=2)); raise SystemExit(2)

#!/usr/bin/env python3
"""Ω interaction-geometry memory audit 001.

A finite deterministic toy model tests whether retained interaction geometry
changes later observations, and distinguishes unordered co-occurrence memory
from directed transition memory. This is not a biological or physical model.
"""
def outer(a,b):
    return tuple(tuple(a[i]*b[j] for j in range(len(b))) for i in range(len(a)))

def add(A,B):
    return tuple(tuple(A[i][j]+B[i][j] for j in range(len(A[0]))) for i in range(len(A)))

def zero(n,m):
    return tuple(tuple(0 for _ in range(m)) for _ in range(n))

def mv(M,x):
    return tuple(sum(M[i][j]*x[j] for j in range(len(x))) for i in range(len(M)))

def main():
    passed=0
    def test(name,condition,meaning):
        nonlocal passed
        if not condition:
            raise AssertionError(name)
        passed+=1
        print(f"PASS | {name} | {meaning}")

    seq=[(1,0),(1,1),(0,1),(-1,1),(-1,0),(0,-1),(1,0)]
    G=zero(2,2)
    for x in seq:
        G=add(G,outer(x,x))
    test("01_geometry_memory_nonzero", any(v!=0 for row in G for v in row),
         "interaction history leaves a nonzero quadratic geometric trace")
    permuted=list(reversed(seq))
    Gp=zero(2,2)
    for x in permuted:
        Gp=add(Gp,outer(x,x))
    test("02_geometry_memory_order_invariant", G==Gp,
         "second-moment geometry retains distribution but not chronology")
    H=zero(2,2)
    for x,y in zip(seq[:-1],seq[1:]):
        H=add(H,outer(x,y))
    Hr=zero(2,2)
    for x,y in zip(permuted[:-1],permuted[1:]):
        Hr=add(Hr,outer(x,y))
    test("03_transition_memory_order_sensitive", H!=Hr,
         "directed transition geometry changes when chronology is reversed")
    probe=(1,1)
    out_G=mv(G,probe)
    out_H=mv(H,probe)
    test("04_memory_changes_later_observation", out_G!=(0,0) and out_H!=(0,0),
         "retained interaction geometry changes the next mapped observation")
    alt=[(1,0),(0,1),(1,1),(-1,1),(-1,0),(0,-1),(1,0)]
    Ga=zero(2,2)
    Ha=zero(2,2)
    for x in alt:
        Ga=add(Ga,outer(x,x))
    for x,y in zip(alt[:-1],alt[1:]):
        Ha=add(Ha,outer(x,y))
    test("05_same_geometry_different_transition", G==Ga and H!=Ha,
         "same unordered geometry can hide different temporal relations")
    H_perturbed=add(H,((1,0),(0,0)))
    test("06_memory_perturbation_changes_response", mv(H,probe)!=mv(H_perturbed,probe),
         "changing retained memory changes response to an identical probe")
    response=mv(H,probe)
    test("07_projected_zero_not_full_zero", response[0]-response[0]==0 and response!=(0,0),
         "a zero component/difference does not imply a zero full response")
    test("08_memory_types_not_equivalent", G==Gp and H!=Hr,
         "unordered geometry and directed transition memory encode different information")
    print(f"TOTAL: {passed}/8")
    print("RESULT: finite toy-model structural checks passed")
    print("LIMIT: no general memory advantage, self-organization or physical law established")
    return 0

if __name__=="__main__":
    raise SystemExit(main())

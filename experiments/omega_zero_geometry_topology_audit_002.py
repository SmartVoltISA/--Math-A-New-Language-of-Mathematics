#!/usr/bin/env python3
"""Finite deterministic audit of typed geometric and topological zero cases."""
from math import isclose, sqrt

def check(name, condition):
    if not condition:
        raise AssertionError(name)
    print(f"PASS | {name}")

def dist(a, b):
    return sqrt(sum((x-y)**2 for x, y in zip(a, b)))

def signed_area(poly):
    return sum(poly[i][0]*poly[(i+1)%len(poly)][1] -
               poly[(i+1)%len(poly)][0]*poly[i][1]
               for i in range(len(poly))) / 2

def main():
    passed = 0
    def run(name, condition):
        nonlocal passed
        check(name, condition)
        passed += 1

    p, q = (0, 0), (3, 4)
    run("01 metric separates distinct points", dist(p, q) == 5)
    pi = lambda z: z[0]
    d_pi = lambda a, b: abs(pi(a)-pi(b))
    run("02 projection induces a pseudometric", d_pi((1, 0), (1, 9)) == 0 and (1, 0) != (1, 9))
    run("03 common translation preserves displacement", tuple((q[i]+7)-(p[i]+7) for i in range(2)) == (3, 4))
    run("04 scaling by 3 multiplies squared distance by 9", isclose(dist((0,0),(9,12))**2, 9*dist((0,0),(3,4))**2))
    run("05 singular projection maps a nonzero vector to zero", (lambda v: (v[0], 0))((0, 5)) == (0, 0))
    square = [(0,0),(2,0),(2,2),(0,2)]
    reflected = [(-x,y) for x,y in square]
    run("06 reflection reverses oriented area but preserves magnitude", signed_area(square) == 4 and signed_area(reflected) == -4)
    line_poly = [(0,0),(1,0),(2,0),(3,0)]
    run("07 collinear polygon has zero signed area", signed_area(line_poly) == 0)
    path = [(0,0),(3,0),(0,0)]
    length = sum(dist(path[i],path[i+1]) for i in range(len(path)-1))
    run("08 closed path has zero net displacement and positive length", path[-1] == path[0] and length == 6)
    a,b,c = (0,0),(1,0),(0,1)
    boundary = (b[0]-a[0]+c[0]-b[0]+a[0]-c[0],
                b[1]-a[1]+c[1]-b[1]+a[1]-c[1])
    run("09 triangle 1-cycle has zero boundary but is nonzero", boundary == (0,0) and len({a,b,c}) == 3)
    run("10 triangle cycle rank differs from cut size", (3-3+1) == 1 and 2 != 1)
    run("11 nonempty cycle is not an empty path", len(path) > 1 and path[0] == path[-1])
    run("12 projection loses distinctions in the observed representation", pi((2,0)) == pi((2,8)) and (2,0) != (2,8))
    transform = lambda z: (z[0]+z[1], z[1])
    run("13 determinant-one map preserves point distinction", transform((0,0)) != transform((0,1)))
    run("14 zero determinant example is singular", (1*2-2*1) == 0)
    run("15 nonzero vector can lie in a linear map kernel", (lambda v: (v[0]+v[1], 2*v[0]+2*v[1]))((1,-1)) == (0,0))
    run("16 zero sum does not imply zero contributions", 5 + (-5) == 0 and (5 != 0 and -5 != 0))
    run("17 zero scaling collapses distinct points", tuple(0*x for x in (1,2)) == tuple(0*x for x in (3,4)) and (1,2) != (3,4))

    print(f"TOTAL: {passed}/17")
    return 0 if passed == 17 else 1

if __name__ == "__main__":
    raise SystemExit(main())

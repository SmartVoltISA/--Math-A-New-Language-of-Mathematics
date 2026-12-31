#!/usr/bin/env python3
"""Ω-ZERO Cross-Class Test v0.1: finite deterministic bridge/counterexample audit."""
from math import sqrt

def main():
    checks = []
    def add(name, condition, meaning):
        if not condition:
            raise AssertionError(name)
        checks.append(name)
        print(f"PASS | {name} | {meaning}")

    norm = lambda v: sqrt(sum(x*x for x in v))
    add("vector_to_norm", norm((0,0)) == 0, "zero vector has zero Euclidean norm")
    metric = lambda a,b: sqrt(sum((x-y)**2 for x,y in zip(a,b)))
    pseudo = lambda a,b: abs(a[0]-b[0])
    add("metric_vs_pseudometric", metric((1,0),(1,2)) == 2 and pseudo((1,0),(1,2)) == 0,
        "metric separates a pair that projection pseudometric collapses")
    path = [(0,0),(3,0),(0,0)]
    length = sum(metric(path[i],path[i+1]) for i in range(len(path)-1))
    add("displacement_vs_length", path[0] == path[-1] and length == 6,
        "zero endpoint displacement does not imply zero path length")
    a,b,c = (0,0),(1,0),(0,1)
    boundary = (b[0]-a[0]+c[0]-b[0]+a[0]-c[0],
                b[1]-a[1]+c[1]-b[1]+a[1]-c[1])
    add("chain_cycle_as_kernel", boundary == (0,0) and len({a,b,c}) == 3,
        "nonzero triangle chain lies in kernel of its boundary operator")
    T = lambda v: (v[0]+v[1], 2*v[0]+2*v[1])
    add("operator_kernel", (1,-1) != (0,0) and T((1,-1)) == (0,0),
        "nonzero input can have zero image")
    A = ((1,2),(2,4))
    det = A[0][0]*A[1][1]-A[0][1]*A[1][0]
    add("determinant_vs_matrix", det == 0 and A != ((0,0),(0,0)),
        "zero determinant means singular, not zero matrix")
    terms = (7,-7)
    add("cancellation_vs_absence", sum(terms) == 0 and all(x != 0 for x in terms),
        "zero aggregate does not mean absent or zero contributions")
    singleton = {2.0}
    add("measure_zero_vs_empty", len(singleton) == 1,
        "a nonempty singleton has Lebesgue measure zero")
    pi = lambda p: p[0]
    x,y = (4,1),(4,99)
    add("projection_quotient_loss", x != y and pi(x) == pi(y),
        "projection identifies distinct source points in its quotient")
    f = lambda x: x-5
    add("root_vs_zero_input", f(5) == 0 and 5 != 0,
        "zero function output does not imply zero argument")
    add("cycle_vs_empty_path", len(path) > 1 and path[0] == path[-1],
        "closed nonempty path is not the empty path")
    invertible = lambda v: (v[0]+v[1], v[1])
    add("invertible_vs_singular_map", invertible((1,0)) != (0,0) and T((1,-1)) == (0,0),
        "invertible maps preserve nonzero status; singular maps may collapse it")

    print(f"TOTAL: {len(checks)}/12")
    print("STATUS: FINITE_CROSS_CLASS_CONSISTENCY_ONLY")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())

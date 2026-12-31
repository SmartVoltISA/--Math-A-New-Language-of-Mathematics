#!/usr/bin/env python3
"""Ω-ZERO Observer Test 001.

One source configuration is observed through multiple maps. The audit
distinguishes observer-relative zero, retained invariants and recoverability.
Only exact finite examples are claimed.
"""
from math import sqrt

def main():
    passed = 0
    def test(name, condition, conclusion):
        nonlocal passed
        if not condition:
            raise AssertionError(name)
        passed += 1
        print(f"PASS | {name} | {conclusion}")

    A, B = (3, 4), (3, -4)
    distance = lambda p,q: sqrt(sum((x-y)**2 for x,y in zip(p,q)))
    x_obs, y_obs = lambda p:p[0], lambda p:p[1]
    test("01_source_distinction", A != B and distance(A,B) == 8,
         "source states are distinct and separated by distance 8")
    test("02_x_observer_zero", x_obs(A) == x_obs(B),
         "X observer reports zero difference despite distinct source states")
    test("03_y_observer_nonzero", y_obs(A) != y_obs(B),
         "Y observer retains a distinction hidden from X")
    test("04_metric_observer_nonzero", distance(A,B) == 8,
         "metric observer detects the source difference")
    norm = lambda p:sqrt(sum(x*x for x in p))
    test("05_equal_norm_not_equal_state", norm(A) == norm(B) and A != B,
         "equal scalar magnitude does not identify vector state")
    joint = lambda p:(x_obs(p),y_obs(p))
    test("06_joint_observer_recovery", joint(A) == A and joint(B) == B,
         "joint X/Y observations preserve the complete coordinate pair")
    test("07_single_projection_nonrecoverable", x_obs(A) == x_obs(B) and A != B,
         "X-only observation is non-injective; source recovery is not unique")
    C,D = (8,1),(8,9)
    test("08_observer_relative_zero_repeats", x_obs(C) == x_obs(D) and y_obs(C) != y_obs(D),
         "observer-relative zero is repeatable, not a source identity")
    u,v = (2,5),(-2,1)
    test("09_linear_observer_cancellation", x_obs(u)+x_obs(v) == 0 and u != (0,0) and v != (0,0),
         "observed scalar contributions cancel while source vectors remain nonzero")
    points = [(0,0),(0,1),(2,0),(2,1)]
    separates = all(any(o(p) != o(q) for o in (x_obs,y_obs))
                    for i,p in enumerate(points) for q in points[i+1:])
    test("10_observer_family_separates_finite_set", separates,
         "coordinate observers separate every pair in this finite set")
    coarse = lambda p:p[0]+p[1]
    E,F = (1,4),(2,3)
    test("11_coarse_observer_collapse", E != F and coarse(E) == coarse(F),
         "a scalar aggregate can hide distinct configurations")
    second = lambda p:p[0]-p[1]
    test("12_two_functionals_recover_pair", (coarse(E),second(E)) != (coarse(F),second(F)),
         "two independent linear observations restore distinction for this pair")
    test("13_observed_zero_not_source_zero", x_obs(A)-x_obs(B) == 0 and A != (0,0) and B != (0,0),
         "zero observed difference does not mean either source is zero")
    print(f"TOTAL: {passed}/13")
    print("RESULT: observer-relative zero and finite recoverability distinctions verified")
    print("LIMIT: no universal observer or physical law established")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())

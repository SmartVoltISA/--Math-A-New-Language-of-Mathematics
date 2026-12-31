#!/usr/bin/env python3
"""Ω-ZERO General Observer Theorem 001.

Exact finite-dimensional examples for sum-kernels and observer recoverability.
Standard-library only. This is a theorem/consistency audit, not a physical claim.
"""
from fractions import Fraction

def mat_vec(M, v):
    return tuple(sum(a*b for a, b in zip(row, v)) for row in M)

def rank(M):
    A = [[Fraction(x) for x in row] for row in M]
    if not A:
        return 0
    m, n = len(A), len(A[0])
    r = 0
    for c in range(n):
        pivot = next((i for i in range(r, m) if A[i][c] != 0), None)
        if pivot is None:
            continue
        A[r], A[pivot] = A[pivot], A[r]
        q = A[r][c]
        A[r] = [x/q for x in A[r]]
        for i in range(m):
            if i != r and A[i][c] != 0:
                q = A[i][c]
                A[i] = [x-q*y for x, y in zip(A[i], A[r])]
        r += 1
        if r == m:
            break
    return r

def main():
    passed = 0
    def check(name, condition, detail):
        nonlocal passed
        if not condition:
            raise AssertionError(name)
        passed += 1
        print(f"PASS | {name} | {detail}")

    # Sum operator S: V^n -> V. Its kernel contains all contribution-tuples
    # whose vector sum is zero, including tuples of nonzero contributions.
    waves = ((1, 0), (-1, 1), (0, -1))
    total = tuple(sum(w[i] for w in waves) for i in range(2))
    check("01_sum_kernel_nonzero_inputs",
          total == (0, 0) and all(w != (0, 0) for w in waves),
          "nonzero contributions lie in the kernel of the sum map")

    # An observer P has a nontrivial kernel and hides a nonzero vector.
    px = ((1, 0),)
    delta = (0, 7)
    check("02_single_observer_kernel",
          mat_vec(px, delta) == (0,) and delta != (0, 0),
          "nonzero state difference is invisible to one observer")

    # Stack independent observers; rank two means injective on R^2.
    pxy = ((1, 0), (0, 1))
    check("03_joint_injective_full_space",
          rank(pxy) == 2 and mat_vec(pxy, delta) == delta,
          "full column rank preserves every vector in the 2D domain")

    # Repeated/collinear observers add no rank.
    predundant = ((1, 0), (2, 0), (-3, 0))
    check("04_redundant_observers",
          rank(predundant) == 1 and mat_vec(predundant, delta) == (0, 0, 0),
          "three collinear observers share the same blind direction")

    # Restricted attainable subspace U=span((0,1)): Px is not injective on
    # the whole R^2 but is injective on U? No: it maps U to zero, so fail.
    u_y = ((0, 1),)
    check("05_restricted_domain_can_still_fail",
          mat_vec(px, (0, 1)) == (0,) and rank(px) < 2,
          "restriction to an attainable subspace must be checked, not assumed")

    # Restricted attainable subspace U=span((1,1)): Px is injective on U.
    u_diag = ((1, 1),)
    check("06_restricted_domain_can_succeed",
          mat_vec(px, u_diag[0]) == (1,) and u_diag[0] != (0, 0),
          "one observer can be sufficient on a declared one-dimensional domain")

    # A pair of contributions may cancel in one component but not the whole.
    mixed = ((2, 1), (-2, 4))
    mixed_total = tuple(sum(w[i] for w in mixed) for i in range(2))
    check("07_component_zero_not_full_zero",
          mixed_total == (0, 5) and mixed_total != (0, 0),
          "one component cancels while another remains")

    # The X observer sees zero for this nonzero resultant.
    check("08_component_zero_is_observer_zero",
          mat_vec(px, mixed_total) == (0,) and mixed_total != (0, 0),
          "component cancellation produces a zero under the X projection")

    # Independent observer recovers remaining component.
    py = ((0, 1),)
    check("09_joint_observer_recovers_residual",
          mat_vec(py, mixed_total) == (5,) and
          (mat_vec(px, mixed_total), mat_vec(py, mixed_total)) == ((0,), (5,)),
          "joint X/Y observation distinguishes the nonzero resultant")

    # General kernel intersection for stacked linear maps: rank test.
    p1 = ((1, 0, 0),)
    p2 = ((0, 1, 0),)
    p3 = ((0, 0, 1),)
    stacked = p1 + p2 + p3
    check("10_kernel_intersection_trivial",
          rank(stacked) == 3,
          "three independent scalar observations have trivial joint kernel in 3D")

    # If observer count grows but rank does not, recoverability does not improve.
    repeated_3d = ((1, 0, 0), (2, 0, 0), (-1, 0, 0))
    check("11_count_not_rank",
          len(repeated_3d) == 3 and rank(repeated_3d) == 1,
          "number of observations is not the criterion; rank is")

    # For a finite list of attainable nonzero differences, exact injectivity
    # is checked pairwise by distinct outputs.
    domain = ((1, 0), (0, 1), (1, 1), (-1, 1))
    outputs = tuple(mat_vec(pxy, v) for v in domain)
    check("12_pairwise_recovery_on_declared_domain",
          len(set(outputs)) == len(domain),
          "joint observation is injective on the tested finite domain")

    print(f"TOTAL: {passed}/12")
    print("RESULT: finite exact linear-algebra checks passed")
    print("LIMIT: theorem is standard linear algebra under stated assumptions; no physical law established")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())

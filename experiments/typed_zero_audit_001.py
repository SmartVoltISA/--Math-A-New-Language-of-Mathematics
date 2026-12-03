#!/usr/bin/env python3
"""Ω-0 Typed Zero Audit 001 — exact finite counterexamples and identities."""
import numpy as np

def run():
    checks = {}
    checks["scalar_additive_identity"] = (0 + 7 == 7)
    checks["nonzero_terms_zero_resultant"] = (5 + (-5) == 0 and 5 != 0 and -5 != 0)

    relation_domain = set()
    relation_values = {-1, +1}
    checks["absence_not_relation_value"] = (len(relation_domain) == 0 and 0 not in relation_values)

    v = np.array([3.0, -3.0])
    checks["zero_sum_not_zero_components"] = (np.allclose(v.sum(), 0) and np.any(v != 0))

    zero_map = np.zeros((1, 2))
    projection = np.array([[1.0, 0.0]])
    x = np.array([0.0, 4.0])
    checks["zero_map_vs_projection_kernel"] = (
        np.allclose(zero_map @ x, 0) and np.allclose(projection @ x, 0)
        and np.any(x != 0) and np.any(projection != 0)
    )

    incidence = np.array([[-1, 0, 1], [1, -1, 0], [0, 1, -1]], dtype=int)
    cycle = np.array([1, 1, 1], dtype=int)
    checks["nonzero_chain_zero_boundary"] = (np.any(cycle != 0) and np.all(incidence @ cycle == 0))

    contributions = np.array([2.0, -1.0, -1.0])
    checks["zero_resultant_nonzero_contributions"] = (
        contributions.sum() == 0 and np.any(contributions != 0)
    )

    pi = np.array([[1.0, 0.0]])
    point = np.array([0.0, 5.0])
    checks["projection_zero_not_original_zero"] = (
        np.allclose(pi @ point, 0) and np.linalg.norm(point) > 0
    )

    closed_path = [(0, 1), (1, 2), (2, 0)]
    checks["nonempty_closed_path_not_empty_path"] = (
        len(closed_path) == 3 and closed_path[0][0] == closed_path[-1][1]
    )

    singular = np.array([[1.0, 0.0], [0.0, 0.0]])
    kernel_vector = np.array([0.0, 9.0])
    checks["singular_operator_nonzero_kernel"] = (
        np.linalg.matrix_rank(singular) < 2 and np.any(kernel_vector != 0)
        and np.allclose(singular @ kernel_vector, 0)
    )

    for name, passed in checks.items():
        print(f"{name}: {'PASS' if passed else 'FAIL'}")
    print(f"TOTAL: {sum(checks.values())}/{len(checks)}")
    if not all(checks.values()):
        raise SystemExit(1)

if __name__ == "__main__":
    run()

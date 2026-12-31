#!/usr/bin/env python3
"""Ω-Observer v1.0: finite deterministic tests of relative-zero observation.

This is a linear-algebra model, not a quantum-mechanical model.
"""
import numpy as np

def main():
    passed = 0
    def check(name, condition, detail):
        nonlocal passed
        if not condition:
            raise AssertionError(name)
        passed += 1
        print(f"PASS | {name} | {detail}")

    A = np.array([3.0, 4.0])
    B = np.array([3.0, -4.0])
    delta = A - B
    px = np.array([[1.0, 0.0]])
    py = np.array([[0.0, 1.0]])
    pxy = np.vstack((px, py))

    check("01_nonzero_source_difference", np.array_equal(delta, [0.0, 8.0]),
          "A-B=(0,8), so the source states are distinct")
    check("02_relative_zero_under_x", np.array_equal(px @ delta, [0.0]) and np.any(delta != 0),
          "X projection is zero although the source difference is nonzero")
    check("03_y_observer_detects_difference", np.array_equal(py @ delta, [8.0]),
          "Y projection retains the difference")
    check("04_joint_observer_reconstructs_difference",
          np.array_equal(pxy @ delta, delta) and np.linalg.matrix_rank(pxy) == 2,
          "joint X/Y observation is injective on R^2")
    parallel = np.array([[1.0, 0.0], [2.0, 0.0]])
    independent = np.array([[1.0, 0.0], [0.0, 1.0]])
    check("05_redundant_observers_do_not_restore_rank",
          np.linalg.matrix_rank(parallel) == 1,
          "two parallel measurements still have rank one")
    check("06_independent_observers_restore_rank",
          np.linalg.matrix_rank(independent) == 2,
          "two independent measurements have full rank in 2D")
    angles = np.deg2rad([0, 30, 45, 90, 135])
    responses = np.array([[np.cos(t), np.sin(t)] for t in angles]) @ delta
    check("07_projection_depends_on_orientation",
          np.isclose(responses[0], 0) and np.isclose(responses[3], 8)
          and np.all(responses[1:4] > 0),
          "rotating a one-dimensional observer changes its measured difference")
    # For a linear observer P, indistinguishable differences are exactly ker(P).
    test_vectors = np.array([[0, 1], [1, 0], [2, 0], [0, -3]], dtype=float)
    observed = (px @ test_vectors.T).ravel()
    check("08_zero_class_matches_kernel",
          np.array_equal(observed == 0, test_vectors[:, 0] == 0),
          "X-observer zero class is precisely ker(Px)")

    print(f"TOTAL: {passed}/8")
    print("RESULT: finite linear-algebra checks passed")
    print("LIMIT: no wavefunction, quantum measurement, probability, or physical law established")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())

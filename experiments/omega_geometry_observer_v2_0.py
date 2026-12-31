"""Omega Geometry Observer v2.0: uncertainty-aware active observer design."""
import numpy as np


def basis_from_normal(normal):
    n = np.asarray(normal, dtype=float)
    if n.shape != (4,) or not np.all(np.isfinite(n)):
        raise ValueError("normal must be a finite 4-vector")
    norm = np.linalg.norm(n)
    if norm <= 0:
        raise ValueError("normal must be nonzero")
    _, _, vh = np.linalg.svd((n / norm).reshape(1, 4), full_matrices=True)
    return vh[1:, :]


def information_matrix(observers, ridge=1e-9):
    """Fisher information for independent linear projected observations."""
    J = ridge * np.eye(4)
    for P, covariance in observers:
        P = np.asarray(P, dtype=float)
        C = np.asarray(covariance, dtype=float)
        if P.shape != (3, 4) or C.shape != (3, 3):
            raise ValueError("observer shapes must be (3,4) and (3,3)")
        if not np.allclose(C, C.T, atol=1e-10):
            raise ValueError("covariance must be symmetric")
        if np.linalg.eigvalsh(C)[0] <= 0:
            raise ValueError("covariance must be positive definite")
        J += P.T @ np.linalg.solve(C, P)
    return J


def score_candidate(existing, candidate, policy="logdet"):
    J0 = information_matrix(existing)
    P, C = candidate
    J1 = J0 + P.T @ np.linalg.solve(C, P)
    eig0 = np.linalg.eigvalsh(J0)
    eig1 = np.linalg.eigvalsh(J1)
    sign0, ld0 = np.linalg.slogdet(J0)
    sign1, ld1 = np.linalg.slogdet(J1)
    if sign0 <= 0 or sign1 <= 0:
        raise ValueError("information matrix must be positive definite")
    if policy == "logdet":
        score = ld1 - ld0
    elif policy == "weakest_direction":
        score = eig1[0] - eig0[0]
    elif policy == "trace":
        score = np.trace(np.linalg.inv(J0)) - np.trace(np.linalg.inv(J1))
    else:
        raise ValueError("unknown policy")
    return float(score), float(ld1 - ld0), float(eig1[0] - eig0[0])


def select_observer(existing, candidates, policy="logdet"):
    if not candidates:
        raise ValueError("candidate pool is empty")
    scored = [score_candidate(existing, item, policy) for item in candidates]
    index = int(np.argmax([x[0] for x in scored]))
    return {"index": index, "policy": policy, "score": scored[index][0],
            "logdet_gain": scored[index][1],
            "weakest_direction_gain": scored[index][2],
            "all_scores": [x[0] for x in scored]}


def make_observer(normal, variances):
    P = basis_from_normal(normal)
    variances = np.asarray(variances, dtype=float)
    if variances.shape == ():
        variances = np.repeat(variances, 3)
    if variances.shape != (3,) or np.any(variances <= 0):
        raise ValueError("variances must be three positive values")
    return P, np.diag(variances)


def self_tests():
    rng = np.random.default_rng(20270110)
    P = basis_from_normal([1, 2, 3, 4])
    assert P.shape == (3, 4)
    assert np.allclose(P @ P.T, np.eye(3), atol=1e-10)
    assert np.allclose(P @ np.array([1, 2, 3, 4.]) / np.linalg.norm([1,2,3,4]), 0, atol=1e-10)
    existing = [make_observer(rng.normal(size=4), [1, 1, 1]),
                make_observer(rng.normal(size=4), [1, 1, 1])]
    candidates = [make_observer(rng.normal(size=4), [1, 1, 1]) for _ in range(12)]
    for policy in ("logdet", "weakest_direction", "trace"):
        result = select_observer(existing, candidates, policy)
        assert 0 <= result["index"] < len(candidates)
        assert result["logdet_gain"] > 0
        assert result["weakest_direction_gain"] >= -1e-10
    try:
        make_observer([1, 0, 0, 0], [1, 0, 1])
    except ValueError:
        pass
    else:
        raise AssertionError("non-positive covariance accepted")
    return {"passed": 4, "total": 4}


if __name__ == "__main__":
    print(self_tests())

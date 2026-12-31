"""Omega Geometry Observer v2.1: active model-discrimination experiment."""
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


def make_observer(normal, variances):
    P = basis_from_normal(normal)
    v = np.asarray(variances, dtype=float)
    if v.shape == ():
        v = np.repeat(v, 3)
    if v.shape != (3,) or not np.all(np.isfinite(v)) or np.any(v <= 0):
        raise ValueError("variances must be three finite positive values")
    return P, np.diag(v)


def discrepancy_score(observer, discrepancy):
    """Squared Mahalanobis separation between two pre-registered model predictions."""
    P, C = observer
    d = P @ np.asarray(discrepancy, dtype=float)
    return float(d @ np.linalg.solve(C, d))


def select_discriminating_observer(candidates, discrepancy):
    if not candidates:
        raise ValueError("candidate pool must not be empty")
    scores = [discrepancy_score(item, discrepancy) for item in candidates]
    index = int(np.argmax(scores))
    return {"index": index, "score": scores[index], "scores": scores}


def classify_two_models(y, mean_h0, mean_h1, covariance):
    """Equal-prior Gaussian likelihood-ratio test with common covariance."""
    y = np.asarray(y, dtype=float)
    d = np.asarray(mean_h1, dtype=float) - np.asarray(mean_h0, dtype=float)
    C = np.asarray(covariance, dtype=float)
    llr = float(d @ np.linalg.solve(C, y - 0.5 * (mean_h0 + mean_h1)))
    return int(llr > 0), llr


def self_tests():
    P = basis_from_normal([1, 2, 3, 4])
    assert P.shape == (3, 4)
    assert np.allclose(P @ P.T, np.eye(3), atol=1e-10)
    assert np.allclose(P @ np.array([1., 2., 3., 4.]), 0, atol=1e-10)
    obs = [make_observer([1,0,0,0], [1,1,1]),
           make_observer([0,1,0,0], [1,1,1])]
    u = np.array([1., 0., 0., 0.])
    choice = select_discriminating_observer(obs, u)
    assert choice["index"] == 1
    pred, llr = classify_two_models(np.array([2.,0.,0.]),
                                    np.zeros(3), np.array([2.,0.,0.]), np.eye(3))
    assert pred == 1 and llr > 0
    try:
        make_observer([1,0,0,0], [1,0,1])
    except ValueError:
        pass
    else:
        raise AssertionError("non-positive variance accepted")
    return {"passed": 5, "total": 5}


if __name__ == "__main__":
    print(self_tests())

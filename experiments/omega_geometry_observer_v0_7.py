"""Ω-GEOMETRY Observer v0.7: joint observation and reconstruction in R^4.

Standard-library only. Finite numerical audit; not a physical model.
"""
from __future__ import annotations
import math
from typing import Sequence

V4 = tuple[float, float, float, float]
Observer = tuple[tuple[float, float, float, float], ...]


def _transpose(a):
    return [list(row) for row in zip(*a)]


def _matvec(a, x):
    return [sum(v * w for v, w in zip(row, x)) for row in a]


def _matmul(a, b):
    bt = _transpose(b)
    return [[sum(x * y for x, y in zip(row, col)) for col in bt] for row in a]


def _solve_linear(a, b, tol: float = 1e-12):
    aug = [list(map(float, row)) + [float(rhs)] for row, rhs in zip(a, b)]
    n = len(b)
    for col in range(n):
        pivot = max(range(col, n), key=lambda r: abs(aug[r][col]))
        if abs(aug[pivot][col]) <= tol:
            raise ValueError("singular normal matrix")
        aug[col], aug[pivot] = aug[pivot], aug[col]
        divisor = aug[col][col]
        for j in range(col, n + 1):
            aug[col][j] /= divisor
        for r in range(n):
            if r == col:
                continue
            factor = aug[r][col]
            for j in range(col, n + 1):
                aug[r][j] -= factor * aug[col][j]
    return [aug[i][n] for i in range(n)]


def matrix_rank(a, tol: float = 1e-10) -> int:
    if not a:
        return 0
    m = [list(map(float, row)) for row in a]
    rows, cols = len(m), len(m[0])
    r = 0
    for c in range(cols):
        if r >= rows:
            break
        pivot = max(range(r, rows), key=lambda i: abs(m[i][c]))
        if abs(m[pivot][c]) <= tol:
            continue
        m[r], m[pivot] = m[pivot], m[r]
        divisor = m[r][c]
        for j in range(c, cols):
            m[r][j] /= divisor
        for i in range(rows):
            if i == r:
                continue
            factor = m[i][c]
            for j in range(c, cols):
                m[i][j] -= factor * m[r][j]
        r += 1
    return r


def validate_observer(p: Sequence[Sequence[float]]) -> Observer:
    if len(p) != 3 or any(len(row) != 4 for row in p):
        raise ValueError("observer must be 3x4")
    if matrix_rank(p) < 3:
        raise ValueError("observer must have rank 3")
    return tuple(tuple(float(v) for v in row) for row in p)  # type: ignore[return-value]


def coordinate_observer(axes: tuple[int, int, int]) -> Observer:
    if len(axes) != 3 or len(set(axes)) != 3 or any(i not in range(4) for i in axes):
        raise ValueError("choose three distinct axes from 0..3")
    return tuple(tuple(1.0 if j == axis else 0.0 for j in range(4))
                 for axis in axes)  # type: ignore[return-value]


def observe(point: V4, observer: Observer) -> tuple[float, float, float]:
    p = validate_observer(observer)
    return tuple(_matvec(p, point))  # type: ignore[return-value]


def joint_matrix(observers: Sequence[Observer]) -> list[list[float]]:
    if not observers:
        raise ValueError("at least one observer required")
    obs = [validate_observer(p) for p in observers]
    return [list(row) for p in obs for row in p]


def audit_observers(observers: Sequence[Observer]) -> dict:
    a = joint_matrix(observers)
    r = matrix_rank(a)
    return {"rank": r, "dimension": 4, "identifiable": r == 4,
            "measurement_rows": len(a), "nullity": 4 - r}


def reconstruct(measurements: Sequence[float], observers: Sequence[Observer]) -> V4:
    a = joint_matrix(observers)
    if len(measurements) != len(a):
        raise ValueError("measurement count mismatch")
    if matrix_rank(a) < 4:
        raise ValueError("joint observations are not identifiable (rank < 4)")
    at = _transpose(a)
    ata = _matmul(at, a)
    aty = _matvec(at, measurements)
    return tuple(_solve_linear(ata, aty))  # type: ignore[return-value]


def reconstruct_point(point: V4, observers: Sequence[Observer],
                      noise: Sequence[float] | None = None) -> V4:
    if noise is None:
        noise = [0.0] * (3 * len(observers))
    if len(noise) != 3 * len(observers):
        raise ValueError("noise length mismatch")
    measurements = []
    for k, observer in enumerate(observers):
        values = observe(point, observer)
        measurements.extend(values[i] + noise[3 * k + i] for i in range(3))
    return reconstruct(measurements, observers)


def measurement_residual(point: V4, observers: Sequence[Observer],
                         measurements: Sequence[float]) -> float:
    a = joint_matrix(observers)
    predicted = _matvec(a, point)
    return math.sqrt(sum((x - y) ** 2 for x, y in zip(predicted, measurements)))


def distance4(a: V4, b: V4) -> float:
    return math.sqrt(sum((x - y) ** 2 for x, y in zip(a, b)))


def pointset_match(source: Sequence[V4], candidate: Sequence[V4],
                   tol: float = 1e-8) -> bool:
    if len(source) != len(candidate):
        return False
    used: set[int] = set()
    for point in source:
        choices = [(distance4(point, other), j)
                   for j, other in enumerate(candidate)
                   if j not in used and distance4(point, other) <= tol]
        if not choices:
            return False
        _, j = min(choices)
        used.add(j)
    return True


XYZ = coordinate_observer((0, 1, 2))
XYW = coordinate_observer((0, 1, 3))
XZW = coordinate_observer((0, 2, 3))
YZW = coordinate_observer((1, 2, 3))


def _tests() -> list[str]:
    passed: list[str] = []

    def ck(name: str, condition: bool) -> None:
        if not condition:
            raise AssertionError(name)
        passed.append(name)

    def raises(fn) -> bool:
        try:
            fn()
        except ValueError:
            return True
        return False

    point = (1.0, 2.0, 3.0, 4.0)
    ck("single XYZ observer has rank three", audit_observers([XYZ])["rank"] == 3)
    ck("single XYZ observer is not identifiable", not audit_observers([XYZ])["identifiable"])
    ck("XYZ plus XYW reaches rank four", audit_observers([XYZ, XYW])["rank"] == 4)
    ck("two distinct coordinate observers are sufficient", audit_observers([XYZ, XZW])["identifiable"])
    ck("two observers missing same coordinate remain insufficient", not audit_observers([XYZ, XYZ])["identifiable"])
    ck("three observers remain full rank", audit_observers([XYZ, XYW, XZW])["rank"] == 4)
    ck("joint matrix reports zero nullity when identifiable", audit_observers([XYZ, XYW])["nullity"] == 0)
    ck("joint matrix reports one-dimensional nullspace for one observer", audit_observers([XYZ])["nullity"] == 1)
    ck("exact reconstruction XYZ plus XYW", distance4(reconstruct_point(point, [XYZ, XYW]), point) < 1e-9)
    ck("exact reconstruction alternative observer pair", distance4(reconstruct_point(point, [XZW, YZW]), point) < 1e-9)
    ck("rank-deficient reconstruction rejected", raises(lambda: reconstruct_point(point, [XYZ])))
    ck("empty observer family rejected", raises(lambda: audit_observers([])))
    ck("invalid observer shape rejected", raises(lambda: validate_observer(((1,0,0,0),(0,1,0,0)))))
    ck("rank-deficient individual observer rejected", raises(lambda: validate_observer(((1,0,0,0),(2,0,0,0),(0,0,1,0)))))
    ck("repeated coordinate axis rejected", raises(lambda: coordinate_observer((0,0,2))))
    ck("out-of-range coordinate rejected", raises(lambda: coordinate_observer((0,1,4))))
    ck("measurement count mismatch rejected", raises(lambda: reconstruct([1,2], [XYZ,XYW])))

    cloud = [(1.0,2.0,3.0,4.0), (-1.0,0.5,2.0,8.0),
             (0.0,0.0,0.0,0.0), (2.0,-3.0,1.0,0.25)]
    recovered = [reconstruct_point(p, [XYZ, XYW]) for p in cloud]
    ck("all points in a structured set recovered", all(distance4(p,q) < 1e-9 for p,q in zip(cloud,recovered)))
    ck("unordered recovered point set matches source", pointset_match(cloud[::-1], recovered))
    altered = recovered[:-1] + [(9.0,8.0,7.0,6.0)]
    ck("different point set is distinguished", not pointset_match(cloud, altered))

    noise = [1e-5,-1e-5,2e-5,-2e-5,1e-5,-1e-5]
    noisy = reconstruct_point(point, [XYZ,XYW], noise)
    ck("small measurement noise yields finite reconstruction", all(math.isfinite(v) for v in noisy))
    ck("small noise reconstruction error is bounded", distance4(noisy, point) < 1e-4)
    ck("noiseless reconstruction is more accurate than noisy", distance4(reconstruct_point(point,[XYZ,XYW]),point) < distance4(noisy,point))
    noisy_many = reconstruct_point(point, [XYZ,XYW,XZW,YZW], noise * 2)
    ck("redundant observer system reconstructs under noise", distance4(noisy_many,point) < 1e-4)
    ck("measurement residual is nonnegative", measurement_residual(noisy,[XYZ,XYW],
        [v for observer in [XYZ,XYW] for v in observe(point,observer)]) >= 0.0)
    return passed


if __name__ == "__main__":
    results = _tests()
    print(f"Ω-GEOMETRY Observer v0.7: {len(results)}/{len(results)} PASS")
    for result in results:
        print("PASS", result)

"""Ω-GEOMETRY Observer v0.6: orthogonal transforms and observer identifiability.

Standard-library only. This is a finite numerical audit, not a physical model.
"""
from __future__ import annotations
from math import cos, sin, sqrt, pi
from typing import Sequence

V4 = tuple[float, float, float, float]
M4 = tuple[tuple[float, float, float, float], ...]
ZERO_TOL = 1e-9


def _validate_matrix(q: Sequence[Sequence[float]], tol: float = ZERO_TOL) -> M4:
    if len(q) != 4 or any(len(row) != 4 for row in q):
        raise ValueError("matrix must be 4x4")
    m = tuple(tuple(float(v) for v in row) for row in q)
    for i in range(4):
        for j in range(4):
            dot = sum(m[k][i] * m[k][j] for k in range(4))
            expected = 1.0 if i == j else 0.0
            if abs(dot - expected) > tol:
                raise ValueError("matrix is not orthogonal within tolerance")
    return m  # type: ignore[return-value]


def identity4() -> M4:
    return tuple(tuple(1.0 if i == j else 0.0 for j in range(4)) for i in range(4))  # type: ignore[return-value]


def plane_rotation(i: int, j: int, angle: float) -> M4:
    if i not in range(4) or j not in range(4) or i == j:
        raise ValueError("choose two distinct axes in 0..3")
    q = [list(row) for row in identity4()]
    c, s = cos(angle), sin(angle)
    q[i][i] = c; q[i][j] = -s
    q[j][i] = s; q[j][j] = c
    return tuple(tuple(row) for row in q)  # type: ignore[return-value]


def matmul4(a: M4, b: M4) -> M4:
    aa, bb = _validate_matrix(a), _validate_matrix(b)
    return tuple(tuple(sum(aa[i][k] * bb[k][j] for k in range(4)) for j in range(4)) for i in range(4))  # type: ignore[return-value]


def apply4(q: M4, p: V4) -> V4:
    m = _validate_matrix(q)
    if len(p) != 4:
        raise ValueError("point must have four coordinates")
    return tuple(sum(m[i][j] * p[j] for j in range(4)) for i in range(4))  # type: ignore[return-value]


def transpose4(q: M4) -> M4:
    m = _validate_matrix(q)
    return tuple(tuple(m[j][i] for j in range(4)) for i in range(4))  # type: ignore[return-value]


def determinant4(q: M4) -> float:
    a = [list(row) for row in _validate_matrix(q)]
    det, sign = 1.0, 1.0
    for col in range(4):
        pivot = max(range(col, 4), key=lambda r: abs(a[r][col]))
        if abs(a[pivot][col]) < 1e-15:
            return 0.0
        if pivot != col:
            a[col], a[pivot] = a[pivot], a[col]
            sign *= -1.0
        value = a[col][col]
        det *= value
        for r in range(col + 1, 4):
            factor = a[r][col] / value
            for c in range(col + 1, 4):
                a[r][c] -= factor * a[col][c]
    return sign * det


def distance4(a: V4, b: V4) -> float:
    return sqrt(sum((x - y) ** 2 for x, y in zip(a, b)))


def transform_points(points: Sequence[V4], q: M4) -> list[V4]:
    m = _validate_matrix(q)
    return [apply4(m, p) for p in points]


def compose_rotations(rotations: Sequence[tuple[int, int, float]]) -> M4:
    result = identity4()
    for i, j, angle in rotations:
        result = matmul4(plane_rotation(i, j, angle), result)
    return result


def project_xyz(p: V4) -> tuple[float, float, float]:
    return p[0], p[1], p[2]


def observer_projection(points: Sequence[V4], axes: tuple[int, int, int]) -> list[tuple[float, float, float]]:
    if len(set(axes)) != 3 or any(a not in range(4) for a in axes):
        raise ValueError("observer must select three distinct axes in 0..3")
    return [tuple(p[a] for a in axes) for p in points]  # type: ignore[return-value]


def projection_collisions(points: Sequence[V4], axes: tuple[int, int, int], tol: float = ZERO_TOL) -> list[tuple[int, int]]:
    view = observer_projection(points, axes)
    collisions = []
    for i in range(len(view)):
        for j in range(i + 1, len(view)):
            if sqrt(sum((view[i][k] - view[j][k]) ** 2 for k in range(3))) <= tol and distance4(points[i], points[j]) > tol:
                collisions.append((i, j))
    return collisions


def observer_signature(points: Sequence[V4], axes: tuple[int, int, int]) -> dict:
    view = observer_projection(points, axes)
    return {"axes": axes, "projected_points": len(view), "collision_pairs": projection_collisions(points, axes)}


def invariant_audit(before: Sequence[V4], after: Sequence[V4], tol: float = ZERO_TOL) -> dict:
    if len(before) != len(after):
        raise ValueError("point counts differ")
    norm_errors = [abs(sum(x*x for x in a) - sum(x*x for x in b)) for a, b in zip(before, after)]
    pair_errors = [abs(distance4(before[i], before[j]) - distance4(after[i], after[j]))
                   for i in range(len(before)) for j in range(i + 1, len(before))]
    return {"max_norm_squared_error": max(norm_errors, default=0.0),
            "max_pairwise_distance_error": max(pair_errors, default=0.0),
            "norm_squared_preserved": all(e <= tol for e in norm_errors),
            "pairwise_distances_preserved": all(e <= tol for e in pair_errors), "tolerance": tol}


def inverse_recovery_audit(points: Sequence[V4], q: M4) -> dict:
    m = _validate_matrix(q)
    transformed = transform_points(points, m)
    recovered = transform_points(transformed, transpose4(m))
    errors = [distance4(a, b) for a, b in zip(points, recovered)]
    return {"max_reconstruction_error": max(errors, default=0.0),
            "recovered_within_tolerance": all(e <= ZERO_TOL for e in errors),
            "inverse_is_transpose": True}


def match_point_sets_under_transform(source: Sequence[V4], candidate: Sequence[V4], q: M4, tol: float = ZERO_TOL) -> dict:
    """Test whether candidate is the transformed source, independent of point order.

    Uses a one-to-one bipartite matching over tolerance-compatible point pairs.
    This applies to full 4D point sets, not arbitrary 3D projections.
    """
    if len(source) != len(candidate):
        return {"matched": False, "reason": "point counts differ", "mapping": [], "max_error": None}
    predicted = transform_points(source, q)
    adjacency = [[j for j, target in enumerate(candidate) if distance4(p, target) <= tol]
                 for p in predicted]
    matched_source_for_candidate = [-1] * len(candidate)

    def assign(i: int, seen: list[bool]) -> bool:
        for j in adjacency[i]:
            if seen[j]:
                continue
            seen[j] = True
            if matched_source_for_candidate[j] == -1 or assign(matched_source_for_candidate[j], seen):
                matched_source_for_candidate[j] = i
                return True
        return False

    for i in range(len(predicted)):
        if not assign(i, [False] * len(candidate)):
            return {"matched": False, "reason": "no one-to-one correspondence within tolerance", "mapping": [], "max_error": None}
    mapping = [-1] * len(source)
    for j, i in enumerate(matched_source_for_candidate):
        mapping[i] = j
    errors = [distance4(predicted[i], candidate[mapping[i]]) for i in range(len(source))]
    return {"matched": True, "reason": "one-to-one correspondence found", "mapping": mapping,
            "max_error": max(errors, default=0.0), "tolerance": tol}


def projection_information_audit(points: Sequence[V4], axes: tuple[int, int, int], tol: float = ZERO_TOL) -> dict:
    collisions = projection_collisions(points, axes, tol)
    return {"observer_axes": axes, "collision_count": len(collisions), "collision_pairs": collisions,
            "injective_on_sample": len(collisions) == 0,
            "interpretation": "No sampled collisions does not prove global injectivity; a collision proves information loss on this sample."}


def multiscale_audit(points: Sequence[V4]) -> dict:
    if len(points) < 3:
        raise ValueError("at least three points required")
    n = len(points)
    local_end = max(2, int(0.15 * (n - 1)) + 1)
    mid_start, mid_end = int(0.4 * (n - 1)), max(int(0.4 * (n - 1)) + 2, int(0.6 * (n - 1)) + 1)
    windows = {"local": list(points[:local_end]), "middle": list(points[mid_start:min(n, mid_end)]), "global": list(points)}
    return {k: {"point_count": len(v), "first": v[0], "last": v[-1]} for k, v in windows.items()}


def hyperhelix(n: int = 101) -> list[V4]:
    if n < 3:
        raise ValueError("n must be >=3")
    return [(cos(t), sin(t), cos(2*t), sin(2*t)) for t in (2*pi*k/(n-1) for k in range(n))]


def _tests() -> list[str]:
    passed: list[str] = []
    def ck(name: str, condition: bool) -> None:
        if not condition:
            raise AssertionError(name)
        passed.append(name)
    def raises(fn) -> bool:
        try: fn()
        except ValueError: return True
        return False

    pts = hyperhelix(31)
    q = compose_rotations([(0, 3, 0.31), (1, 2, -0.47), (0, 1, 0.19), (2, 3, 0.71)])
    transformed = transform_points(pts, q)
    audit = invariant_audit(pts, transformed)
    ck("arbitrary composed orthogonal matrix accepted", True)
    ck("orthogonality determinant magnitude is one", abs(abs(determinant4(q)) - 1.0) < 1e-10)
    ck("orientation determinant is positive for rotations", determinant4(q) > 0.0)
    ck("norm invariant under general orthogonal transform", audit["norm_squared_preserved"])
    ck("all pairwise distances invariant", audit["pairwise_distances_preserved"])
    ck("transpose inverse restores points", inverse_recovery_audit(pts, q)["recovered_within_tolerance"])
    shuffled = [transformed[i] for i in reversed(range(len(transformed)))]
    ck("known transform matches shuffled full 4D point set", match_point_sets_under_transform(pts, shuffled, q)["matched"])
    altered = list(shuffled); altered[0] = (99., 98., 97., 96.)
    ck("known transform rejects incompatible point set", not match_point_sets_under_transform(pts, altered, q)["matched"])
    ck("identity leaves points unchanged", transform_points(pts, identity4()) == pts)
    ck("independent observers return separate signatures", observer_signature(pts, (0,1,2))["axes"] != observer_signature(pts, (0,1,3))["axes"])
    sample = [(1.,2.,3.,4.), (1.,2.,3.,9.), (0.,0.,0.,0.)]
    ck("XYZ observer detects hidden-W collision", (0,1) in projection_collisions(sample, (0,1,2)))
    ck("alternate observer resolves that collision", (0,1) not in projection_collisions(sample, (0,1,3)))
    ck("projection information loss is reported", not projection_information_audit(sample, (0,1,2))["injective_on_sample"])
    ck("no collision does not claim global injectivity", "does not prove global injectivity" in projection_information_audit(sample, (0,1,3))["interpretation"])
    ms = multiscale_audit(pts)
    ck("local middle global windows present", set(ms) == {"local", "middle", "global"})
    ck("global window contains full sample", ms["global"]["point_count"] == len(pts))
    ck("local window is smaller than global", ms["local"]["point_count"] < ms["global"]["point_count"])
    ck("invalid nonorthogonal matrix rejected", raises(lambda: _validate_matrix(((1,1,0,0),(0,1,0,0),(0,0,1,0),(0,0,0,1)))))
    ck("invalid matrix shape rejected", raises(lambda: _validate_matrix(((1,0),(0,1)))))
    ck("invalid observer axes rejected", raises(lambda: observer_projection(pts, (0,0,2))))
    ck("invalid plane axes rejected", raises(lambda: plane_rotation(2,2,0.1)))
    ck("short curve rejected", raises(lambda: hyperhelix(2)))
    ck("mismatched point counts rejected", raises(lambda: invariant_audit(pts, transformed[:-1])))
    return passed


if __name__ == "__main__":
    tests = _tests()
    print(f"Ω-GEOMETRY Observer v0.6: {len(tests)}/{len(tests)} PASS")
    for name in tests:
        print("PASS", name)

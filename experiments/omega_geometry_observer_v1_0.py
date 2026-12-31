"""Ω-GEOMETRY Observer v1.0: geometry-aware observer placement.

Searches for an additional 3D hyperplane observer that improves the
conditioning of a stacked 4D reconstruction system. Standard-library only.
"""
from __future__ import annotations
import itertools
import math

def transpose(a):
    return [list(row) for row in zip(*a)]

def matmul(a, b):
    bt = transpose(b)
    return [[sum(x*y for x, y in zip(row, col)) for col in bt] for row in a]

def matvec(a, x):
    return [sum(v*w for v, w in zip(row, x)) for row in a]

def dot(a, b):
    return sum(x*y for x, y in zip(a, b))

def length(v):
    return math.sqrt(dot(v, v))

def normalize(v):
    n = length(v)
    if n <= 1e-15:
        raise ValueError("normal vector must be nonzero")
    return tuple(x/n for x in v)

def jacobi_eigenvalues_symmetric(matrix, tol=1e-14, max_sweeps=1000):
    a = [list(map(float, row)) for row in matrix]
    n = len(a)
    if any(len(row) != n for row in a):
        raise ValueError("matrix must be square")
    for _ in range(max_sweeps):
        p = q = 0
        largest = 0.0
        for i in range(n):
            for j in range(i+1, n):
                if abs(a[i][j]) > largest:
                    p, q, largest = i, j, abs(a[i][j])
        if largest <= tol:
            break
        app, aqq, apq = a[p][p], a[q][q], a[p][q]
        tau = (aqq-app)/(2.0*apq)
        t = math.copysign(1.0, tau)/(abs(tau)+math.sqrt(1.0+tau*tau)) if tau else 1.0
        c = 1.0/math.sqrt(1.0+t*t)
        s = t*c
        for k in range(n):
            if k in (p,q):
                continue
            akp, akq = a[k][p], a[k][q]
            a[k][p] = a[p][k] = c*akp-s*akq
            a[k][q] = a[q][k] = s*akp+c*akq
        a[p][p] = app-t*apq
        a[q][q] = aqq+t*apq
        a[p][q] = a[q][p] = 0.0
    return sorted((a[i][i] for i in range(n)), reverse=True)

def observer_from_normal(normal):
    """Orthonormal 3x4 basis for the hyperplane perpendicular to normal."""
    n = normalize(normal)
    if len(n) != 4:
        raise ValueError("normal must have four components")
    basis = []
    for axis in range(4):
        v = [1.0 if j == axis else 0.0 for j in range(4)]
        projection = dot(v, n)
        v = [v[j]-projection*n[j] for j in range(4)]
        for q in basis:
            projection = dot(v, q)
            v = [v[j]-projection*q[j] for j in range(4)]
        nv = length(v)
        if nv > 1e-10:
            basis.append(tuple(x/nv for x in v))
        if len(basis) == 3:
            break
    if len(basis) != 3:
        raise ValueError("could not construct observer basis")
    return tuple(basis)

def joint_matrix(observers):
    if not observers:
        raise ValueError("at least one observer required")
    rows = []
    for p in observers:
        if len(p) != 3 or any(len(row) != 4 for row in p):
            raise ValueError("each observer must be 3x4")
        rows.extend([list(map(float, row)) for row in p])
    return rows

def singular_values_from_gram(a):
    gram = matmul(transpose(a), a)
    eigenvalues = jacobi_eigenvalues_symmetric(gram)
    return [math.sqrt(max(0.0, v)) for v in eigenvalues]

def conditioning_report(a, tol=1e-12):
    values = singular_values_from_gram(a)
    if not values:
        return {"rank": 0, "singular_values": [], "condition_number": math.inf}
    largest = values[0]
    positive = [v for v in values if v > tol*max(1.0, largest)]
    r = len(positive)
    cond = largest/positive[-1] if r == len(values) and positive else math.inf
    return {"rank": r, "singular_values": values, "condition_number": cond}

def qr_least_squares(a, b, tol=1e-14):
    m = [list(map(float, row)) for row in a]
    rhs = list(map(float, b))
    if not m or len(rhs) != len(m):
        raise ValueError("matrix/vector size mismatch")
    rows, cols = len(m), len(m[0])
    if rows < cols or any(len(row) != cols for row in m):
        raise ValueError("QR requires m>=n rectangular matrix")
    scale = max(abs(v) for row in m for v in row)
    for k in range(cols):
        norm = math.sqrt(sum(m[i][k]**2 for i in range(k, rows)))
        if norm <= tol*max(1.0, scale):
            raise ValueError("matrix is numerically rank deficient")
        alpha = -math.copysign(norm, m[k][k])
        v = [m[i][k] for i in range(k, rows)]
        v[0] -= alpha
        vv = dot(v, v)
        if vv <= tol*tol:
            raise ValueError("degenerate reflector")
        beta = 2.0/vv
        for j in range(k, cols):
            factor = beta*sum(v[i-k]*m[i][j] for i in range(k, rows))
            for i in range(k, rows):
                m[i][j] -= factor*v[i-k]
        factor = beta*sum(v[i-k]*rhs[i] for i in range(k, rows))
        for i in range(k, rows):
            rhs[i] -= factor*v[i-k]
        m[k][k] = alpha
        for i in range(k+1, rows):
            m[i][k] = 0.0
    x = [0.0]*cols
    for i in range(cols-1, -1, -1):
        if abs(m[i][i]) <= tol*max(1.0, scale):
            raise ValueError("matrix is numerically rank deficient")
        x[i] = (rhs[i]-sum(m[i][j]*x[j] for j in range(i+1, cols)))/m[i][i]
    return tuple(x)

def candidate_normals(grid_radius=2):
    """Deterministic projective grid; antipodal normals are equivalent."""
    found = {}
    for raw in itertools.product(range(-grid_radius, grid_radius+1), repeat=4):
        if not any(raw):
            continue
        first = next(v for v in raw if v)
        canonical = tuple(-v for v in raw) if first < 0 else tuple(raw)
        n = normalize(canonical)
        found[n] = n
    return sorted(found)

def optimize_next_observer(existing_normals, grid_radius=2):
    """Choose grid candidate minimizing combined condition number."""
    existing = [normalize(n) for n in existing_normals]
    if any(len(n) != 4 for n in existing):
        raise ValueError("all normals must be 4D")
    if not existing:
        raise ValueError("at least one existing observer is required")
    existing_observers = [observer_from_normal(n) for n in existing]
    before = conditioning_report(joint_matrix(existing_observers))
    best = None
    for candidate in candidate_normals(grid_radius):
        if any(abs(dot(candidate, n)) > 1.0-1e-12 for n in existing):
            continue
        trial = existing_observers + [observer_from_normal(candidate)]
        report = conditioning_report(joint_matrix(trial))
        item = (report["condition_number"], candidate, report)
        if best is None or item[:2] < best[:2]:
            best = item
    if best is None:
        raise ValueError("no distinct candidate observer found")
    return {
        "before": before,
        "candidate_normal": best[1],
        "after": best[2],
        "improved": best[0] < before["condition_number"],
        "grid_candidates": len(candidate_normals(grid_radius)),
    }

def reconstruct(point, normals, noise=None):
    observers = [observer_from_normal(n) for n in normals]
    a = joint_matrix(observers)
    if noise is None:
        noise = [0.0]*len(a)
    if len(noise) != len(a):
        raise ValueError("noise length mismatch")
    y = matvec(a, point)
    y = [v+e for v, e in zip(y, noise)]
    if conditioning_report(a)["rank"] < 4:
        raise ValueError("observer family is not identifiable")
    return qr_least_squares(a, y)

def _tests():
    passed = []
    def ck(name, condition):
        if not condition:
            raise AssertionError(name)
        passed.append(name)
    def raises(fn):
        try:
            fn()
        except ValueError:
            return True
        return False
    n0 = (1.0,0.0,0.0,0.0)
    n1 = (1.0,0.1,0.0,0.0)
    ck("normal normalization is unit length", abs(length(normalize((1,2,3,4)))-1.0)<1e-12)
    ck("zero normal rejected", raises(lambda: normalize((0,0,0,0))))
    ck("observer basis has three rows", len(observer_from_normal(n0))==3)
    p = observer_from_normal((1,2,3,4))
    ck("observer rows are orthonormal", all(abs(dot(p[i],p[j])-(1.0 if i==j else 0.0))<1e-10 for i in range(3) for j in range(3)))
    ck("observer rows are perpendicular to normal", all(abs(dot(row,normalize((1,2,3,4))))<1e-10 for row in p))
    ck("invalid normal dimension rejected", raises(lambda: observer_from_normal((1,2,3))))
    ck("one observer is rank three", conditioning_report(joint_matrix([observer_from_normal(n0)]))["rank"]==3)
    ck("two nonparallel observers are full rank", conditioning_report(joint_matrix([observer_from_normal(n0),observer_from_normal(n1)]))["rank"]==4)
    ck("parallel observers are rank deficient", conditioning_report(joint_matrix([observer_from_normal(n0),observer_from_normal(n0)]))["rank"]==3)
    before = conditioning_report(joint_matrix([observer_from_normal(n0),observer_from_normal(n1)]))
    opt = optimize_next_observer([n0,n1],2)
    after_normals = [n0,n1,opt["candidate_normal"]]
    after = conditioning_report(joint_matrix([observer_from_normal(n) for n in after_normals]))
    ck("optimizer returns a distinct candidate", abs(dot(opt["candidate_normal"],normalize(n0)))<1-1e-12 and abs(dot(opt["candidate_normal"],normalize(n1)))<1-1e-12)
    ck("optimizer improves near-parallel configuration", after["condition_number"] < before["condition_number"])
    ck("reported optimized condition matches recomputation", abs(after["condition_number"]-opt["after"]["condition_number"])<1e-8)
    ck("optimizer preserves full rank", after["rank"]==4)
    ck("candidate search is deterministic", optimize_next_observer([n0,n1],2)["candidate_normal"]==opt["candidate_normal"])
    ck("grid contains multiple candidate directions", opt["grid_candidates"]>100)
    point=(1.0,2.0,3.0,4.0)
    recovered=reconstruct(point,[n0,n1,opt["candidate_normal"]])
    ck("optimized observer family reconstructs exact point", math.dist(recovered,point)<1e-9)
    noise=[1e-6]*9
    noisy=reconstruct(point,[n0,n1,opt["candidate_normal"]],noise)
    ck("noisy reconstruction is finite", all(math.isfinite(v) for v in noisy))
    ck("noisy reconstruction error is bounded", math.dist(noisy,point)<1e-3)
    ck("noise length mismatch rejected", raises(lambda: reconstruct(point,[n0,n1],[0.0])))
    ck("empty optimizer input rejected", raises(lambda: optimize_next_observer([])))
    ck("invalid normal list dimension rejected", raises(lambda: optimize_next_observer([(1,2,3)],2)))
    return passed

if __name__ == "__main__":
    tests=_tests()
    print(f"Ω-GEOMETRY Observer v1.0: {len(tests)}/{len(tests)} PASS")
    for test in tests:
        print("PASS",test)
    start=[(1.0,0.0,0.0,0.0),(1.0,0.1,0.0,0.0)]
    result=optimize_next_observer(start,2)
    print("\nOPTIMIZATION RESULT")
    print(result)

"""Ω-GEOMETRY Observer v0.8.

Stable least-squares reconstruction with Householder QR, singular-value
diagnostics (Jacobi eigenvalue iteration on A^T A), and noise audits.
Standard-library only. This is a numerical model, not a physical claim.
"""
from __future__ import annotations
import math

def transpose(a):
    return [list(row) for row in zip(*a)]

def matvec(a, x):
    return [sum(v*w for v, w in zip(row, x)) for row in a]

def matmul(a, b):
    bt = transpose(b)
    return [[sum(x*y for x, y in zip(row, col)) for col in bt] for row in a]

def rank(a, tol=1e-10):
    if not a:
        return 0
    m = [list(map(float, row)) for row in a]
    rows, cols = len(m), len(m[0])
    r = 0
    scale = max((abs(v) for row in m for v in row), default=0.0)
    threshold = tol * max(1.0, scale)
    for c in range(cols):
        if r >= rows:
            break
        p = max(range(r, rows), key=lambda i: abs(m[i][c]))
        if abs(m[p][c]) <= threshold:
            continue
        m[r], m[p] = m[p], m[r]
        d = m[r][c]
        for j in range(c, cols):
            m[r][j] /= d
        for i in range(rows):
            if i == r:
                continue
            f = m[i][c]
            for j in range(c, cols):
                m[i][j] -= f * m[r][j]
        r += 1
    return r

def validate_observer(p):
    if len(p) != 3 or any(len(row) != 4 for row in p):
        raise ValueError("observer must be 3x4")
    if rank(p) < 3:
        raise ValueError("observer must have rank 3")
    return tuple(tuple(float(v) for v in row) for row in p)

def coordinate_observer(axes):
    if len(axes) != 3 or len(set(axes)) != 3 or any(i not in range(4) for i in axes):
        raise ValueError("choose three distinct axes from 0..3")
    return tuple(tuple(1.0 if j == axis else 0.0 for j in range(4)) for axis in axes)

def observe(point, observer):
    return tuple(matvec(validate_observer(observer), point))

def joint_matrix(observers):
    if not observers:
        raise ValueError("at least one observer required")
    return [list(row) for observer in observers for row in validate_observer(observer)]

def jacobi_eigenvalues_symmetric(matrix, tol=1e-14, max_sweeps=100):
    """Eigenvalues of a small real symmetric matrix using Jacobi rotations."""
    a = [list(map(float, row)) for row in matrix]
    n = len(a)
    if any(len(row) != n for row in a):
        raise ValueError("matrix must be square")
    if n == 0:
        return []
    for _ in range(max_sweeps):
        p, q, largest = 0, 0, 0.0
        for i in range(n):
            for j in range(i + 1, n):
                if abs(a[i][j]) > largest:
                    p, q, largest = i, j, abs(a[i][j])
        if largest <= tol:
            break
        app, aqq, apq = a[p][p], a[q][q], a[p][q]
        tau = (aqq - app) / (2.0 * apq)
        t = math.copysign(1.0, tau) / (abs(tau) + math.sqrt(1.0 + tau*tau)) if tau != 0 else 1.0
        c = 1.0 / math.sqrt(1.0 + t*t)
        s = t*c
        for k in range(n):
            if k in (p, q):
                continue
            akp, akq = a[k][p], a[k][q]
            a[k][p] = a[p][k] = c*akp - s*akq
            a[k][q] = a[q][k] = s*akp + c*akq
        a[p][p] = app - t*apq
        a[q][q] = aqq + t*apq
        a[p][q] = a[q][p] = 0.0
    return sorted((a[i][i] for i in range(n)), reverse=True)

def singular_values(a):
    if not a:
        return []
    at = transpose(a)
    gram = matmul(at, a)
    eigenvalues = jacobi_eigenvalues_symmetric(gram)
    return [math.sqrt(max(0.0, value)) for value in eigenvalues]

def conditioning_report(a, tol=1e-12):
    values = singular_values(a)
    if not values:
        return {"rank": 0, "singular_values": [], "condition_number": math.inf}
    largest = values[0]
    positive = [v for v in values if v > tol * max(1.0, largest)]
    r = len(positive)
    condition = largest / positive[-1] if r == len(values) and positive else math.inf
    return {"rank": r, "singular_values": values, "condition_number": condition}

def qr_least_squares(a, b, tol=1e-12):
    """Householder QR least-squares solver for m>=n and full column rank."""
    m = [list(map(float, row)) for row in a]
    rhs = list(map(float, b))
    if not m or len(rhs) != len(m):
        raise ValueError("matrix/vector size mismatch")
    rows, cols = len(m), len(m[0])
    if rows < cols or any(len(row) != cols for row in m):
        raise ValueError("QR solver requires a rectangular m>=n matrix")
    scale = max((abs(v) for row in m for v in row), default=0.0)
    for k in range(cols):
        norm = math.sqrt(sum(m[i][k]**2 for i in range(k, rows)))
        if norm <= tol * max(1.0, scale):
            raise ValueError("matrix is rank deficient")
        alpha = -math.copysign(norm, m[k][k])
        v = [m[i][k] for i in range(k, rows)]
        v[0] -= alpha
        vv = sum(x*x for x in v)
        if vv <= tol*tol:
            raise ValueError("degenerate Householder reflector")
        beta = 2.0 / vv
        for j in range(k, cols):
            dot = sum(v[i-k] * m[i][j] for i in range(k, rows))
            factor = beta * dot
            for i in range(k, rows):
                m[i][j] -= factor * v[i-k]
        dotb = sum(v[i-k] * rhs[i] for i in range(k, rows))
        factorb = beta * dotb
        for i in range(k, rows):
            rhs[i] -= factorb * v[i-k]
        m[k][k] = alpha
        for i in range(k+1, rows):
            m[i][k] = 0.0
    x = [0.0] * cols
    for i in range(cols-1, -1, -1):
        if abs(m[i][i]) <= tol * max(1.0, scale):
            raise ValueError("matrix is rank deficient")
        x[i] = (rhs[i] - sum(m[i][j]*x[j] for j in range(i+1, cols))) / m[i][i]
    return tuple(x)

def reconstruct(measurements, observers):
    a = joint_matrix(observers)
    if len(measurements) != len(a):
        raise ValueError("measurement count mismatch")
    if conditioning_report(a)["rank"] < 4:
        raise ValueError("joint observations are not identifiable (rank < 4)")
    return qr_least_squares(a, measurements)

def reconstruct_point(point, observers, noise=None):
    if noise is None:
        noise = [0.0] * (3 * len(observers))
    if len(noise) != 3 * len(observers):
        raise ValueError("noise length mismatch")
    y = []
    for k, observer in enumerate(observers):
        y.extend([v + noise[3*k+i] for i, v in enumerate(observe(point, observer))])
    return reconstruct(y, observers)

def distance(a, b):
    return math.sqrt(sum((x-y)**2 for x, y in zip(a, b)))

def measurement_residual(point, observers, measurements):
    predicted = matvec(joint_matrix(observers), point)
    return math.sqrt(sum((x-y)**2 for x, y in zip(predicted, measurements)))

XYZ = coordinate_observer((0, 1, 2))
XYW = coordinate_observer((0, 1, 3))
XZW = coordinate_observer((0, 2, 3))
YZW = coordinate_observer((1, 2, 3))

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
    point = (1.0, 2.0, 3.0, 4.0)
    pair = [XYZ, XYW]
    four = [XYZ, XYW, XZW, YZW]
    a_pair = joint_matrix(pair)
    a_four = joint_matrix(four)
    exact = reconstruct_point(point, pair)
    ck("single observer is rank deficient", conditioning_report(joint_matrix([XYZ]))["rank"] == 3)
    ck("independent pair has full column rank", conditioning_report(a_pair)["rank"] == 4)
    ck("redundant four-observer system has full rank", conditioning_report(a_four)["rank"] == 4)
    ck("identical observers do not restore missing dimension", conditioning_report(joint_matrix([XYZ, XYZ]))["rank"] == 3)
    ck("QR reconstructs exact point", distance(exact, point) < 1e-10)
    ck("alternative observer pair reconstructs", distance(reconstruct_point(point,[XZW,YZW]),point) < 1e-10)
    ck("redundant observer reconstruction works", distance(reconstruct_point(point,four),point) < 1e-10)
    ck("singular values are descending", all(singular_values(a_pair)[i] >= singular_values(a_pair)[i+1] for i in range(3)))
    ck("singular values are nonnegative", all(v >= 0 for v in singular_values(a_pair)))
    ck("coordinate pair condition number is finite", math.isfinite(conditioning_report(a_pair)["condition_number"]))
    ck("redundant system condition number is finite", math.isfinite(conditioning_report(a_four)["condition_number"]))
    ck("rank-deficient QR input rejected", raises(lambda: qr_least_squares(joint_matrix([XYZ]), [1,2,3])))
    ck("underdetermined QR input rejected", raises(lambda: qr_least_squares([[1,0,0],[0,1,0]], [1,2])))
    ck("measurement count mismatch rejected", raises(lambda: reconstruct([1,2],pair)))
    ck("noise length mismatch rejected", raises(lambda: reconstruct_point(point,pair,[0.0])))
    ck("empty observer family rejected", raises(lambda: joint_matrix([])))
    ck("invalid observer shape rejected", raises(lambda: validate_observer(((1,0,0,0),(0,1,0,0)))))
    ck("rank-deficient observer rejected", raises(lambda: validate_observer(((1,0,0,0),(2,0,0,0),(0,0,1,0)))))
    ck("repeated axis rejected", raises(lambda: coordinate_observer((0,0,2))))
    ck("out-of-range axis rejected", raises(lambda: coordinate_observer((0,1,4))))
    ck("Jacobi eigenvalues for diagonal matrix", jacobi_eigenvalues_symmetric([[9,0],[0,4]]) == [9.0,4.0])
    ck("Jacobi eigenvalues for symmetric coupled matrix", max(abs(x-y) for x,y in zip(jacobi_eigenvalues_symmetric([[2,1],[1,2]]),[3.0,1.0])) < 1e-10)
    ck("zero matrix has infinite condition number", math.isinf(conditioning_report([[0,0,0,0]])["condition_number"]))
    ck("noise-free error is near zero", distance(exact,point) < 1e-10)
    noise = [1e-5,-1e-5,2e-5,-2e-5,1e-5,-1e-5]
    noisy_pair = reconstruct_point(point,pair,noise)
    noisy_four = reconstruct_point(point,four,noise*2)
    ck("noisy pair estimate is finite", all(math.isfinite(v) for v in noisy_pair))
    ck("noisy redundant estimate is finite", all(math.isfinite(v) for v in noisy_four))
    ck("tested noisy pair error is bounded", distance(noisy_pair,point) < 1e-4)
    ck("tested noisy redundant error is bounded", distance(noisy_four,point) < 1e-4)
    ck("redundant exact measurements preserve exact point", distance(reconstruct_point(point,four),point) < 1e-10)
    ck("residual is zero for exact consistent data", measurement_residual(point,pair,[v for obs in pair for v in observe(point,obs)]) < 1e-12)
    ck("residual is nonnegative", measurement_residual(point,pair,[0.0]*6) >= 0.0)
    return passed

if __name__ == "__main__":
    results = _tests()
    print(f"Ω-GEOMETRY Observer v0.8: {len(results)}/{len(results)} PASS")
    for result in results:
        print("PASS", result)

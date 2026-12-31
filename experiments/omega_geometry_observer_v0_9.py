"""Ω-GEOMETRY Observer v0.9: near-dependence and noise amplification audit.

Standard-library numerical experiment. It distinguishes algebraic rank from
practical stability. The constructed observer family is intentionally
near-dependent; it is not a physical sensor model.
"""
import math

def transpose(a):
    return [list(row) for row in zip(*a)]

def matmul(a, b):
    bt = transpose(b)
    return [[sum(x*y for x, y in zip(row, col)) for col in bt] for row in a]

def matvec(a, x):
    return [sum(v*w for v, w in zip(row, x)) for row in a]

def jacobi_eigenvalues_symmetric(matrix, tol=1e-15, max_sweeps=1000):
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

def singular_values(a):
    return [math.sqrt(max(0.0, v)) for v in
            jacobi_eigenvalues_symmetric(matmul(transpose(a), a))]

def conditioning_report(a, tol=1e-12):
    values = singular_values(a)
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
        norm = math.sqrt(sum(m[i][k]**2 for i in range(k,rows)))
        if norm <= tol*max(1.0,scale):
            raise ValueError("matrix is numerically rank deficient")
        alpha = -math.copysign(norm,m[k][k])
        v = [m[i][k] for i in range(k,rows)]
        v[0] -= alpha
        vv = sum(x*x for x in v)
        if vv <= tol*tol:
            raise ValueError("degenerate reflector")
        beta = 2.0/vv
        for j in range(k,cols):
            factor = beta*sum(v[i-k]*m[i][j] for i in range(k,rows))
            for i in range(k,rows):
                m[i][j] -= factor*v[i-k]
        factor = beta*sum(v[i-k]*rhs[i] for i in range(k,rows))
        for i in range(k,rows):
            rhs[i] -= factor*v[i-k]
        m[k][k] = alpha
        for i in range(k+1,rows):
            m[i][k] = 0.0
    x = [0.0]*cols
    for i in range(cols-1,-1,-1):
        if abs(m[i][i]) <= tol*max(1.0,scale):
            raise ValueError("matrix is numerically rank deficient")
        x[i] = (rhs[i]-sum(m[i][j]*x[j] for j in range(i+1,cols)))/m[i][i]
    return tuple(x)

def observer_pair(epsilon):
    if epsilon < 0.0:
        raise ValueError("epsilon must be nonnegative")
    first = [[1,0,0,0],[0,1,0,0],[0,0,1,0]]
    second = [[1,0,0,0],[0,1,0,0],[0,0,1,epsilon]]
    return first, second

def audit_epsilon(epsilon, noise_amplitude=1e-6):
    first, second = observer_pair(epsilon)
    a = first+second
    report = conditioning_report(a)
    point = (1.0,2.0,3.0,4.0)
    y = matvec(a,point)
    y[-1] += noise_amplitude
    estimate = qr_least_squares(a,y)
    return {
        "epsilon": epsilon,
        "rank": report["rank"],
        "condition_number": report["condition_number"],
        "smallest_singular_value": report["singular_values"][-1],
        "reconstruction_error": math.dist(point,estimate),
        "estimated_w": estimate[3],
    }

def _tests():
    passed=[]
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
    rows=[audit_epsilon(e) for e in (1e-1,1e-2,1e-3,1e-4,1e-5,1e-6)]
    ck("all positive epsilon cases retain algebraic full rank", all(r["rank"]==4 for r in rows))
    ck("condition number increases as epsilon shrinks", all(rows[i+1]["condition_number"]>rows[i]["condition_number"] for i in range(5)))
    ck("smallest singular value decreases as epsilon shrinks", all(rows[i+1]["smallest_singular_value"]<rows[i]["smallest_singular_value"] for i in range(5)))
    ck("fixed measurement noise causes larger error as epsilon shrinks", all(rows[i+1]["reconstruction_error"]>rows[i]["reconstruction_error"] for i in range(5)))
    ck("epsilon 1e-1 error is finite", math.isfinite(rows[0]["reconstruction_error"]))
    ck("epsilon 1e-6 error is finite", math.isfinite(rows[-1]["reconstruction_error"]))
    ck("epsilon zero loses identifiability", conditioning_report(observer_pair(0.0)[0]+observer_pair(0.0)[1])["rank"]==3)
    ck("epsilon zero has infinite condition number", math.isinf(conditioning_report(observer_pair(0.0)[0]+observer_pair(0.0)[1])["condition_number"]))
    ck("noise-free reconstruction remains accurate at epsilon 1e-6",
       math.dist(qr_least_squares(observer_pair(1e-6)[0]+observer_pair(1e-6)[1],
       matvec(observer_pair(1e-6)[0]+observer_pair(1e-6)[1],(1.,2.,3.,4.))),(1.,2.,3.,4.))<1e-8)
    ck("noise amplification ratio follows inverse epsilon trend",
       abs(rows[-1]["reconstruction_error"]/rows[0]["reconstruction_error"]-100000)<1.0)
    ck("negative epsilon rejected", raises(lambda: observer_pair(-1.0)))
    ck("QR rejects underdetermined matrix", raises(lambda: qr_least_squares([[1,0],[0,1]], [1,2])))
    ck("QR rejects mismatched vector", raises(lambda: qr_least_squares([[1,0],[0,1]], [1])))
    ck("singular values are sorted descending", all(rows[0]["smallest_singular_value"]<=v for v in singular_values(observer_pair(.1)[0]+observer_pair(.1)[1])))
    ck("zero noise gives exact reconstruction", math.dist(qr_least_squares(observer_pair(.01)[0]+observer_pair(.01)[1],
       matvec(observer_pair(.01)[0]+observer_pair(.01)[1],(1.,2.,3.,4.))),(1.,2.,3.,4.))<1e-10)
    return passed

if __name__=="__main__":
    tests=_tests()
    print(f"Ω-GEOMETRY Observer v0.9: {len(tests)}/{len(tests)} PASS")
    for name in tests:
        print("PASS",name)
    print("\\nNoise amplification sweep (noise amplitude = 1e-6):")
    for epsilon in (1e-1,1e-2,1e-3,1e-4,1e-5,1e-6):
        print(audit_epsilon(epsilon))

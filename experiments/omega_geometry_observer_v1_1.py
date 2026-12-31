"""Ω-GEOMETRY Observer v1.1: adaptive sequential observer selection."""
from __future__ import annotations
import itertools
import math

def transpose(a): return [list(row) for row in zip(*a)]
def matmul(a,b):
    bt=transpose(b)
    return [[sum(x*y for x,y in zip(row,col)) for col in bt] for row in a]
def matvec(a,x): return [sum(v*w for v,w in zip(row,x)) for row in a]
def dot(a,b): return sum(x*y for x,y in zip(a,b))
def norm(v): return math.sqrt(dot(v,v))
def normalize(v):
    n=norm(v)
    if len(v)!=4 or n<=1e-15: raise ValueError("normal must be a nonzero 4D vector")
    return tuple(x/n for x in v)

def observer_from_normal(normal):
    n=normalize(normal); basis=[]
    for axis in range(4):
        v=[1.0 if j==axis else 0.0 for j in range(4)]
        d=dot(v,n); v=[v[j]-d*n[j] for j in range(4)]
        for q in basis:
            d=dot(v,q); v=[v[j]-d*q[j] for j in range(4)]
        nv=norm(v)
        if nv>1e-10: basis.append(tuple(x/nv for x in v))
        if len(basis)==3: break
    if len(basis)!=3: raise ValueError("failed to construct observer")
    return tuple(basis)

def joint_matrix(normals):
    if not normals: raise ValueError("at least one observer required")
    return [list(row) for n in normals for row in observer_from_normal(n)]

def jacobi_eigenvalues_symmetric(matrix,tol=1e-14,max_sweeps=1000):
    a=[list(map(float,row)) for row in matrix]; n=len(a)
    if any(len(row)!=n for row in a): raise ValueError("matrix must be square")
    for _ in range(max_sweeps):
        p=q=0; largest=0.0
        for i in range(n):
            for j in range(i+1,n):
                if abs(a[i][j])>largest: p,q,largest=i,j,abs(a[i][j])
        if largest<=tol: break
        app,aqq,apq=a[p][p],a[q][q],a[p][q]
        tau=(aqq-app)/(2*apq)
        t=math.copysign(1.0,tau)/(abs(tau)+math.sqrt(1+tau*tau)) if tau else 1.0
        c=1/math.sqrt(1+t*t); s=t*c
        for k in range(n):
            if k in (p,q): continue
            akp,akq=a[k][p],a[k][q]
            a[k][p]=a[p][k]=c*akp-s*akq
            a[k][q]=a[q][k]=s*akp+c*akq
        a[p][p]=app-t*apq; a[q][q]=aqq+t*apq
        a[p][q]=a[q][p]=0.0
    return sorted((a[i][i] for i in range(n)),reverse=True)

def singular_values(a):
    return [math.sqrt(max(0.0,x)) for x in jacobi_eigenvalues_symmetric(matmul(transpose(a),a))]
def conditioning_report(a,tol=1e-12):
    s=singular_values(a)
    if not s: return {"rank":0,"singular_values":[],"condition_number":math.inf}
    positive=[x for x in s if x>tol*max(1.0,s[0])]
    r=len(positive)
    return {"rank":r,"singular_values":s,"condition_number":s[0]/positive[-1] if r==4 else math.inf}

def candidate_normals(grid_radius=2):
    if grid_radius<1: raise ValueError("grid_radius must be >= 1")
    found={}
    for raw in itertools.product(range(-grid_radius,grid_radius+1),repeat=4):
        if not any(raw): continue
        first=next(x for x in raw if x)
        key=tuple(-x for x in raw) if first<0 else tuple(raw)
        n=normalize(key); found[n]=n
    return sorted(found)

def qr_least_squares(a,b,tol=1e-14):
    m=[list(map(float,row)) for row in a]; rhs=list(map(float,b))
    if not m or len(rhs)!=len(m): raise ValueError("matrix/vector size mismatch")
    rows,cols=len(m),len(m[0])
    if rows<cols or any(len(row)!=cols for row in m): raise ValueError("QR requires m>=n")
    scale=max(abs(v) for row in m for v in row)
    for k in range(cols):
        z=math.sqrt(sum(m[i][k]**2 for i in range(k,rows)))
        if z<=tol*max(1.0,scale): raise ValueError("rank deficient matrix")
        alpha=-math.copysign(z,m[k][k]); v=[m[i][k] for i in range(k,rows)]; v[0]-=alpha
        vv=dot(v,v)
        if vv<=tol*tol: raise ValueError("degenerate reflector")
        beta=2.0/vv
        for j in range(k,cols):
            f=beta*sum(v[i-k]*m[i][j] for i in range(k,rows))
            for i in range(k,rows): m[i][j]-=f*v[i-k]
        f=beta*sum(v[i-k]*rhs[i] for i in range(k,rows))
        for i in range(k,rows): rhs[i]-=f*v[i-k]
        m[k][k]=alpha
        for i in range(k+1,rows): m[i][k]=0.0
    x=[0.0]*cols
    for i in range(cols-1,-1,-1):
        if abs(m[i][i])<=tol*max(1.0,scale): raise ValueError("rank deficient matrix")
        x[i]=(rhs[i]-sum(m[i][j]*x[j] for j in range(i+1,cols)))/m[i][i]
    return tuple(x)

def reconstruct(measurements,normals):
    a=joint_matrix(normals)
    if len(measurements)!=len(a): raise ValueError("measurement count mismatch")
    if conditioning_report(a)["rank"]<4: raise ValueError("observer family is not identifiable")
    return qr_least_squares(a,measurements)

def adaptive_select(initial_normals,grid_radius=2,max_observers=5,target_condition=2.0,min_relative_gain=1e-6):
    """Greedily add the candidate giving the best condition number."""
    if not initial_normals: raise ValueError("initial observer family is empty")
    if max_observers<len(initial_normals): raise ValueError("max_observers below initial count")
    if target_condition<=0 or min_relative_gain<0: raise ValueError("invalid stopping threshold")
    normals=[normalize(n) for n in initial_normals]
    report=conditioning_report(joint_matrix(normals))
    history=[{"step":0,"count":len(normals),"rank":report["rank"],
              "condition_number":report["condition_number"],
              "smallest_singular_value":report["singular_values"][-1]}]
    pool=candidate_normals(grid_radius)
    while len(normals)<max_observers and report["condition_number"]>target_condition:
        best=None
        for candidate in pool:
            if any(abs(dot(candidate,n))>1.0-1e-12 for n in normals): continue
            r=conditioning_report(joint_matrix(normals+[candidate]))
            if r["rank"]<4: continue
            key=(r["condition_number"],-r["singular_values"][-1],candidate)
            if best is None or key<best[0]: best=(key,candidate,r)
        if best is None: break
        old=report["condition_number"]; new=best[2]["condition_number"]
        gain=(old-new)/old if math.isfinite(old) else 1.0
        if gain<min_relative_gain: break
        normals.append(best[1]); report=best[2]
        history.append({"step":len(history),"count":len(normals),"rank":report["rank"],
                        "condition_number":report["condition_number"],
                        "smallest_singular_value":report["singular_values"][-1],
                        "added_normal":best[1],"relative_gain":gain})
    return {"normals":normals,"report":report,"history":history,
            "stopped_by_target":report["condition_number"]<=target_condition,
            "observer_budget_reached":len(normals)>=max_observers}

def simulate_measurements(point,normals,noise=None):
    a=joint_matrix(normals)
    if noise is None: noise=[0.0]*len(a)
    if len(noise)!=len(a): raise ValueError("noise length mismatch")
    return [v+e for v,e in zip(matvec(a,point),noise)]

def _tests():
    passed=[]
    def ck(n,c):
        if not c: raise AssertionError(n)
        passed.append(n)
    def raises(fn):
        try: fn()
        except ValueError: return True
        return False
    n0=(1.,0.,0.,0.); n1=(1.,.1,0.,0.)
    ck("normalization returns unit vector",abs(norm(normalize((1,2,3,4)))-1)<1e-12)
    ck("zero normal rejected",raises(lambda:normalize((0,0,0,0))))
    p=observer_from_normal((1,2,3,4))
    ck("observer basis has three orthonormal rows",len(p)==3 and all(abs(dot(p[i],p[j])-(1 if i==j else 0))<1e-10 for i in range(3) for j in range(3)))
    ck("observer rows orthogonal to normal",all(abs(dot(row,normalize((1,2,3,4))))<1e-10 for row in p))
    ck("one observer has rank three",conditioning_report(joint_matrix([n0]))["rank"]==3)
    ck("two nonparallel observers reach rank four",conditioning_report(joint_matrix([n0,n1]))["rank"]==4)
    ck("repeated observer remains rank three",conditioning_report(joint_matrix([n0,n0]))["rank"]==3)
    result=adaptive_select([n0,n1],grid_radius=2,max_observers=4,target_condition=2.0)
    ck("adaptive system adds an observer",len(result["normals"])>=3)
    ck("adaptive step improves conditioning",result["history"][1]["condition_number"]<result["history"][0]["condition_number"])
    ck("adaptive selection deterministic",adaptive_select([n0,n1],2,4,2.0)["normals"]==result["normals"])
    ck("reported final condition matches recomputation",abs(result["report"]["condition_number"]-conditioning_report(joint_matrix(result["normals"]))["condition_number"])<1e-8)
    ck("all adaptive systems stay full rank after first addition",all(h["rank"]==4 for h in result["history"][1:]))
    point=(1.,2.,3.,4.); y=simulate_measurements(point,result["normals"])
    ck("adaptive observers reconstruct exact point",math.dist(reconstruct(y,result["normals"]),point)<1e-9)
    noise=[1e-6]*len(y); yn=simulate_measurements(point,result["normals"],noise); xn=reconstruct(yn,result["normals"])
    ck("noisy adaptive reconstruction finite",all(math.isfinite(v) for v in xn))
    ck("noisy adaptive reconstruction bounded",math.dist(xn,point)<1e-3)
    ck("empty initial family rejected",raises(lambda:adaptive_select([])))
    ck("observer budget below initial count rejected",raises(lambda:adaptive_select([n0,n1],max_observers=1)))
    ck("invalid target rejected",raises(lambda:adaptive_select([n0],target_condition=0)))
    ck("noise length mismatch rejected",raises(lambda:simulate_measurements(point,[n0],[0.])))
    ck("rank-deficient reconstruction rejected",raises(lambda:reconstruct([0.,0.,0.],[n0])))
    ck("grid radius validation",raises(lambda:candidate_normals(0)))
    ck("budget stop is reported",adaptive_select([n0,n1],2,2,1.0)["observer_budget_reached"])
    return passed

if __name__=="__main__":
    tests=_tests()
    print(f"Ω-GEOMETRY Observer v1.1: {len(tests)}/{len(tests)} PASS")
    for t in tests: print("PASS",t)
    demo=adaptive_select([(1.,0.,0.,0.),(1.,.1,0.,0.)],2,4,2.0)
    print("ADAPTIVE HISTORY")
    for item in demo["history"]: print(item)

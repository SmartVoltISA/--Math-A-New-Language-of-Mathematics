#!/usr/bin/env python3
"""Ω-GEOMETRY Observer v1.3: full covariance noise model."""
from __future__ import annotations
from dataclasses import dataclass
import itertools, math
import numpy as np

@dataclass(frozen=True)
class Observer:
    normal: tuple[float,float,float,float]
    covariance: tuple[tuple[float,float,float], ...]
    cost: float = 1.0
    name: str = "observer"
    def validate(self):
        n=np.asarray(self.normal,float); C=np.asarray(self.covariance,float)
        if n.shape!=(4,) or not np.all(np.isfinite(n)) or np.linalg.norm(n)<=1e-12: raise ValueError("invalid normal")
        if C.shape!=(3,3) or not np.all(np.isfinite(C)) or not np.allclose(C,C.T,atol=1e-12): raise ValueError("covariance must be finite symmetric 3x3")
        try: np.linalg.cholesky(C)
        except np.linalg.LinAlgError as e: raise ValueError("covariance must be positive definite") from e
        if not math.isfinite(self.cost) or self.cost<=0: raise ValueError("cost must be positive finite")
        return n/np.linalg.norm(n), C

def basis(normal):
    n=np.asarray(normal,float); n=n/np.linalg.norm(n)
    _,_,vh=np.linalg.svd(n.reshape(1,4),full_matrices=True)
    return vh[1:,:]

def whitened_blocks(observers):
    blocks=[]
    for o in observers:
        n,C=o.validate(); P=basis(n); L=np.linalg.cholesky(C)
        blocks.append(np.linalg.solve(L,P))
    return blocks

def information(observers):
    F=np.zeros((4,4))
    for B in whitened_blocks(observers): F+=B.T@B
    return (F+F.T)/2

def diagnostics(observers,tol=1e-10):
    if not observers: return {"rank":0,"eigenvalues":[0.]*4,"lambda_min":0.,"condition":math.inf,"cost":0.}
    eig=np.maximum(np.linalg.eigvalsh(information(observers)),0.)[::-1]
    s=np.sqrt(eig); rank=int(np.sum(s>max(float(s[0]),1.)*tol))
    return {"rank":rank,"eigenvalues":eig.tolist(),"lambda_min":float(eig[-1]),"condition":float(s[0]/s[-1]) if rank==4 else math.inf,"cost":float(sum(o.cost for o in observers))}

def measure(x,o,noise=None):
    n,C=o.validate(); return basis(n)@np.asarray(x,float)+(np.zeros(3) if noise is None else np.asarray(noise,float))

def reconstruct(observers,measurements):
    if not observers or len(observers)!=len(measurements): raise ValueError("one measurement per observer required")
    A=[]; b=[]
    for o,y in zip(observers,measurements):
        n,C=o.validate(); P=basis(n); L=np.linalg.cholesky(C); y=np.asarray(y,float)
        if y.shape!=(3,) or not np.all(np.isfinite(y)): raise ValueError("measurement must be finite length 3")
        A.append(np.linalg.solve(L,P)); b.append(np.linalg.solve(L,y))
    A=np.vstack(A); b=np.concatenate(b)
    if np.linalg.matrix_rank(A)<4: raise ValueError("system not identifiable")
    return np.linalg.lstsq(A,b,rcond=None)[0]

def predicted_covariance(observers):
    F=information(observers)
    if np.linalg.matrix_rank(F)<4: raise ValueError("system not identifiable")
    return np.linalg.inv(F)

def monte_carlo(observers,x,trials=3000,seed=20270101):
    if trials<2: raise ValueError("trials must be >= 2")
    rng=np.random.default_rng(seed); errors=[]
    for _ in range(trials):
        ys=[]
        for o in observers:
            _,C=o.validate(); ys.append(measure(x,o,rng.multivariate_normal(np.zeros(3),C)))
        errors.append(reconstruct(observers,ys)-x)
    E=np.asarray(errors); empirical=np.cov(E,rowvar=False,ddof=1); predicted=predicted_covariance(observers)
    return {"trials":trials,"mean_error":float(np.linalg.norm(E.mean(axis=0))),"rmse":float(np.sqrt(np.mean(np.sum(E*E,axis=1)))),"empirical_covariance":empirical,"predicted_covariance":predicted,"covariance_relative_error":float(np.linalg.norm(empirical-predicted)/np.linalg.norm(predicted))}

def candidate_normals(radius=2):
    out=[]
    for v in itertools.product(range(-radius,radius+1),repeat=4):
        if not any(v) or next(z for z in v if z)<0: continue
        g=math.gcd(math.gcd(math.gcd(abs(v[0]),abs(v[1])),abs(v[2])),abs(v[3]))
        if g==1: out.append(v)
    return sorted(out)

def adaptive_select(initial,max_observers=5,budget=5.,grid_radius=2,target_lambda_min=.5):
    chosen=list(initial); history=[]
    if budget<sum(o.cost for o in chosen): raise ValueError("budget below initial cost")
    catalog=[(np.array([[.04,.01,0],[.01,.09,.015],[0,.015,.16]]),1.),
             (np.array([[.01,0,0],[0,.04,.005],[0,.005,.09]]),1.5),
             (np.array([[.25,.04,0],[.04,.16,.02],[0,.02,.09]]),.75)]
    while len(chosen)<max_observers:
        before=diagnostics(chosen)
        if before["lambda_min"]>=target_lambda_min: break
        best=None
        for normal in candidate_normals(grid_radius):
            for C,cost in catalog:
                if before["cost"]+cost>budget+1e-12: continue
                cand=Observer(tuple(map(float,normal)),tuple(map(tuple,C)),cost,"candidate")
                after=diagnostics(chosen+[cand]); gain=after["lambda_min"]-before["lambda_min"]; score=gain/cost
                key=(score,after["lambda_min"],-(after["condition"] if math.isfinite(after["condition"]) else 1e99),tuple(-z for z in normal))
                if best is None or key>best[0]: best=(key,cand,after,gain,score)
        if best is None: history.append({"stop":"budget_or_no_candidates",**before}); break
        _,cand,after,gain,score=best
        if gain<=0: history.append({"stop":"no_positive_gain",**before}); break
        chosen.append(cand); history.append({"normal":cand.normal,"cost_added":cand.cost,"gain_lambda_min":gain,"gain_per_cost":score,"rank":after["rank"],"condition":after["condition"],"lambda_min":after["lambda_min"],"total_cost":after["cost"]})
    return chosen,history

def _raises(fn):
    try: fn()
    except (ValueError,np.linalg.LinAlgError): return True
    return False

def self_test():
    I=np.eye(3); C=np.array([[1,.2,0],[.2,2,.1],[0,.1,3.]])
    a=Observer((1,0,0,0),tuple(map(tuple,I))); b=Observer((0,0,0,1),tuple(map(tuple,C)))
    x=np.array([1.,-2.,.5,3.]); ys=[measure(x,a),measure(x,b)]; tests=[]
    def ck(name,fn):
        try: assert fn(); tests.append((name,True))
        except Exception as e: tests.append((name,False,str(e)))
    ck("basis orthonormal",lambda:np.allclose(basis((1,2,3,4))@basis((1,2,3,4)).T,I))
    ck("basis annihilates normal",lambda:np.linalg.norm(basis((1,2,3,4))@np.array([1,2,3,4]))<1e-10)
    ck("rank four complementary",lambda:diagnostics([a,b])["rank"]==4)
    ck("rank three single",lambda:diagnostics([a])["rank"]==3)
    ck("exact GLS reconstruction",lambda:np.allclose(reconstruct([a,b],ys),x))
    ck("predicted covariance symmetric",lambda:np.allclose(predicted_covariance([a,b]),predicted_covariance([a,b]).T))
    ck("predicted covariance positive",lambda:np.linalg.eigvalsh(predicted_covariance([a,b])).min()>0)
    ck("correlated covariance accepted",lambda:np.all(np.isfinite(information([b]))))
    ck("nonsymmetric rejected",lambda:_raises(lambda:Observer((1,0,0,0),((1,.2,0),(0,1,0),(0,0,1))).validate()))
    ck("nonpositive covariance rejected",lambda:_raises(lambda:Observer((1,0,0,0),((1,0,0),(0,0,0),(0,0,1))).validate()))
    ck("wrong covariance shape rejected",lambda:_raises(lambda:Observer((1,0,0,0),((1,0),(0,1))).validate()))
    ck("bad normal rejected",lambda:_raises(lambda:Observer((0,0,0,0),tuple(map(tuple,I))).validate()))
    ck("bad cost rejected",lambda:_raises(lambda:Observer((1,0,0,0),tuple(map(tuple,I)),0).validate()))
    ck("bad measurement rejected",lambda:_raises(lambda:reconstruct([a,b],[np.zeros(2),np.zeros(3)])))
    ck("rank deficient rejected",lambda:_raises(lambda:reconstruct([a],[np.zeros(3)])))
    ck("candidate grid excludes zero",lambda:(0,0,0,0) not in candidate_normals(1))
    ck("candidate grid canonical sign",lambda:all(next(z for z in n if z)>0 for n in candidate_normals(1)))
    ck("candidate grid primitive",lambda:all(math.gcd(math.gcd(math.gcd(abs(n[0]),abs(n[1])),abs(n[2])),abs(n[3]))==1 for n in candidate_normals(2)))
    ck("adaptive rank completion",lambda:diagnostics(adaptive_select([a],max_observers=3,budget=4)[0])["rank"]==4)
    ck("adaptive budget respected",lambda:diagnostics(adaptive_select([a],max_observers=5,budget=1.5)[0])["cost"]<=1.5+1e-12)
    ck("adaptive count respected",lambda:len(adaptive_select([a],max_observers=2,budget=5)[0])<=2)
    ck("Monte Carlo covariance finite",lambda:np.all(np.isfinite(monte_carlo([a,b],x,100)["empirical_covariance"])))
    ck("Monte Carlo covariance agreement",lambda:monte_carlo([a,b],x,12000,seed=44)["covariance_relative_error"]<.06)
    ck("Monte Carlo zero-mean consistency",lambda:monte_carlo([a,b],x,12000,seed=45)["mean_error"]<.06)
    ck("covariance scale affects information",lambda:np.trace(information([a]))>np.trace(information([Observer((1,0,0,0),tuple(map(tuple,2*I)))])))
    ck("budget below initial rejected",lambda:_raises(lambda:adaptive_select([Observer((1,0,0,0),tuple(map(tuple,I)),2)],budget=1)))
    return tests

if __name__=="__main__":
    tests=self_test(); failed=[t for t in tests if not t[1]]
    print(f"tests: {len(tests)-len(failed)}/{len(tests)} PASS")
    for t in failed: print(t)
    initial=[Observer((1,0,0,0),tuple(map(tuple,np.diag([.04,.09,.16]))),1,"A")]
    selected,history=adaptive_select(initial,max_observers=4,budget=4.5,target_lambda_min=.5)
    result=monte_carlo(selected,np.array([1.25,-2,.75,3.5]),trials=20000,seed=20270101)
    print("selection_history:",history)
    print("design:",diagnostics(selected))
    print("Monte Carlo:",{k:v for k,v in result.items() if not isinstance(v,np.ndarray)})
    print("predicted_covariance:\\n",result["predicted_covariance"])
    print("empirical_covariance:\\n",result["empirical_covariance"])

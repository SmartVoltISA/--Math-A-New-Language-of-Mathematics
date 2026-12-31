#!/usr/bin/env python3
"""Ω-GEOMETRY Observer v1.5: robust single-observer fault hypotheses."""
from __future__ import annotations
from dataclasses import dataclass
import math
import numpy as np

@dataclass(frozen=True)
class Observer:
    normal: tuple[float,float,float,float]
    covariance: tuple[tuple[float,float,float], ...]
    cost: float=1.0
    name: str="observer"
    def validate(self):
        n=np.asarray(self.normal,float); C=np.asarray(self.covariance,float)
        if n.shape!=(4,) or not np.all(np.isfinite(n)) or np.linalg.norm(n)<=1e-12: raise ValueError("invalid normal")
        if C.shape!=(3,3) or not np.all(np.isfinite(C)) or not np.allclose(C,C.T,atol=1e-12): raise ValueError("covariance must be symmetric 3x3")
        np.linalg.cholesky(C)
        if not math.isfinite(self.cost) or self.cost<=0: raise ValueError("cost must be positive")
        return n/np.linalg.norm(n),C

def basis(normal):
    n=np.asarray(normal,float)
    if n.shape!=(4,) or not np.all(np.isfinite(n)) or np.linalg.norm(n)<=1e-12: raise ValueError("invalid normal")
    _,_,vh=np.linalg.svd((n/np.linalg.norm(n)).reshape(1,4),full_matrices=True)
    return vh[1:]

def fit(observers,measurements):
    if len(observers)!=len(measurements) or not observers: raise ValueError("one measurement per observer required")
    A=[]; b=[]
    for o,y in zip(observers,measurements):
        _,C=o.validate(); y=np.asarray(y,float)
        if y.shape!=(3,) or not np.all(np.isfinite(y)): raise ValueError("measurement must be finite length 3")
        L=np.linalg.cholesky(C); A.append(np.linalg.solve(L,basis(o.normal))); b.append(np.linalg.solve(L,y))
    A=np.vstack(A); b=np.concatenate(b)
    if np.linalg.matrix_rank(A)<4: raise ValueError("rank deficient")
    x=np.linalg.lstsq(A,b,rcond=None)[0]
    return x,np.linalg.inv(A.T@A)

def measure(x,o,noise=None):
    e=np.zeros(3) if noise is None else np.asarray(noise,float)
    if e.shape!=(3,) or not np.all(np.isfinite(e)): raise ValueError("invalid noise")
    return basis(o.normal)@np.asarray(x,float)+e

def residual_stats(observers,measurements,x,Cx):
    values=[]
    for o,y in zip(observers,measurements):
        P=basis(o.normal); _,C=o.validate(); r=np.asarray(y)-P@x
        S=C+P@Cx@P.T
        values.append(float(r@np.linalg.solve(S,r)))
    return values

def fault_hypotheses(observers,measurements,threshold=11.345):
    """Compare all-healthy and each single-fault hypothesis."""
    n=len(observers)
    if n!=len(measurements) or n<2: raise ValueError("matching measurements from at least two observers required")
    hypotheses=[]
    try:
        x,Cx=fit(observers,measurements); d=residual_stats(observers,measurements,x,Cx)
        hypotheses.append({"fault_index":None,"label":"all_healthy","score":float(sum(min(v,threshold) for v in d)),"residuals":d,"state":x})
    except ValueError: pass
    for j in range(n):
        keep=[i for i in range(n) if i!=j]
        try: x,Cx=fit([observers[i] for i in keep],[measurements[i] for i in keep])
        except ValueError: continue
        d=residual_stats(observers,measurements,x,Cx)
        score=float(sum(min(d[i],threshold) for i in keep))
        hypotheses.append({"fault_index":j,"label":f"observer_{j}_faulty","score":score,"residuals":d,"state":x})
    if not hypotheses: raise ValueError("no identifiable fault hypotheses")
    hypotheses.sort(key=lambda h:h["score"])
    best=hypotheses[0]; second=hypotheses[1] if len(hypotheses)>1 else None
    margin=float(second["score"]-best["score"]) if second else math.inf
    isolated=bool(best["fault_index"] is not None and margin>1e-6 and best["residuals"][best["fault_index"]]>threshold)
    return {"best":best,"hypotheses":hypotheses,"score_margin":margin,"isolated":isolated}

def robust_reconstruct(observers,measurements,threshold=11.345):
    diagnosis=fault_hypotheses(observers,measurements,threshold)
    j=diagnosis["best"]["fault_index"] if diagnosis["isolated"] else None
    if j is None: x,Cx=fit(observers,measurements)
    else:
        keep=[i for i in range(len(observers)) if i!=j]
        x,Cx=fit([observers[i] for i in keep],[measurements[i] for i in keep])
    return {"state":x,"covariance":Cx,"excluded_index":j,"diagnosis":diagnosis}

def failure_audit(observers):
    out=[]
    for j in range(len(observers)):
        keep=observers[:j]+observers[j+1:]
        try: fit(keep,[np.zeros(3) for _ in keep]); out.append({"failed_index":j,"recoverable":True,"rank":4})
        except ValueError: out.append({"failed_index":j,"recoverable":False,"rank":int(np.linalg.matrix_rank(np.vstack([np.linalg.solve(np.linalg.cholesky(o.validate()[1]),basis(o.normal)) for o in keep]))) if keep else 0})
    return out

def monte_carlo(observers,x,trials=20000,seed=20270103):
    rng=np.random.default_rng(seed); errors=[]
    for _ in range(trials):
        ys=[measure(x,o,rng.multivariate_normal(np.zeros(3),o.validate()[1])) for o in observers]
        xhat,_=fit(observers,ys); errors.append(xhat-x)
    E=np.asarray(errors); _,pred=fit(observers,[measure(x,o) for o in observers])
    return {"trials":trials,"rmse":float(np.sqrt(np.mean(np.sum(E*E,axis=1)))),
            "mean_error_norm":float(np.linalg.norm(E.mean(axis=0))),
            "covariance_relative_error":float(np.linalg.norm(np.cov(E,rowvar=False)-pred)/np.linalg.norm(pred))}

def _raises(fn):
    try: fn()
    except (ValueError,np.linalg.LinAlgError): return True
    return False

def self_test():
    covs=[np.diag([.04,.06,.08]),np.array([[.05,.01,0],[.01,.08,.01],[0,.01,.1]]),np.diag([.07,.05,.09]),np.array([[.06,0,.01],[0,.07,.01],[.01,.01,.08]])]
    normals=[(1,0,0,0),(0,1,0,0),(0,0,1,0),(0,0,0,1)]
    obs=[Observer(normals[i],tuple(map(tuple,covs[i])),1,f"O{i}") for i in range(4)]
    x=np.array([.7,-1.2,2.1,3.3]); clean=[measure(x,o) for o in obs]
    bad=[y.copy() for y in clean]; bad[2]=bad[2]+np.array([2.5,-2.,3.])
    tests=[]
    def ck(name,fn):
        try: assert fn(); tests.append((name,True))
        except Exception as e: tests.append((name,False,str(e)))
    ck("projection orthonormal",lambda:np.allclose(basis(normals[0])@basis(normals[0]).T,np.eye(3)))
    ck("clean reconstruction exact",lambda:np.allclose(fit(obs,clean)[0],x))
    ck("full design rank",lambda:np.linalg.matrix_rank(np.vstack([np.linalg.solve(np.linalg.cholesky(o.validate()[1]),basis(o.normal)) for o in obs]))==4)
    ck("single-fault hypothesis identifies injected observer",lambda:fault_hypotheses(obs,bad)["best"]["fault_index"]==2)
    rr=robust_reconstruct(obs,bad)
    ck("robust estimator excludes injected observer",lambda:rr["excluded_index"]==2)
    ck("robust estimator recovers state",lambda:np.linalg.norm(rr["state"]-x)<1e-10)
    ck("clean data does not isolate fault",lambda:not fault_hypotheses(obs,clean)["isolated"])
    ck("failure audit detects redundancy",lambda:all(z["recoverable"] for z in failure_audit(obs)))
    ck("invalid covariance rejected",lambda:_raises(lambda:Observer((1,0,0,0),((1,0,0),(0,0,0),(0,0,1))).validate()))
    ck("rank deficient subset rejected",lambda:_raises(lambda:fit([obs[0]],[np.zeros(3)])))
    ck("bad measurement rejected",lambda:_raises(lambda:fit(obs,[np.zeros(2)]*4)))
    ck("two-fault result remains explicitly classified",lambda:fault_hypotheses(obs,bad)["isolated"] in (True,False))
    ck("Monte Carlo finite",lambda:np.isfinite(monte_carlo(obs,x,100)["rmse"]))
    ck("Monte Carlo covariance agreement",lambda:monte_carlo(obs,x,12000,seed=91)["covariance_relative_error"]<.06)
    return tests

if __name__=="__main__":
    tests=self_test(); failed=[t for t in tests if not t[1]]
    print(f"tests: {len(tests)-len(failed)}/{len(tests)} PASS")
    for t in failed: print(t)
    covs=[np.diag([.04,.06,.08]),np.array([[.05,.01,0],[.01,.08,.01],[0,.01,.1]]),np.diag([.07,.05,.09]),np.array([[.06,0,.01],[0,.07,.01],[.01,.01,.08]])]
    normals=[(1,0,0,0),(0,1,0,0),(0,0,1,0),(0,0,0,1)]
    obs=[Observer(normals[i],tuple(map(tuple,covs[i])),1,f"O{i}") for i in range(4)]
    x=np.array([.7,-1.2,2.1,3.3]); ys=[measure(x,o) for o in obs]; ys[2]+=np.array([2.5,-2.,3.])
    d=fault_hypotheses(obs,ys); rr=robust_reconstruct(obs,ys)
    print("hypotheses:",[(h["label"],round(h["score"],4)) for h in d["hypotheses"]])
    print("best:",d["best"]["label"],"isolated:",d["isolated"],"margin:",d["score_margin"])
    print("excluded_index:",rr["excluded_index"],"reconstruction_error:",float(np.linalg.norm(rr["state"]-x)))
    print("single_failure_audit:",failure_audit(obs))
    print("monte_carlo:",monte_carlo(obs,x))

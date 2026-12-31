#!/usr/bin/env python3
"""Ω-GEOMETRY Observer v1.4: active information acquisition and fault diagnostics."""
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
        if n.shape!=(4,) or not np.all(np.isfinite(n)) or np.linalg.norm(n)<=1e-12: raise ValueError("normal must be finite, nonzero, length 4")
        if C.shape!=(3,3) or not np.all(np.isfinite(C)) or not np.allclose(C,C.T,atol=1e-12): raise ValueError("covariance must be finite symmetric 3x3")
        try: np.linalg.cholesky(C)
        except np.linalg.LinAlgError as e: raise ValueError("covariance must be positive definite") from e
        if not math.isfinite(self.cost) or self.cost<=0: raise ValueError("cost must be positive and finite")
        return n/np.linalg.norm(n), C

def basis(normal):
    n=np.asarray(normal,float)
    if n.shape!=(4,) or not np.all(np.isfinite(n)) or np.linalg.norm(n)<=1e-12: raise ValueError("invalid normal")
    _,_,vh=np.linalg.svd((n/np.linalg.norm(n)).reshape(1,4),full_matrices=True)
    return vh[1:,:]

def whitened(observers):
    A=[]
    for o in observers:
        n,C=o.validate(); A.append(np.linalg.solve(np.linalg.cholesky(C),basis(n)))
    return np.vstack(A) if A else np.zeros((0,4))

def information(observers):
    A=whitened(observers); return A.T@A

def covariance_estimate(observers):
    A=whitened(observers)
    if A.shape[0]==0 or np.linalg.matrix_rank(A)<4: raise ValueError("joint observations do not identify all four dimensions")
    return np.linalg.inv(A.T@A)

def diagnostics(observers):
    if not observers: return {"rank":0,"condition":math.inf,"trace_covariance":math.inf,"lambda_min":0.0,"cost":0.0}
    A=whitened(observers); s=np.linalg.svd(A,compute_uv=False); rank=int(np.linalg.matrix_rank(A))
    C=covariance_estimate(observers) if rank==4 else None
    return {"rank":rank,"condition":float(s[0]/s[-1]) if rank==4 else math.inf,
            "trace_covariance":float(np.trace(C)) if C is not None else math.inf,
            "lambda_min":float(s[-1]**2) if rank==4 else 0.0,
            "cost":float(sum(o.cost for o in observers))}

def measure(x,o,noise=None):
    n,C=o.validate(); e=np.zeros(3) if noise is None else np.asarray(noise,float)
    if e.shape!=(3,) or not np.all(np.isfinite(e)): raise ValueError("noise must be finite length 3")
    return basis(n)@np.asarray(x,float)+e

def reconstruct(observers,measurements):
    if not observers or len(observers)!=len(measurements): raise ValueError("one measurement per observer required")
    blocks=[]; ys=[]
    for o,y in zip(observers,measurements):
        _,C=o.validate(); L=np.linalg.cholesky(C); y=np.asarray(y,float)
        if y.shape!=(3,) or not np.all(np.isfinite(y)): raise ValueError("measurement must be finite length 3")
        blocks.append(np.linalg.solve(L,basis(o.normal))); ys.append(np.linalg.solve(L,y))
    A=np.vstack(blocks); b=np.concatenate(ys)
    if np.linalg.matrix_rank(A)<4: raise ValueError("rank deficient observation system")
    return np.linalg.lstsq(A,b,rcond=None)[0]

def candidate_normals(radius=2):
    out=[]
    for v in itertools.product(range(-radius,radius+1),repeat=4):
        if not any(v) or next(z for z in v if z)<0: continue
        g=math.gcd(math.gcd(math.gcd(abs(v[0]),abs(v[1])),abs(v[2])),abs(v[3]))
        if g==1: out.append(v)
    return sorted(out)

def active_select(initial,budget,max_observers=6,grid_radius=2):
    """Select next observer by reduction in posterior covariance trace per cost."""
    chosen=list(initial); history=[]
    if sum(o.cost for o in chosen)>budget+1e-12: raise ValueError("initial design exceeds budget")
    catalog=[
      (np.diag([.04,.09,.16]),1.0,"precise"),
      (np.array([[.02,.006,0],[.006,.05,.008],[0,.008,.10]]),1.4,"correlated_precise"),
      (np.diag([.16,.25,.36]),.6,"low_cost_noisy")]
    while len(chosen)<max_observers:
        before=diagnostics(chosen); best=None
        for normal in candidate_normals(grid_radius):
            for C,cost,label in catalog:
                if before["cost"]+cost>budget+1e-12: continue
                cand=Observer(tuple(map(float,normal)),tuple(map(tuple,C)),cost,label)
                after=diagnostics(chosen+[cand])
                if after["rank"]<4: continue
                gain=1.0/after["trace_covariance"] if before["rank"]<4 else before["trace_covariance"]-after["trace_covariance"]
                score=gain/cost
                key=(score,-after["trace_covariance"],-after["condition"],tuple(-z for z in normal))
                if best is None or key>best[0]: best=(key,cand,after,gain,score)
        if best is None:
            history.append({"stop":"budget_or_no_rank_completing_candidate",**before}); break
        _,cand,after,gain,score=best
        chosen.append(cand)
        history.append({"added_normal":cand.normal,"covariance_type":cand.name,"cost_added":cand.cost,
                        "objective_gain":gain,"gain_per_cost":score,"rank":after["rank"],
                        "condition":after["condition"],"trace_covariance":after["trace_covariance"],
                        "total_cost":after["cost"]})
    return chosen,history

def residual_diagnostics(observers,measurements,threshold=11.345):
    """Leave-one-out predictive Mahalanobis checks (nominal 99% chi-square threshold, 3 df)."""
    if len(observers)!=len(measurements): raise ValueError("one measurement per observer required")
    results=[]
    for i,(o,y) in enumerate(zip(observers,measurements)):
        ro=observers[:i]+observers[i+1:]; ry=list(measurements[:i])+list(measurements[i+1:])
        if not ro or np.linalg.matrix_rank(whitened(ro))<4:
            results.append({"index":i,"status":"not_testable_without_observer","mahalanobis2":None,"flagged":None}); continue
        xhat=reconstruct(ro,ry); Cx=covariance_estimate(ro); P=basis(o.normal); _,Ci=o.validate()
        residual=np.asarray(y)-P@xhat; predictive=Ci+P@Cx@P.T
        d2=float(residual@np.linalg.solve(predictive,residual))
        results.append({"index":i,"status":"tested","mahalanobis2":d2,"threshold":threshold,"flagged":d2>threshold})
    return results

def adapt_covariances(observers,measurements,threshold=11.345,max_inflation=100.0):
    """Inflate flagged covariance estimates; flags are diagnostic, not definitive fault attribution."""
    checks=residual_diagnostics(observers,measurements,threshold); updated=[]
    for o,check in zip(observers,checks):
        if check["flagged"]:
            factor=min(max_inflation,max(1.0,check["mahalanobis2"]/threshold))
            C=np.asarray(o.covariance,float)*factor
            updated.append(Observer(o.normal,tuple(map(tuple,C)),o.cost,o.name+"_downweighted"))
        else: updated.append(o)
    return updated,checks

def simulate_failure(observers,measurements):
    out=[]
    for i in range(len(observers)):
        remaining=observers[:i]+observers[i+1:]; d=diagnostics(remaining)
        out.append({"failed_index":i,"remaining_rank":d["rank"],"recoverable":d["rank"]==4,
                    "remaining_condition":d["condition"],"remaining_trace_covariance":d["trace_covariance"]})
    return out

def monte_carlo(observers,x,trials=5000,seed=20270102):
    rng=np.random.default_rng(seed); errs=[]
    for _ in range(trials):
        ys=[]
        for o in observers:
            _,C=o.validate(); ys.append(measure(x,o,rng.multivariate_normal(np.zeros(3),C)))
        errs.append(reconstruct(observers,ys)-x)
    E=np.asarray(errs); empirical=np.cov(E,rowvar=False); predicted=covariance_estimate(observers)
    return {"trials":trials,"rmse":float(np.sqrt(np.mean(np.sum(E*E,axis=1)))),
            "mean_error_norm":float(np.linalg.norm(E.mean(axis=0))),
            "covariance_relative_error":float(np.linalg.norm(empirical-predicted)/np.linalg.norm(predicted)),
            "empirical_covariance":empirical,"predicted_covariance":predicted}

def _raises(fn):
    try: fn()
    except (ValueError,np.linalg.LinAlgError): return True
    return False

def self_test():
    I=np.eye(3); C=np.array([[.04,.01,0],[.01,.09,.012],[0,.012,.16]])
    a=Observer((1,0,0,0),tuple(map(tuple,I))); b=Observer((0,0,0,1),tuple(map(tuple,C)))
    x=np.array([.5,-1.25,2.,3.]); tests=[]
    def ck(n,f):
        try: assert f(); tests.append((n,True))
        except Exception as e: tests.append((n,False,str(e)))
    ck("basis rows orthonormal",lambda:np.allclose(basis((1,2,3,4))@basis((1,2,3,4)).T,I))
    ck("basis perpendicular",lambda:np.linalg.norm(basis((1,2,3,4))@np.array([1,2,3,4]))<1e-10)
    ck("one observer rank three",lambda:diagnostics([a])["rank"]==3)
    ck("complementary pair rank four",lambda:diagnostics([a,b])["rank"]==4)
    ck("exact reconstruction",lambda:np.allclose(reconstruct([a,b],[measure(x,a),measure(x,b)]),x))
    ck("covariance positive",lambda:np.linalg.eigvalsh(covariance_estimate([a,b])).min()>0)
    ck("covariance symmetric",lambda:np.allclose(covariance_estimate([a,b]),covariance_estimate([a,b]).T))
    ck("correlated covariance accepted",lambda:np.all(np.isfinite(information([b]))))
    ck("nonpositive covariance rejected",lambda:_raises(lambda:Observer((1,0,0,0),((1,0,0),(0,0,0),(0,0,1))).validate()))
    ck("nonsymmetric covariance rejected",lambda:_raises(lambda:Observer((1,0,0,0),((1,.2,0),(0,1,0),(0,0,1))).validate()))
    ck("bad normal rejected",lambda:_raises(lambda:basis((0,0,0,0))))
    ck("bad cost rejected",lambda:_raises(lambda:Observer((1,0,0,0),tuple(map(tuple,I)),0).validate()))
    ck("bad measurement rejected",lambda:_raises(lambda:reconstruct([a,b],[np.zeros(2),np.zeros(3)])))
    ck("rank deficient rejected",lambda:_raises(lambda:reconstruct([a],[np.zeros(3)])))
    ck("candidate grid no zero",lambda:(0,0,0,0) not in candidate_normals(1))
    ck("candidate grid canonical sign",lambda:all(next(z for z in n if z)>0 for n in candidate_normals(1)))
    ck("candidate grid primitive",lambda:all(math.gcd(math.gcd(math.gcd(abs(n[0]),abs(n[1])),abs(n[2])),abs(n[3]))==1 for n in candidate_normals(2)))
    chosen,h=active_select([a],budget=3,max_observers=3)
    ck("active selection completes rank",lambda:diagnostics(chosen)["rank"]==4)
    ck("active selection respects budget",lambda:diagnostics(chosen)["cost"]<=3+1e-12)
    ck("active selection records choice",lambda:len(h)>=1 and "added_normal" in h[0])
    ck("leave-one-out reports untestable",lambda:residual_diagnostics([a,b],[measure(x,a),measure(x,b)])[0]["status"]=="not_testable_without_observer")
    c=Observer((0,1,0,0),tuple(map(tuple,np.diag([.05,.08,.12])))); os=[a,b,c]; ys=[measure(x,o) for o in os]
    ck("leave-one-out tests redundant design",lambda:all(z["status"]=="tested" for z in residual_diagnostics(os,ys)))
    ck("clean residuals not flagged",lambda:not any(z["flagged"] for z in residual_diagnostics(os,ys)))
    bad=list(ys); bad[1]=bad[1]+np.array([3.,-3.,2.])
    ck("large contradiction flagged",lambda:residual_diagnostics(os,bad)[1]["flagged"] is True)
    adapted,checks=adapt_covariances(os,bad)
    ck("flagged covariance inflated",lambda:np.trace(np.asarray(adapted[1].covariance))>np.trace(np.asarray(os[1].covariance)))
    ck("adaptation preserves observer count",lambda:len(adapted)==len(os))
    ck("failure audit count",lambda:len(simulate_failure(os,ys))==3)
    ck("two-observer design loses full rank after one failure",lambda:not any(z["recoverable"] for z in simulate_failure([a,b],[measure(x,a),measure(x,b)])))
    ck("Monte Carlo finite",lambda:np.isfinite(monte_carlo([a,b],x,100)["rmse"]))
    ck("Monte Carlo covariance agreement",lambda:monte_carlo([a,b],x,12000,seed=88)["covariance_relative_error"]<.06)
    ck("budget below initial rejected",lambda:_raises(lambda:active_select([Observer((1,0,0,0),tuple(map(tuple,I)),2)],budget=1)))
    return tests

if __name__=="__main__":
    tests=self_test(); bad=[t for t in tests if not t[1]]
    print(f"tests: {len(tests)-len(bad)}/{len(tests)} PASS")
    for t in bad: print(t)
    x=np.array([1.25,-2.,.75,3.5])
    initial=[Observer((1,0,0,0),tuple(map(tuple,np.diag([.04,.09,.16]))),1,"initial")]
    selected,history=active_select(initial,budget=4.0,max_observers=4)
    ys=[measure(x,o) for o in selected]
    print("selection:",history)
    print("design:",diagnostics(selected))
    print("failure_audit:",simulate_failure(selected,ys))
    mc=monte_carlo(selected,x,20000,seed=20270102)
    print("monte_carlo:",{k:v for k,v in mc.items() if not isinstance(v,np.ndarray)})

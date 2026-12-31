"""Ω Observer v2.4: multi-mechanism model adequacy diagnostics."""
import numpy as np


def basis_from_normal(normal):
    n=np.asarray(normal,float)
    if n.shape!=(4,) or not np.all(np.isfinite(n)):
        raise ValueError("normal must be finite 4-vector")
    norm=np.linalg.norm(n)
    if norm<=0: raise ValueError("normal must be nonzero")
    _,_,vh=np.linalg.svd((n/norm).reshape(1,4),full_matrices=True)
    return vh[1:,:]


def make_bank(normals, variances):
    bank=[]
    for n,v in zip(normals,variances):
        P=basis_from_normal(n); v=np.asarray(v,float)
        if v.shape==(): v=np.repeat(v,3)
        if v.shape!=(3,) or np.any(v<=0): raise ValueError("invalid variances")
        bank.append((P,np.diag(v)))
    return bank


def _stack(obs, means):
    ys=[]; ms=[]
    for (oid,P,C,y),m in zip(obs,means):
        L=np.linalg.cholesky(C)
        ys.append(np.linalg.solve(L,y))
        ms.append(np.linalg.solve(L,m))
    return np.concatenate(ys),np.concatenate(ms)


def _score(residual, n, k=0, penalty=2.0):
    return float(residual + penalty*k)


def diagnose(observations, x0, x1, ambiguity_margin=0.5):
    """Compare six predeclared mechanisms using penalized whitened residuals."""
    if len(observations)<4:
        return {"decision":"INSUFFICIENT_EVIDENCE","scores":{}}
    x0=np.asarray(x0,float); x1=np.asarray(x1,float)
    ids=[o[0] for o in observations]
    Ps=[o[1] for o in observations]
    Cs=[o[2] for o in observations]
    ys=[np.asarray(o[3],float) for o in observations]
    m0=[P@x0 for P in Ps]; m1=[P@x1 for P in Ps]
    y0,b0=_stack(observations,m0)
    y1,b1=_stack(observations,m1)
    scores={}
    scores["H0"]=_score(float(np.sum((y0-b0)**2)),len(y0))
    scores["STATE_CHANGE"]=_score(float(np.sum((y1-b1)**2)),len(y1))
    local_best=float("inf")
    for oid in sorted(set(ids)):
        idx=[i for i,j in enumerate(ids) if j==oid]
        if len(idx)<2: continue
        rr=[]
        for i in idx:
            L=np.linalg.cholesky(Cs[i])
            rr.append(np.linalg.solve(L,ys[i]-m0[i]))
        R=np.vstack(rr)
        bias=np.mean(R,axis=0)
        adjusted=float(np.sum((R-bias)**2))
        baseline=float(np.sum((y0-b0)**2))
        original=float(np.sum(R**2))
        resid=baseline-original+adjusted
        local_best=min(local_best,_score(resid,len(y0),3,penalty=8.0))
    if np.isfinite(local_best): scores["LOCAL_OBSERVER_FAULT"]=local_best
    den=float(b0@b0)
    g=float((b0@(y0-b0))/den) if den>1e-12 else 0.0
    scores["COMMON_GAIN"]=_score(float(np.sum((y0-(1+g)*b0)**2)),len(y0),1,penalty=15.0)
    q=b0*b0
    den=float(q@q)
    kappa=float(q@(y0-b0)/den) if den>1e-12 else 0.0
    scores["NONLINEAR_RESPONSE"]=_score(float(np.sum((y0-b0-kappa*q)**2)),len(y0),1,penalty=15.0)
    r0=y0-b0
    scale=max(float(np.mean(r0*r0)),1.0)
    scores["NOISE_INFLATION"]=_score(float(len(y0)*np.log(scale)+np.sum(r0*r0)/scale),len(y0),1,penalty=15.0)
    ordered=sorted(scores.items(),key=lambda z:z[1])
    best,second=ordered[0],ordered[1]
    gap=second[1]-best[1]
    if gap<ambiguity_margin:
        return {"decision":"INSUFFICIENT_EVIDENCE","best":best[0],"margin":gap,"scores":scores}
    return {"decision":best[0],"margin":gap,"scores":scores}


def self_tests():
    rng=np.random.default_rng(20270114)
    normals=rng.normal(size=(8,4))
    bank=make_bank(normals,[np.ones(3)*.02 for _ in normals])
    x0=np.array([.4,-.3,.2,.5]); x1=x0+np.array([1.,0,0,0])
    obs=[(j,*bank[j],bank[j][0]@x0) for j in range(8)]
    assert diagnose(obs,x0,x1)["decision"]=="H0"
    changed=[(j,*bank[j],bank[j][0]@x1) for j in range(8)]
    assert diagnose(changed,x0,x1)["decision"]=="STATE_CHANGE"
    assert diagnose([],x0,x1)["decision"]=="INSUFFICIENT_EVIDENCE"
    assert len(diagnose(obs,x0,x1)["scores"])>=5
    return {"passed":4,"total":4}


if __name__=="__main__":
    print(self_tests())

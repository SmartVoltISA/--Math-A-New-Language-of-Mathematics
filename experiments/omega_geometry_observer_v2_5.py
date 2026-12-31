"""Ω Observer v2.5: mixed-mechanism and out-of-family stress prototype.
Synthetic only. Model selection uses predeclared linear feature families and BIC.
"""
import numpy as np
import json
from itertools import combinations

CLASSES=("H0","STATE_CHANGE","COMMON_GAIN","NONLINEAR_RESPONSE",
         "LOCAL_OBSERVER_FAULT","NOISE_INFLATION","MIXED","UNMODELLED")

def make_case(rng, truth, strength=1.0, correlated=False, covariance_mismatch=False, nobs=8):
    normals=rng.normal(size=(nobs,4))
    x0=np.array([.4,-.3,.2,.5]); x1=x0+np.array([1.,0,0,0])
    ys=[]; base=[]; delta=[]; q=[]; ids=[]
    for j,n in enumerate(normals):
        _,_,vh=np.linalg.svd((n/np.linalg.norm(n)).reshape(1,4),full_matrices=True)
        P=vh[1:,:]
        var=rng.uniform(.015,.04,3)
        C=np.diag(var)
        if correlated:
            R=np.array([[1,.55,.2],[.55,1,.35],[.2,.35,1.]])
            C=np.diag(np.sqrt(var))@R@np.diag(np.sqrt(var))
        assumed=np.diag(var)
        mu=P@x0; d=P@(x1-x0)
        if truth in ("NOISE_INFLATION","MIX_LOCAL_NOISE"): C=C*(1+strength*2.0)
        if covariance_mismatch: C=C*1.8
        noise=rng.multivariate_normal(np.zeros(3),C)
        y=mu+noise
        if truth in ("STATE_CHANGE","MIX_STATE_GAIN"): y+=strength*d
        if truth in ("COMMON_GAIN","MIX_STATE_GAIN"): y+=strength*.35*mu
        if truth=="NONLINEAR_RESPONSE": y+=strength*.55*(mu**2)
        if truth=="LOCAL_OBSERVER_FAULT" and j==2: y+=strength*np.array([.7,-.55,.65])
        if truth=="MIX_LOCAL_NOISE" and j==2: y+=strength*np.array([.7,-.55,.65])
        if truth=="UNMODELLED":
            y+=strength*((-1)**j)*np.array([.65,.2,-.5])+strength*.25*(mu**2)
        L=np.linalg.cholesky(assumed)
        ys.append(np.linalg.solve(L,y)); base.append(np.linalg.solve(L,mu))
        delta.append(np.linalg.solve(L,d)); q.append(np.linalg.solve(L,mu**2)); ids.extend([j]*3)
    return np.concatenate(ys),np.concatenate(base),np.concatenate(delta),np.concatenate(q),np.array(ids)

def _fit(y,X):
    if X.shape[1]==0: r=y.copy(); k=0
    else:
        beta=np.linalg.lstsq(X,y,rcond=None)[0]; r=y-X@beta; k=X.shape[1]
    rss=max(float(r@r),1e-12); n=len(y)
    return n*np.log(rss/n)+k*np.log(n),rss,k

def diagnose(y,b,d,q,ids,margin=2.0):
    features={"STATE_CHANGE":d[:,None],"COMMON_GAIN":b[:,None],"NONLINEAR_RESPONSE":q[:,None]}
    local=np.zeros((len(y),len(set(ids))))
    for i,j in enumerate(ids): local[i,j]=1
    features["LOCAL_OBSERVER_FAULT"]=local
    names=list(features); models={"H0":np.empty((len(y),0))}
    for name in names: models[name]=features[name]
    for a,c in combinations(names,2): models["MIXED_"+a+"_"+c]=np.column_stack([features[a],features[c]])
    scored=[]
    for name,X in models.items():
        bic,rss,k=_fit(y-b,X); scored.append((bic,name,rss,k))
    scored.sort(); best=scored[0][1]
    base_rss=float((y-b)@(y-b)); n=len(y); scale=base_rss/n
    if scale>2.2 and scored[0][0]>n*np.log(base_rss/n)-3: best="NOISE_INFLATION"
    gap=scored[1][0]-scored[0][0]
    if gap<margin: return "INSUFFICIENT_EVIDENCE",gap,scored[:3]
    if scored[0][2]/n>2.5: return "MODEL_INADEQUATE",gap,scored[:3]
    return best,gap,scored[:3]

def self_tests():
    rng=np.random.default_rng(20270125)
    for _ in range(10):
        y,b,d,q,ids=make_case(rng,"H0")
        assert diagnose(y,b,d,q,ids)[0] in ("H0","INSUFFICIENT_EVIDENCE")
    return {"passed":10,"total":10}

def campaign(seed=20270125,trials=300):
    rng=np.random.default_rng(seed)
    truths=["H0","STATE_CHANGE","COMMON_GAIN","NONLINEAR_RESPONSE","LOCAL_OBSERVER_FAULT",
            "NOISE_INFLATION","MIX_STATE_GAIN","MIX_LOCAL_NOISE","UNMODELLED"]
    out={}
    for truth in truths:
        counts={}
        for _ in range(trials):
            strength=float(rng.choice([.25,.5,1.0])); corr=bool(rng.integers(2)); mismatch=bool(rng.integers(2))
            y,b,d,q,ids=make_case(rng,truth,strength,corr,mismatch)
            pred,_,_=diagnose(y,b,d,q,ids); counts[pred]=counts.get(pred,0)+1
        out[truth]=counts
    return out

if __name__=="__main__":
    print("SELF",self_tests()); print(json.dumps(campaign(),indent=2))

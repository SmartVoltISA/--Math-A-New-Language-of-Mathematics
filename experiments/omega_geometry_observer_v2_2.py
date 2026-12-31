"""Omega Observer v2.2: sequential active model discrimination."""
import numpy as np
import math

def basis_from_normal(normal):
    n=np.asarray(normal,dtype=float)
    if n.shape!=(4,) or not np.all(np.isfinite(n)): raise ValueError("normal must be a finite 4-vector")
    norm=np.linalg.norm(n)
    if norm<=0: raise ValueError("normal must be nonzero")
    _,_,vh=np.linalg.svd((n/norm).reshape(1,4),full_matrices=True)
    return vh[1:,:]

def make_observer(normal,variances):
    P=basis_from_normal(normal); v=np.asarray(variances,dtype=float)
    if v.shape==(): v=np.repeat(v,3)
    if v.shape!=(3,) or not np.all(np.isfinite(v)) or np.any(v<=0): raise ValueError("variances must be three finite positive values")
    return P,np.diag(v)

def log_likelihood_increment(y,mean0,mean1,covariance):
    d=np.asarray(mean1,float)-np.asarray(mean0,float); C=np.asarray(covariance,float)
    return float(d@np.linalg.solve(C,np.asarray(y,float)-.5*(mean0+mean1)))

def sequential_test(observations,alpha=.05,beta=.10):
    if not (0<alpha<1 and 0<beta<1): raise ValueError("alpha and beta must lie in (0,1)")
    upper=math.log((1-beta)/alpha); lower=math.log(beta/(1-alpha)); llr=0.0
    for i,(y,m0,m1,C) in enumerate(observations,start=1):
        llr+=log_likelihood_increment(y,m0,m1,C)
        if llr>=upper: return {"decision":"H1","samples":i,"llr":llr,"upper":upper,"lower":lower}
        if llr<=lower: return {"decision":"H0","samples":i,"llr":llr,"upper":upper,"lower":lower}
    return {"decision":"UNRESOLVED","samples":len(observations),"llr":llr,"upper":upper,"lower":lower}

def choose_candidate(candidates,discrepancy):
    if not candidates: raise ValueError("candidate pool must not be empty")
    d4=np.asarray(discrepancy,float); scores=[]
    for P,C in candidates:
        d=P@d4; scores.append(float(d@np.linalg.solve(C,d)))
    i=int(np.argmax(scores))
    return i,scores[i]

def self_tests():
    P=basis_from_normal([1,2,3,4]); assert P.shape==(3,4) and np.allclose(P@P.T,np.eye(3))
    C=np.eye(3); inc=log_likelihood_increment(np.array([2.,0,0]),np.zeros(3),np.array([2.,0,0]),C); assert inc>0
    seq=[(np.array([2.,0,0]),np.zeros(3),np.array([2.,0,0]),C)]*4; assert sequential_test(seq)["decision"]=="H1"
    seq0=[(np.array([0.,0,0]),np.zeros(3),np.array([2.,0,0]),C)]*4; assert sequential_test(seq0)["decision"]=="H0"
    assert sequential_test([])["decision"]=="UNRESOLVED"
    return {"passed":5,"total":5}

if __name__=="__main__": print(self_tests())

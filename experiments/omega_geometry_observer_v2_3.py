"""Ω Observer v2.3: sequential model choice with explicit inadequacy abstention."""
import numpy as np
import math


def basis_from_normal(normal):
    n = np.asarray(normal, float)
    if n.shape != (4,) or not np.all(np.isfinite(n)):
        raise ValueError("normal must be finite 4-vector")
    norm = np.linalg.norm(n)
    if norm <= 0:
        raise ValueError("normal must be nonzero")
    _, _, vh = np.linalg.svd((n/norm).reshape(1,4), full_matrices=True)
    return vh[1:,:]


def make_observer(normal, variances):
    P = basis_from_normal(normal)
    v = np.asarray(variances, float)
    if v.shape == ():
        v = np.repeat(v, 3)
    if v.shape != (3,) or not np.all(np.isfinite(v)) or np.any(v <= 0):
        raise ValueError("variances must be three positive finite values")
    return P, np.diag(v)


def logpdf_gaussian(y, mean, covariance):
    r = np.asarray(y,float)-np.asarray(mean,float)
    sign, logdet = np.linalg.slogdet(covariance)
    if sign <= 0:
        raise ValueError("covariance must be positive definite")
    return float(-0.5*(3*np.log(2*np.pi)+logdet+r@np.linalg.solve(covariance,r)))


def candidate_separation(candidate, mean0_state, mean1_state):
    P,C = candidate
    m0=P@mean0_state; m1=P@mean1_state
    d=m1-m0
    return float(d@np.linalg.solve(C,d))


def select_candidate(candidates, mean0_state, mean1_state, policy="active", rng=None):
    if not candidates:
        raise ValueError("empty candidate pool")
    if policy=="random":
        if rng is None: raise ValueError("rng required for random policy")
        return int(rng.integers(len(candidates)))
    if policy!="active": raise ValueError("unknown policy")
    scores=[candidate_separation(c,mean0_state,mean1_state) for c in candidates]
    return int(np.argmax(scores))


def sequential_three_way(observations, state0, state1, alpha=.05,
                         inadequacy_limit=6.5, min_samples=2):
    """Sequential H0/H1 evidence plus best-model predictive residual gate."""
    if not 0 < alpha < .5 or inadequacy_limit <= 0:
        raise ValueError("invalid thresholds")
    ll0=0.0; ll1=0.0; residual=0.0
    for i,(P,C,y) in enumerate(observations,1):
        m0=P@state0; m1=P@state1
        ll0 += logpdf_gaussian(y,m0,C)
        ll1 += logpdf_gaussian(y,m1,C)
        r0=np.asarray(y)-m0; r1=np.asarray(y)-m1
        q0=float(r0@np.linalg.solve(C,r0))
        q1=float(r1@np.linalg.solve(C,r1))
        residual += min(q0,q1)
        if i >= min_samples and residual > inadequacy_limit*i:
            return {"decision":"MODEL_INADEQUATE","samples":i,
                    "llr":ll1-ll0,"adequacy_stat":residual,
                    "adequacy_limit":inadequacy_limit*i}
        threshold=math.log((1-alpha)/alpha)
        if i >= min_samples and ll1-ll0 >= threshold:
            return {"decision":"H1","samples":i,"llr":ll1-ll0,
                    "adequacy_stat":residual}
        if i >= min_samples and ll1-ll0 <= -threshold:
            return {"decision":"H0","samples":i,"llr":ll1-ll0,
                    "adequacy_stat":residual}
    return {"decision":"UNRESOLVED","samples":len(observations),
            "llr":ll1-ll0,"adequacy_stat":residual}


def self_tests():
    P=basis_from_normal([1,2,3,4]); C=np.eye(3)
    assert P.shape==(3,4) and np.allclose(P@P.T,np.eye(3))
    s0=np.zeros(4); s1=np.array([1.,0,0,0])
    obs=[(P,C,P@s1) for _ in range(10)]
    assert sequential_three_way(obs,s0,s1)["decision"]=="H1"
    bad=[(P,C,np.array([20.,20.,20.])) for _ in range(5)]
    assert sequential_three_way(bad,s0,s1)["decision"]=="MODEL_INADEQUATE"
    assert sequential_three_way([],s0,s1)["decision"]=="UNRESOLVED"
    idx=select_candidate([(P,C),(P,C)],s0,s1)
    assert idx in (0,1)
    return {"passed":5,"total":5}


if __name__=="__main__":
    print(self_tests())

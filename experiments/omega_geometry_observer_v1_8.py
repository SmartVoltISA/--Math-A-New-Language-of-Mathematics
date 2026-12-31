import numpy as np

def basis_from_normal(normal):
    n=np.asarray(normal,dtype=float)
    if n.shape!=(4,) or not np.all(np.isfinite(n)) or np.linalg.norm(n)==0:
        raise ValueError("normal must be finite nonzero 4-vector")
    n=n/np.linalg.norm(n)
    _,_,vh=np.linalg.svd(n.reshape(1,4),full_matrices=True)
    return vh[1:,:]

def make_observer(normal,cov,name=""):
    cov=np.asarray(cov,dtype=float)
    if cov.shape!=(3,3) or not np.all(np.isfinite(cov)) or not np.allclose(cov,cov.T,atol=1e-10):
        raise ValueError("covariance must be finite symmetric 3x3")
    np.linalg.cholesky(cov)
    return {"P":basis_from_normal(normal),"cov":cov,"name":name}

def fit(observers,row,ids):
    aa,bb=[],[]
    for i in ids:
        y=row[i]
        if y is None: continue
        y=np.asarray(y,dtype=float)
        if y.shape!=(3,) or not np.all(np.isfinite(y)): continue
        L=np.linalg.cholesky(observers[i]["cov"])
        aa.append(np.linalg.solve(L,observers[i]["P"]))
        bb.append(np.linalg.solve(L,y))
    if not aa: raise ValueError("no available observations")
    A,b=np.vstack(aa),np.concatenate(bb)
    if np.linalg.matrix_rank(A,tol=1e-9)<4: raise ValueError("rank deficient")
    x=np.linalg.lstsq(A,b,rcond=None)[0]
    return x,np.linalg.inv(A.T@A)

def temporal_observer(observers,measurements,timestamps=None,window=8,
                      threshold=11.345,persistence=0.65,
                      state_rate_threshold=1.0,min_valid=3):
    """Timestamp-aware leave-one-out diagnostics; None marks a missing channel."""
    n,T=len(observers),len(measurements)
    if n<3 or T==0:
        return {"status":"INSUFFICIENT_EVIDENCE","reason":"invalid observer or time count"}
    if any(len(row)!=n for row in measurements):
        return {"status":"INSUFFICIENT_EVIDENCE","reason":"row width mismatch"}
    times=np.arange(T,dtype=float) if timestamps is None else np.asarray(timestamps,dtype=float)
    if times.shape!=(T,) or not np.all(np.isfinite(times)) or np.any(np.diff(times)<=0):
        return {"status":"INSUFFICIENT_EVIDENCE","reason":"timestamps must be finite and strictly increasing"}
    residuals=np.full((n,T),np.nan); states=[None]*T; counts=[]
    for t,row in enumerate(measurements):
        available=[i for i,y in enumerate(row) if y is not None]
        counts.append(len(available))
        try: states[t]=fit(observers,row,available)[0]
        except (ValueError,np.linalg.LinAlgError): pass
        for i in available:
            try:
                xloo,Cloo=fit(observers,row,[j for j in available if j!=i])
                r=np.asarray(row[i],dtype=float)-observers[i]["P"]@xloo
                S=observers[i]["cov"]+observers[i]["P"]@Cloo@observers[i]["P"].T
                residuals[i,t]=float(r@np.linalg.solve(S,r))
            except (ValueError,np.linalg.LinAlgError): pass
    reports=[]
    for i in range(n):
        ix=np.flatnonzero(np.isfinite(residuals[i])); valid=residuals[i,ix]
        if len(valid)<min_valid:
            reports.append({"observer":i,"status":"INSUFFICIENT_EVIDENCE","valid":int(len(valid))}); continue
        tail=valid[-window:]; exceed=float(np.mean(tail>threshold))
        full=float(np.mean(valid>threshold)); recent=float(np.median(tail))
        early=float(np.median(valid[:max(1,len(valid)//3)]))
        drift=recent>max(threshold,early*2.5); persistent=exceed>=persistence
        if persistent and drift: status="PERSISTENT_DRIFT"
        elif persistent: status="PERSISTENT_BIAS_OR_FAULT"
        elif np.max(valid)>threshold and full<persistence: status="TRANSIENT_OUTLIER"
        else: status="NO_FAULT_EVIDENCE"
        reports.append({"observer":i,"status":status,"valid":int(len(valid)),
                        "exceed_fraction":exceed,"recent_median_d2":recent,"early_median_d2":early})
    rates=[]
    valid_ix=[i for i,s in enumerate(states) if s is not None]
    for a,b in zip(valid_ix,valid_ix[1:]):
        rates.append(float(np.linalg.norm(states[b]-states[a])/(times[b]-times[a])))
    change=bool(rates and max(rates)>state_rate_threshold)
    faults=[r["observer"] for r in reports if r["status"] in
            ("PERSISTENT_DRIFT","PERSISTENT_BIAS_OR_FAULT")]
    enough=len(valid_ix)>=min_valid
    return {"status":"INSUFFICIENT_EVIDENCE" if not enough else
            ("FAULT_EVIDENCE" if faults else "OBSERVATION_CONSISTENT"),
            "fault_candidates":faults,"observers":reports,
            "state_change_detected":change,
            "state_change_max_rate":max(rates) if rates else None,
            "state_estimates":states,"timestamps":times.tolist(),
            "valid_channel_counts":counts,"loo_d2":residuals.tolist(),
            "note":"Common-mode ambiguity requires independent reference or process constraints."}

def self_tests():
    normals=np.vstack([np.eye(4),[[1,1,1,1],[1,-1,1,-1]]])[:6]
    obs=[make_observer(v,np.eye(3)*0.02,f"o{i}") for i,v in enumerate(normals)]
    rng=np.random.default_rng(77); seq=[]
    for t in range(24):
        x=np.array([0.1*t,np.sin(t/5),0.2,-0.1])
        seq.append([o["P"]@x+rng.multivariate_normal(np.zeros(3),o["cov"]) for o in obs])
    assert temporal_observer(obs,seq)["status"]=="OBSERVATION_CONSISTENT"
    trans=[[v.copy() for v in row] for row in seq]; trans[10][2]+=np.array([4.,-3.,3.])
    assert temporal_observer(obs,trans)["observers"][2]["status"]=="TRANSIENT_OUTLIER"
    drift=[[v.copy() for v in row] for row in seq]
    for t in range(24): drift[t][4]+=np.array([0.12*t,0,0])
    assert 4 in temporal_observer(obs,drift)["fault_candidates"]
    dx=np.array([2.,-1.,1.,0.5])
    common=[[row[i]+(obs[i]["P"]@dx if t>=12 else 0) for i in range(6)] for t,row in enumerate(seq)]
    rc=temporal_observer(obs,common)
    assert not rc["fault_candidates"] and rc["state_change_detected"]
    missing=[[v.copy() for v in row] for row in seq]; missing[8][2]=None
    rm=temporal_observer(obs,missing)
    assert rm["valid_channel_counts"][8]==5 and rm["state_estimates"][8] is not None
    sparse_ix=[0,4,8,12,16,20,23]
    rs=temporal_observer(obs,[seq[i] for i in sparse_ix],timestamps=sparse_ix)
    assert len(rs["timestamps"])==len(sparse_ix)
    bad=temporal_observer(obs,[seq[i] for i in sparse_ix],timestamps=[0,1,1,3,4,5,6])
    assert bad["status"]=="INSUFFICIENT_EVIDENCE"
    return 7

if __name__=="__main__":
    print("SELF_TESTS",self_tests())

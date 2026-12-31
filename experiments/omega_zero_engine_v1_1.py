""""Ω-ZERO Engine v1.1: finite-grammar automatic zero detection and observer comparison."""
from __future__ import annotations
from typing import Any

def _num(x): return isinstance(x, (int, float)) and not isinstance(x, bool)
def _zero(x, tol=0.0): return abs(x) <= tol

def _det(a):
    n=len(a)
    if n == 0 or any(len(r)!=n for r in a): return None
    m=[list(map(float,r)) for r in a]; d=1.0
    for i in range(n):
        p=max(range(i,n), key=lambda r: abs(m[r][i]))
        if abs(m[p][i]) < 1e-15: return 0.0
        if p!=i: m[i],m[p]=m[p],m[i]; d=-d
        q=m[i][i]; d*=q
        for r in range(i+1,n):
            f=m[r][i]/q
            for c in range(i+1,n): m[r][c]-=f*m[i][c]
    return d

def _candidate(kind,status,evidence,assumptions=None,limitations=None,relation=None):
    return {"candidate_type":kind,"status":status,"evidence":evidence,"assumptions":assumptions or [],"limitations":limitations or [],"relation":relation}

def analyze_auto(data: dict[str,Any], tolerance: float=0.0):
    if not isinstance(data,dict): raise TypeError("input must be a dictionary")
    if tolerance < 0: raise ValueError("tolerance must be non-negative")
    tested=[]; found=[]; tol=float(tolerance)
    def test(name,detected,detail,candidate=None):
        tested.append({"mechanism":name,"detected":bool(detected),"evidence":detail})
        if detected and candidate: found.append(candidate)
    if "value" in data and _num(data["value"]):
        z=_zero(data["value"],tol)
        test("scalar_zero",z,f"value={data['value']}, tolerance={tol}",_candidate("scalar_root","PROVEN_FROM_INPUT","The supplied scalar value satisfies the zero test."))
    if "vector" in data and isinstance(data["vector"],list) and all(_num(x) for x in data["vector"]):
        v=data["vector"]; z=all(_zero(x,tol) for x in v)
        test("zero_vector",z,f"components={v}; all components tested",_candidate("zero_vector","PROVEN_FROM_INPUT","Every supplied vector component is zero within tolerance."))
    if "matrix" in data and isinstance(data["matrix"],list) and all(isinstance(r,list) and all(_num(x) for x in r) for r in data["matrix"]):
        a=data["matrix"]; rectangular=bool(a) and len({len(r) for r in a})==1
        if rectangular:
            zm=all(_zero(x,tol) for r in a for x in r)
            test("zero_matrix",zm,"All matrix entries tested.",_candidate("zero_matrix","PROVEN_FROM_INPUT","Every supplied matrix entry is zero."))
            det=_det(a)
            if det is not None:
                dz=_zero(det,tol)
                test("zero_determinant",dz,f"computed determinant={det}",_candidate("zero_determinant","PROVEN_FROM_INPUT","The supplied square matrix has zero determinant.",relation="implied_by_zero_matrix" if zm else None))
        else: test("matrix_shape",False,"Matrix is ragged or empty; determinant/zero-matrix test not applied.")
    if "terms" in data and isinstance(data["terms"],list) and data["terms"] and all(_num(x) for x in data["terms"]):
        terms=data["terms"]; total=sum(terms); z=_zero(total,tol); allz=all(_zero(x,tol) for x in terms)
        test("cancellation",z and not allz,f"terms={terms}; sum={total}; all_terms_zero={allz}",_candidate("cancellation","PROVEN_FROM_INPUT","The aggregate is zero while at least one term is nonzero."))
        test("termwise_zero",allz,f"terms={terms}",_candidate("zero_vector","SUPPORTED_BY_INPUT","Every term is individually zero; this is not nontrivial cancellation."))
    if "distance" in data and _num(data["distance"]) and data["distance"] >= 0:
        z=_zero(data["distance"],tol); distinct=data.get("distinct_points") is True; metric=data.get("metric_kind","unknown")
        if z and distinct and metric=="metric":
            test("metric_separation",True,"Distinct points have zero distance under a claimed metric.",_candidate("metric_zero","CONTRADICTORY","This conflicts with metric identity of indiscernibles."))
        elif z and distinct and metric=="pseudometric":
            test("pseudometric_zero",True,"Distinct points have zero pseudometric distance.",_candidate("pseudometric_zero","PROVEN_FROM_INPUT","Zero distance between distinct points is permitted for a pseudometric."))
        elif z and distinct:
            test("metric_or_pseudometric",True,"Zero distance between distinct points; metric type not declared.",_candidate("metric_zero_or_pseudometric_zero","AMBIGUOUS","Need the declared distance structure to qualify the result."))
        else: test("distance_zero",z,f"distance={data['distance']}; distinct_points={distinct}; metric_kind={metric}",_candidate("metric_zero","SUPPORTED_BY_INPUT","Distance is zero; point identity and metric axioms are not fully established."))
    if "states" in data and "outputs" in data and isinstance(data["states"],list) and isinstance(data["outputs"],list) and len(data["states"])==len(data["outputs"]) and len(data["states"])>=2:
        collisions=[]
        for i in range(len(data["states"])):
            for j in range(i+1,len(data["states"])):
                if data["states"][i] != data["states"][j] and data["outputs"][i] == data["outputs"][j]: collisions.append((i,j))
        test("observer_collision",bool(collisions),f"Distinct state pairs with equal outputs: {collisions}",_candidate("observer_collision","PROVEN_FROM_INPUT","At least two distinct supplied states have equal supplied outputs."))
    if "start" in data and "end" in data:
        closed=data["start"]==data["end"]
        test("cycle_closure",closed,f"start={data['start']}; end={data['end']}",_candidate("cycle_closure","PROVEN_FROM_INPUT","The supplied start and end states are equal."))
    if "residual" in data and _num(data["residual"]):
        z=_zero(data["residual"],tol)
        test("residual_zero",z,f"residual={data['residual']}; tolerance={tol}",_candidate("residual_zero","PROVEN_FROM_INPUT","Residual is zero under the declared tolerance."))
    context={"dimension":data.get("dimension","unspecified"),"scale":data.get("scale","unspecified"),"observer":data.get("observer","unspecified"),"scope":data.get("scope","unspecified")}
    if found:
        independent={x['candidate_type'] for x in found if x.get("relation") != "implied_by_zero_matrix"}; overall="CLASSIFIED" if len(independent)==1 else "AMBIGUOUS"
    elif tested: overall="NO_ZERO_DETECTED"
    else: overall="INSUFFICIENT_EVIDENCE"
    return {"engine":"OMEGA-ZERO-ENGINE","version":"1.1","overall_status":overall,"context":context,"candidates":found,"tested_mechanisms":tested,"tolerance":tol,"limitations":["Automatic inference is restricted to the documented finite input grammar.","Dimension and scale labels are metadata; this engine does not infer physical dimension or scale transformations.","A detected algebraic property does not establish a physical law.","Floating-point determinant evaluation is numerical, not an exact certificate."]}

def compare_observers(observations: list[dict[str,Any]]):
    if not observations: return {"status":"INSUFFICIENT_EVIDENCE","agreements":[],"disagreements":[],"unseen":[]}
    by_state={}
    for row in observations:
        if not isinstance(row,dict) or not {"observer","state","output"} <= row.keys(): raise ValueError("each observation needs observer, state, output")
        by_state.setdefault(repr(row['state']),[]).append(row)
    agreements=[]; disagreements=[]
    for state,rows in by_state.items():
        if len(rows)<2: continue
        vals=[r['output'] for r in rows]; item={"state":state,"observers":[r['observer'] for r in rows],"outputs":vals}
        (agreements if all(v==vals[0] for v in vals) else disagreements).append(item)
    return {"status":"CONTRADICTORY" if disagreements else ("SUPPORTED_BY_INPUT" if agreements else "INSUFFICIENT_EVIDENCE"),"agreements":agreements,"disagreements":disagreements,"unseen":[k for k,v in by_state.items() if len(v)==1],"note":"Agreement/disagreement is relative to supplied observations; it does not prove global equivalence."}

def _tests():
    checks=[]
    def ck(name,cond):
        if not cond: raise AssertionError(name)
        checks.append(name)
    ck("scalar zero",analyze_auto({"value":0})["overall_status"]=="CLASSIFIED")
    ck("scalar nonzero",analyze_auto({"value":3})["overall_status"]=="NO_ZERO_DETECTED")
    ck("zero vector",any(c['candidate_type']=='zero_vector' for c in analyze_auto({"vector":[0,0]})['candidates']))
    ck("nonzero vector",not analyze_auto({"vector":[0,1]})['candidates'])
    ck("zero matrix",any(c['candidate_type']=='zero_matrix' for c in analyze_auto({"matrix":[[0,0],[0,0]]})['candidates']))
    ck("singular nonzero matrix",any(c['candidate_type']=='zero_determinant' for c in analyze_auto({"matrix":[[1,2],[2,4]]})['candidates']) and not any(c['candidate_type']=='zero_matrix' for c in analyze_auto({"matrix":[[1,2],[2,4]]})['candidates']))
    ck("cancellation",any(c['candidate_type']=='cancellation' for c in analyze_auto({"terms":[5,-5]})['candidates']))
    ck("all terms zero not cancellation",not any(c['candidate_type']=='cancellation' for c in analyze_auto({"terms":[0,0]})['candidates']))
    ck("metric contradiction",any(c['status']=='CONTRADICTORY' for c in analyze_auto({"distance":0,"distinct_points":True,"metric_kind":"metric"})['candidates']))
    ck("pseudometric",any(c['candidate_type']=='pseudometric_zero' for c in analyze_auto({"distance":0,"distinct_points":True,"metric_kind":"pseudometric"})['candidates']))
    ck("unknown metric ambiguous",any(c['status']=='AMBIGUOUS' for c in analyze_auto({"distance":0,"distinct_points":True})['candidates']))
    ck("observer collision",any(c['candidate_type']=='observer_collision' for c in analyze_auto({"states":["a","b"],"outputs":[1,1]})['candidates']))
    ck("cycle closure",any(c['candidate_type']=='cycle_closure' for c in analyze_auto({"start":[0,1],"end":[0,1]})['candidates']))
    ck("residual tolerance",any(c['candidate_type']=='residual_zero' for c in analyze_auto({"residual":0.001},tolerance=0.01)['candidates']))
    ck("dimension and scale retained",analyze_auto({"value":0,"dimension":"2D","scale":"local"})['context']=={"dimension":"2D","scale":"local","observer":"unspecified","scope":"unspecified"})
    ck("observer disagreement",compare_observers([{"observer":"A","state":"x","output":1},{"observer":"B","state":"x","output":2}])['status']=="CONTRADICTORY")
    ck("observer agreement",compare_observers([{"observer":"A","state":"x","output":1},{"observer":"B","state":"x","output":1}])['status']=="SUPPORTED_BY_INPUT")
    ck("no unsupported inference",analyze_auto({"dimension":"4D","scale":"global"})['overall_status']=="INSUFFICIENT_EVIDENCE")
    ck("implied candidate is not false ambiguity",analyze_auto({"matrix":[[0,0],[0,0]]})['overall_status']=="CLASSIFIED" and len(analyze_auto({"matrix":[[0,0],[0,0]]})['candidates'])==2)
    return checks

if __name__=='__main__':
    passed=_tests(); print(f"Ω-ZERO Engine v1.1: {len(passed)}/{len(passed)} PASS")
    for p in passed: print("PASS",p)
"
"""Ω-GEOMETRY Observer v0.3: continuous segment-plane cuts and synchronized reconstruction."""
from __future__ import annotations
from math import sqrt, sin, cos, pi
from typing import Iterable
V3=tuple[float,float,float]
V2=tuple[float,float]

def dot(a:V3,b:V3)->float: return sum(x*y for x,y in zip(a,b))
def sub(a:V3,b:V3)->V3: return tuple(x-y for x,y in zip(a,b))  # type: ignore
def add(a:V3,b:V3)->V3: return tuple(x+y for x,y in zip(a,b))  # type: ignore
def mul(a:V3,k:float)->V3: return tuple(x*k for x in a)  # type: ignore
def norm(a:V3)->float: return sqrt(dot(a,a))
def unit(a:V3)->V3:
    q=norm(a)
    if q==0: raise ValueError("zero normal")
    return mul(a,1/q)
def helix(radius=1.,pitch=.25,turns=2.,samples=721)->list[V3]:
    if radius<0 or turns<=0 or samples<2: raise ValueError("invalid helix parameters")
    return [(radius*cos(t),radius*sin(t),pitch*t) for t in (2*pi*turns*i/(samples-1) for i in range(samples))]
def signed_distance(p:V3,normal:V3,offset:float=0.)->float:
    return dot(p,unit(normal))-offset
def segment_plane_intersections(points:Iterable[V3],normal:V3,offset:float=0.,tol:float=1e-10)->list[dict]:
    pts=list(points)
    if len(pts)<2: raise ValueError("at least two points required")
    if tol<0: raise ValueError("tolerance must be non-negative")
    n=unit(normal); out=[]
    for i,(a,b) in enumerate(zip(pts,pts[1:])):
        da=dot(a,n)-offset; db=dot(b,n)-offset
        if abs(da)<=tol and abs(db)<=tol:
            out.append({"segment":i,"kind":"coplanar_segment","point":None,"parameter_interval":[0.,1.]})
        elif abs(da)<=tol:
            out.append({"segment":i,"kind":"endpoint","point":a,"t":0.})
        elif abs(db)<=tol:
            out.append({"segment":i,"kind":"endpoint","point":b,"t":1.})
        elif da*db<0:
            t=da/(da-db); p=add(a,mul(sub(b,a),t))
            out.append({"segment":i,"kind":"crossing","point":p,"t":t})
    return out
def reconstruct_from_xy_xz(xy:V2,xz:V2)->V3:
    # Synchronized orthographic projections share the same source point.
    return (xy[0],xy[1],xz[1])
def reconstruct_from_three(xy:V2,xz:V2,yz:V2,tol:float=1e-9)->dict:
    p=reconstruct_from_xy_xz(xy,xz)
    consistent=abs(yz[0]-p[1])<=tol and abs(yz[1]-p[2])<=tol
    return {"point":p,"consistent":consistent,"residuals":{"y_from_xy_vs_yz":abs(yz[0]-p[1]),"z_from_xz_vs_yz":abs(yz[1]-p[2])},
            "status":"SUPPORTED_BY_INPUT" if consistent else "CONTRADICTORY"}
def project_xy(p:V3)->V2: return (p[0],p[1])
def project_xz(p:V3)->V2: return (p[0],p[2])
def project_yz(p:V3)->V2: return (p[1],p[2])
def reconstruct_sequence(xy:list[V2],xz:list[V2],yz:list[V2],tol:float=1e-9)->dict:
    if not (len(xy)==len(xz)==len(yz)): raise ValueError("synchronized projection lengths must match")
    rows=[reconstruct_from_three(a,b,c,tol) for a,b,c in zip(xy,xz,yz)]
    return {"points":[r["point"] for r in rows],"all_consistent":all(r["consistent"] for r in rows),"checks":rows,
            "qualification":"SUPPORTED_BY_INPUT" if all(r["consistent"] for r in rows) else "CONTRADICTORY",
            "assumption":"Projection samples are synchronized and refer to the same source parameter/index."}
def ambiguity_witness_from_xy(p:V3,q:V3)->dict:
    same=project_xy(p)==project_xy(q)
    return {"states":[p,q],"same_xy_projection":same,"distinct_3d_states":p!=q,
            "xy_projection_noninjective_witness":same and p!=q}
def _tests():
    passed=[]
    def ck(name,cond):
        if not cond: raise AssertionError(name)
        passed.append(name)
    pts=helix(turns=1,samples=101)
    cuts=segment_plane_intersections([(-1.,0.,0.),(1.,0.,0.)],(1.,0.,0.))
    ck("segment crossing interpolated",len(cuts)==1 and cuts[0]["kind"]=="crossing" and norm(cuts[0]["point"])<1e-12)
    ck("crossing parameter midpoint",abs(cuts[0]["t"]-.5)<1e-12)
    ck("endpoint recognized",segment_plane_intersections([(0.,0.,0.),(1.,0.,0.)],(1.,0.,0.))[0]["kind"]=="endpoint")
    ck("coplanar segment recognized",segment_plane_intersections([(0.,1.,0.),(0.,2.,0.)],(1.,0.,0.))[0]["kind"]=="coplanar_segment")
    ck("parallel no intersection",len(segment_plane_intersections([(1.,0.,0.),(2.,0.,0.)],(0.,1.,0.)))==0)
    ck("invalid zero normal rejected",_raises(lambda:segment_plane_intersections(pts,(0.,0.,0.))))
    ck("negative tolerance rejected",_raises(lambda:segment_plane_intersections(pts,(1.,0.,0.),tol=-1.)))
    p=(2.,3.,5.); xy=project_xy(p); xz=project_xz(p); yz=project_yz(p)
    rec=reconstruct_from_three(xy,xz,yz)
    ck("three synchronized views reconstruct point",rec["consistent"] and rec["point"]==p)
    bad=reconstruct_from_three(xy,xz,(99.,5.))
    ck("inconsistent third view detected",not bad["consistent"] and bad["status"]=="CONTRADICTORY")
    ck("two views reconstruct point",reconstruct_from_xy_xz(xy,xz)==p)
    seq=reconstruct_sequence([project_xy(x) for x in pts],[project_xz(x) for x in pts],[project_yz(x) for x in pts])
    ck("synchronized helix reconstructs",seq["all_consistent"] and seq["points"]==pts)
    ck("mismatched sample counts rejected",_raises(lambda:reconstruct_sequence([(0.,0.)],[],[])))
    amb=ambiguity_witness_from_xy((1.,2.,3.),(1.,2.,8.))
    ck("single projection ambiguity witness",amb["xy_projection_noninjective_witness"])
    ck("distinct XY points not collision",not ambiguity_witness_from_xy((1.,2.,3.),(2.,2.,3.))["xy_projection_noninjective_witness"])
    # A plane x=0 cuts the sampled helix at interpolated locations, generally between samples.
    hcuts=segment_plane_intersections(pts,(1.,0.,0.),tol=1e-12)
    ck("helix plane intersections computed",len(hcuts)>0)
    ck("interpolated crossings lie on plane",all(abs(c["point"][0])<1e-9 for c in hcuts if c["kind"]=="crossing"))
    return passed
def _raises(fn):
    try: fn()
    except ValueError: return True
    return False
if __name__=="__main__":
    t=_tests(); print(f"Ω-GEOMETRY Observer v0.3: {len(t)}/{len(t)} PASS")
    for x in t: print("PASS",x)

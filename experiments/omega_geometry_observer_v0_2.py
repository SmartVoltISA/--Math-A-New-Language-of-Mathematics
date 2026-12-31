"""Ω-GEOMETRY Observer v0.2: arbitrary-plane projections, sampled sections, and scale windows."""
from __future__ import annotations
from math import sin, cos, pi, sqrt
from typing import Iterable
V3=tuple[float,float,float]
V2=tuple[float,float]
def dot(a:V3,b:V3)->float: return sum(x*y for x,y in zip(a,b))
def sub(a:V3,b:V3)->V3: return tuple(x-y for x,y in zip(a,b))  # type: ignore
def norm(a:V3)->float: return sqrt(dot(a,a))
def unit(a:V3)->V3:
    n=norm(a)
    if n==0: raise ValueError("zero vector cannot define a direction")
    return tuple(x/n for x in a)  # type: ignore
def helix(radius:float=1.0,pitch_per_radian:float=.25,turns:float=2.0,samples:int=721)->list[V3]:
    if radius<0 or turns<=0 or samples<3: raise ValueError("invalid helix parameters")
    return [(radius*cos(t),radius*sin(t),pitch_per_radian*t) for t in (2*pi*turns*i/(samples-1) for i in range(samples))]
def plane_basis(normal:V3, preferred_u:V3|None=None)->tuple[V3,V3,V3]:
    n=unit(normal); seed=preferred_u if preferred_u is not None else ((1.,0.,0.) if abs(n[0])<.9 else (0.,1.,0.))
    u=unit(sub(seed,tuple(dot(seed,n)*x for x in n)))  # type: ignore
    v=unit((n[1]*u[2]-n[2]*u[1],n[2]*u[0]-n[0]*u[2],n[0]*u[1]-n[1]*u[0]))
    return u,v,n
def project_arbitrary(points:Iterable[V3],normal:V3,origin:V3=(0.,0.,0.),preferred_u:V3|None=None)->list[V2]:
    u,v,_=plane_basis(normal,preferred_u)
    return [(dot(sub(p,origin),u),dot(sub(p,origin),v)) for p in points]
def sampled_section(points:Iterable[V3],normal:V3,offset:float=0.,origin:V3=(0.,0.,0.),tolerance:float=1e-6)->list[V3]:
    if tolerance<0: raise ValueError("tolerance must be non-negative")
    n=unit(normal); o=tuple(origin[i]+offset*n[i] for i in range(3))
    return [p for p in points if abs(dot(sub(p,o),n))<=tolerance]
def scale_window(points:list[V3],start_fraction:float,end_fraction:float)->list[V3]:
    if not 0<=start_fraction<end_fraction<=1: raise ValueError("fractions must satisfy 0 <= start < end <= 1")
    if len(points)<2: raise ValueError("at least two points required")
    a=int(round(start_fraction*(len(points)-1))); b=int(round(end_fraction*(len(points)-1)))
    return points[a:b+1]
def projection_collision_audit(points:list[V3],projected:list[V2],digits:int=9)->dict:
    if len(points)!=len(projected): raise ValueError("source and projection lengths differ")
    keys=[(round(x,digits),round(y,digits)) for x,y in projected]; collisions=len(keys)-len(set(keys))
    return {"samples":len(points),"unique_projected_samples":len(set(keys)),"sample_collisions":collisions,
            "sampled_noninjectivity":collisions>0,"warning":"Finite samples only; not a proof about the continuous object."}
def multiscale_projection(points:list[V3],normal:V3)->dict:
    windows={"local":scale_window(points,0.,.15),"middle":scale_window(points,.35,.65),"global":points[:]}
    result={}
    for name,segment in windows.items():
        q=project_arbitrary(segment,normal)
        result[name]={"source_samples":len(segment),"projection_bounds":{"u":[min(x for x,_ in q),max(x for x,_ in q)],"v":[min(y for _,y in q),max(y for _,y in q)]},"collision_audit":projection_collision_audit(segment,q)}
    return {"normal":normal,"scales":result,"caution":"Local/middle/global are parameter windows, not universal physical scale definitions."}
def _raises(fn):
    try: fn()
    except ValueError: return True
    return False
def _tests():
    passed=[]
    def ck(name,condition):
        if not condition: raise AssertionError(name)
        passed.append(name)
    pts=helix(radius=2,pitch_per_radian=.4,turns=2,samples=721)
    ck("helix generated",len(pts)==721)
    u,v,n=plane_basis((0,0,1))
    ck("basis unit vectors",all(abs(norm(q)-1)<1e-9 for q in (u,v,n)))
    ck("basis orthogonal",max(abs(dot(u,v)),abs(dot(u,n)),abs(dot(v,n)))<1e-9)
    qxy=project_arbitrary(pts,(0,0,1))
    ck("XY matches coordinates",max(abs(q[0]-p[0])+abs(q[1]-p[1]) for p,q in zip(pts,qxy))<1e-9)
    qtilt=project_arbitrary(pts,(1,1,1))
    ck("tilted projection finite",all(abs(a)<100 and abs(b)<100 for a,b in qtilt))
    ck("tilted projection differs",any(abs(a-c)+abs(b-d)>1e-5 for (a,b),(c,d) in zip(qxy,qtilt)))
    ck("collision audit sample count",projection_collision_audit(pts,qxy)["samples"]==721)
    line=[(float(i),0.,0.) for i in range(-5,6)]
    ck("section retains points on plane",len(sampled_section(line,(0,1,0),tolerance=0))==len(line))
    ck("parallel offset section empty",len(sampled_section(line,(0,1,0),offset=1.,tolerance=1e-9))==0)
    ck("transverse section intersects sampled line",sampled_section(line,(1,0,0),tolerance=1e-9)==[(0.,0.,0.)])
    ck("local window shorter",len(scale_window(pts,0.,.15))<len(pts))
    ck("global window complete",len(scale_window(pts,0.,1.))==len(pts))
    ck("three scales reported",set(multiscale_projection(pts,(0,0,1))["scales"])=={"local","middle","global"})
    ck("zero normal rejected",_raises(lambda:plane_basis((0,0,0))))
    ck("invalid scale rejected",_raises(lambda:scale_window(pts,.8,.2)))
    ck("negative tolerance rejected",_raises(lambda:sampled_section(pts,(0,0,1),tolerance=-1)))
    return passed
if __name__=="__main__":
    tests=_tests(); print(f"Ω-GEOMETRY Observer v0.2: {len(tests)}/{len(tests)} PASS")
    for name in tests: print("PASS",name)

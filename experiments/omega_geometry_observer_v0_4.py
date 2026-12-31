"""Ω-GEOMETRY Observer v0.4: 4D-to-3D projections and reconstruction."""
from __future__ import annotations
from math import sqrt, sin, cos, pi
V4=tuple[float,float,float,float]
V3=tuple[float,float,float]
def dot4(a:V4,b:V4)->float: return sum(x*y for x,y in zip(a,b))
def norm4(a:V4)->float: return sqrt(dot4(a,a))
def unit4(a:V4)->V4:
    n=norm4(a)
    if n==0: raise ValueError("zero normal")
    return tuple(x/n for x in a) # type: ignore
def project_drop_axis(p:V4,axis:int)->V3:
    if axis not in (0,1,2,3): raise ValueError("axis must be 0..3")
    return tuple(p[i] for i in range(4) if i!=axis) # type: ignore
def project_hyperplane(p:V4,normal:V4,origin:V4=(0.,0.,0.,0.))->V3:
    n=unit4(normal); basis=[]
    for seed in ((1.,0.,0.,0.),(0.,1.,0.,0.),(0.,0.,1.,0.),(0.,0.,0.,1.)):
        q=tuple(seed[i]-dot4(seed,n)*n[i] for i in range(4))
        for b in basis:
            c=dot4(q,b); q=tuple(q[i]-c*b[i] for i in range(4))
        length=norm4(q)
        if length>1e-10: basis.append(tuple(x/length for x in q))
        if len(basis)==3: break
    if len(basis)!=3: raise ValueError("could not construct hyperplane basis")
    d=tuple(p[i]-origin[i] for i in range(4))
    return tuple(dot4(d,b) for b in basis) # type: ignore
def reconstruct_drop_w(p3:V3,w:float)->V4: return (p3[0],p3[1],p3[2],w)
def reconstruct_four_drop_views(xyz:V3,xyw:V3,xzw:V3,yzw:V3,tol:float=1e-9)->dict:
    p=(xyz[0],xyz[1],xyz[2],xyw[2])
    residuals={"xzw_x":abs(xzw[0]-p[0]),"xzw_z":abs(xzw[1]-p[2]),"xzw_w":abs(xzw[2]-p[3]),
               "yzw_y":abs(yzw[0]-p[1]),"yzw_z":abs(yzw[1]-p[2]),"yzw_w":abs(yzw[2]-p[3])}
    ok=all(v<=tol for v in residuals.values())
    return {"point":p,"residuals":residuals,"consistent":ok,"status":"SUPPORTED_BY_INPUT" if ok else "CONTRADICTORY",
            "assumption":"All 3D views are synchronized observations of the same 4D point."}
def project_coordinate_views(p:V4)->dict:
    x,y,z,w=p
    return {"xyz":(x,y,z),"xyw":(x,y,w),"xzw":(x,z,w),"yzw":(y,z,w)}
def hyperhelix(samples:int=301)->list[V4]:
    if samples<2: raise ValueError("samples must be >=2")
    return [(cos(t),sin(t),cos(2*t),sin(2*t)) for t in (2*pi*i/(samples-1) for i in range(samples))]
def _raises(fn):
    try: fn()
    except ValueError: return True
    return False
def _tests():
    passed=[]
    def ck(name,cond):
        if not cond: raise AssertionError(name)
        passed.append(name)
    p=(1.,2.,3.,4.)
    ck("drop W gives XYZ",project_drop_axis(p,3)==(1.,2.,3.))
    ck("drop X gives YZW",project_drop_axis(p,0)==(2.,3.,4.))
    ck("four coordinate views",project_coordinate_views(p)=={"xyz":(1.,2.,3.),"xyw":(1.,2.,4.),"xzw":(1.,3.,4.),"yzw":(2.,3.,4.)})
    views=project_coordinate_views(p); rec=reconstruct_four_drop_views(views["xyz"],views["xyw"],views["xzw"],views["yzw"])
    ck("four views reconstruct 4D point",rec["consistent"] and rec["point"]==p)
    bad=(views["yzw"][0],views["yzw"][1],views["yzw"][2]+.2)
    ck("inconsistent view detected",not reconstruct_four_drop_views(views["xyz"],views["xyw"],views["xzw"],bad)["consistent"])
    ck("single 3D view cannot recover W",reconstruct_drop_w(views["xyz"],99.)[3]==99.)
    ck("different W shares XYZ projection",project_drop_axis((1.,2.,3.,4.),3)==project_drop_axis((1.,2.,3.,9.),3))
    ck("different W states remain distinct",(1.,2.,3.,4.)!=(1.,2.,3.,9.))
    h=hyperhelix()
    ck("4D curve generated",len(h)==301)
    ck("4D curve lies on 3-sphere",all(abs(sum(x*x for x in q)-2.)<1e-9 for q in h))
    ph=project_hyperplane(p,(0.,0.,0.,1.))
    ck("W-normal hyperplane projection equals XYZ",max(abs(a-b) for a,b in zip(ph,(1.,2.,3.)))<1e-9)
    ck("tilted hyperplane projection finite",all(abs(x)<10 for x in project_hyperplane(p,(1.,1.,1.,1.))))
    ck("zero normal rejected",_raises(lambda:project_hyperplane(p,(0.,0.,0.,0.))))
    ck("invalid dropped axis rejected",_raises(lambda:project_drop_axis(p,4)))
    ck("invalid sample count rejected",_raises(lambda:hyperhelix(1)))
    return passed
if __name__=="__main__":
    tests=_tests(); print(f"Ω-GEOMETRY Observer v0.4: {len(tests)}/{len(tests)} PASS")
    for t in tests: print("PASS",t)

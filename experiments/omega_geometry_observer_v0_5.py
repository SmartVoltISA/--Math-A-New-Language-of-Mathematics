"""Ω-GEOMETRY Observer v0.5: 4D rotations, invariants, and multiscale windows."""
from __future__ import annotations
from math import cos, sin, sqrt, pi
V4=tuple[float,float,float,float]
def norm2(p:V4)->float: return sum(x*x for x in p)
def rotate_plane(p:V4,i:int,j:int,angle:float)->V4:
    if i not in range(4) or j not in range(4) or i==j: raise ValueError("choose two distinct axes in 0..3")
    q=list(p); c=cos(angle); s=sin(angle); a,b=p[i],p[j]
    q[i]=c*a-s*b; q[j]=s*a+c*b
    return tuple(q) # type: ignore
def rotate_sequence(points:list[V4],i:int,j:int,angle:float)->list[V4]:
    return [rotate_plane(p,i,j,angle) for p in points]
def distance4(a:V4,b:V4)->float: return sqrt(sum((x-y)**2 for x,y in zip(a,b)))
def project_xyz(p:V4)->tuple[float,float,float]: return (p[0],p[1],p[2])
def hyperhelix(n:int=401)->list[V4]:
    if n<2: raise ValueError("n must be >=2")
    return [(cos(t),sin(t),cos(2*t),sin(2*t)) for t in (2*pi*k/(n-1) for k in range(n))]
def scale_windows(points:list[V4])->dict:
    if len(points)<2: raise ValueError("at least two points")
    m=len(points)-1
    return {"local":points[:max(2,int(.15*m)+1)],"middle":points[int(.4*m):int(.6*m)+1],"global":points[:]}
def invariant_audit(before:list[V4],after:list[V4],tol:float=1e-9)->dict:
    if len(before)!=len(after): raise ValueError("point counts differ")
    ne=[abs(norm2(a)-norm2(b)) for a,b in zip(before,after)]
    pe=[abs(distance4(before[i],before[j])-distance4(after[i],after[j])) for i in range(len(before)) for j in range(i+1,len(before))]
    return {"max_norm_squared_error":max(ne,default=0.),"max_pairwise_distance_error":max(pe,default=0.),
            "norm_squared_preserved":all(e<=tol for e in ne),"pairwise_distances_preserved":all(e<=tol for e in pe),"tolerance":tol}
def projection_change(before:list[V4],after:list[V4])->dict:
    if len(before)!=len(after): raise ValueError("point counts differ")
    ds=[distance4(project_xyz(a)+(0.,),project_xyz(b)+(0.,)) for a,b in zip(before,after)]
    return {"max_xyz_projection_displacement":max(ds,default=0.),"projection_changed":any(d>1e-9 for d in ds),
            "note":"A changed XYZ projection does not imply a changed 4D intrinsic geometry."}
def _raises(fn):
    try: fn()
    except ValueError: return True
    return False
def _tests():
    t=[]
    def ck(name,condition):
        if not condition: raise AssertionError(name)
        t.append(name)
    p=(1.,2.,3.,4.)
    ck("rotation preserves norm",abs(norm2(rotate_plane(p,0,3,.7))-norm2(p))<1e-10)
    ck("zero angle identity",rotate_plane(p,1,2,0.)==p)
    q=rotate_plane(p,0,1,.43); r=rotate_plane(q,0,1,-.43)
    ck("inverse rotation recovers point",distance4(p,r)<1e-10)
    ck("rotation changes coordinates",distance4(p,q)>1e-3)
    pts=hyperhelix(41); rotated=rotate_sequence(pts,0,3,.31); audit=invariant_audit(pts,rotated)
    ck("curve norm invariant",audit["norm_squared_preserved"])
    ck("pairwise distances invariant",audit["pairwise_distances_preserved"])
    ck("XYZ projection changes after rotation",projection_change(pts,rotated)["projection_changed"])
    ck("rotation in ZW plane changes XYZ projection",projection_change(pts,rotate_sequence(pts,2,3,.2))["projection_changed"])
    windows=scale_windows(pts)
    ck("all scale windows present",set(windows)=={"local","middle","global"})
    ck("local window smaller than global",len(windows["local"])<len(windows["global"]))
    ck("global window preserves full curve",windows["global"]==pts)
    ck("distance to origin invariant",abs(distance4(p,(0.,0.,0.,0.))-distance4(q,(0.,0.,0.,0.)))<1e-10)
    ck("same-axis rotation rejected",_raises(lambda:rotate_plane(p,2,2,.2)))
    ck("invalid axis rejected",_raises(lambda:rotate_plane(p,0,4,.2)))
    ck("invalid curve size rejected",_raises(lambda:hyperhelix(1)))
    ck("mismatched audit lengths rejected",_raises(lambda:invariant_audit(pts,rotated[:-1])))
    return t
if __name__=="__main__":
    tests=_tests(); print(f"Ω-GEOMETRY Observer v0.5: {len(tests)}/{len(tests)} PASS")
    for name in tests: print("PASS",name)

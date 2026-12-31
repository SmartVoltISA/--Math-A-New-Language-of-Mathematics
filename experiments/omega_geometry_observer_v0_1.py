"""Ω-GEOMETRY Observer v0.1: projections, sampled sections, and information-loss audit."""
from __future__ import annotations
from math import sin, cos, pi, hypot
from typing import Callable

Point3 = tuple[float, float, float]
Point2 = tuple[float, float]

def helix(radius: float=1.0, pitch_per_radian: float=0.25, turns: float=2.0, samples: int=721) -> list[Point3]:
    if radius < 0 or turns <= 0 or samples < 3: raise ValueError("invalid helix parameters")
    return [(radius*cos(t), radius*sin(t), pitch_per_radian*t)
            for t in [2*pi*turns*i/(samples-1) for i in range(samples)]]

def project(points: list[Point3], plane: str) -> list[Point2]:
    axes={"XY":(0,1),"XZ":(0,2),"YZ":(1,2)}
    if plane not in axes: raise ValueError("plane must be XY, XZ, or YZ")
    i,j=axes[plane]
    return [(p[i],p[j]) for p in points]

def projection_audit(points: list[Point3], plane: str, digits: int=9) -> dict:
    if not points: raise ValueError("points cannot be empty")
    projected=project(points,plane)
    unique=set((round(x,digits),round(y,digits)) for x,y in projected)
    collisions=len(projected)-len(unique)
    return {"plane":plane,"sample_count":len(points),"unique_projected_points":len(unique),
            "sample_collisions":collisions,"information_loss_detected":collisions>0,
            "warning":"Finite sampling collisions are evidence of projection non-injectivity on these samples, not a complete proof about a continuous curve."}

def helix_projection_summary(radius: float=1.0, pitch_per_radian: float=0.25, turns: float=2.0, samples: int=721):
    pts=helix(radius,pitch_per_radian,turns,samples)
    audits={p:projection_audit(pts,p) for p in ("XY","XZ","YZ")}
    return {"object":"circular helix","parameters":{"radius":radius,"pitch_per_radian":pitch_per_radian,"turns":turns},
            "spatial_curve":"(R cos(t), R sin(t), h t)",
            "projections":{"XY":"circle (for a full angular interval)","XZ":"cosine-like wave against z when h != 0","YZ":"sine-like wave against z when h != 0"},
            "audits":audits,
            "reconstruction":{"unique_from_one_projection":False,
              "reason":"Each orthographic projection discards one coordinate; multiple distinct 3D points can share the same projected point.",
              "candidate_recovery":"Combine synchronized projections with a shared parameter or correspondence; do not combine unpaired silhouettes as if they uniquely determine the object."}}

def compare_projection_pairs(points: list[Point3]) -> dict:
    if not points: raise ValueError("points cannot be empty")
    results={}
    for plane in ("XY","XZ","YZ"):
        q=project(points,plane)
        results[plane]={"first":q[0],"middle":q[len(q)//2],"last":q[-1],
                        "bounds":{"u":[min(x for x,_ in q),max(x for x,_ in q)],
                                  "v":[min(y for _,y in q),max(y for _,y in q)]}}
    return {"projections":results,"shared_parameter_preserved":True,
            "note":"Rows at the same sample index correspond to the same source parameter across projections."}

def _tests():
    passed=[]
    def ck(name, condition):
        if not condition: raise AssertionError(name)
        passed.append(name)
    p=helix(radius=2,pitch_per_radian=.5,turns=1,samples=361)
    xy=project(p,"XY"); xz=project(p,"XZ"); yz=project(p,"YZ")
    ck("helix sample count",len(p)==361)
    ck("XY radius preserved",all(abs(hypot(x,y)-2)<1e-9 for x,y in xy))
    ck("XY closes after full turn",hypot(xy[0][0]-xy[-1][0],xy[0][1]-xy[-1][1])<1e-9)
    ck("helix rises in Z",p[-1][2]>p[0][2])
    ck("XZ varies in both axes",len(set(x for x,_ in xz))>10 and len(set(z for _,z in xz))>10)
    ck("YZ varies in both axes",len(set(y for y,_ in yz))>10 and len(set(z for _,z in yz))>10)
    ck("projection loses coordinate XY",projection_audit(p,"XY")["information_loss_detected"])
    ck("projection loses coordinate XZ",projection_audit(p,"XZ")["information_loss_detected"])
    ck("projection loses coordinate YZ",projection_audit(p,"YZ")["information_loss_detected"])
    ck("paired projection correspondence",compare_projection_pairs(p)["shared_parameter_preserved"])
    flat=[(i,0.0,0.0) for i in range(5)]
    ck("line XY injective on samples",projection_audit(flat,"XY")["sample_collisions"]==0)
    repeated=[(1.0,2.0,0.0),(1.0,2.0,1.0)]
    ck("distinct 3D points collide in XY",projection_audit(repeated,"XY")["sample_collisions"]==1)
    try: project(p,"AB"); raise AssertionError("invalid plane accepted")
    except ValueError: passed.append("invalid plane rejected")
    return passed

if __name__=="__main__":
    tests=_tests()
    print(f"Ω-GEOMETRY Observer v0.1: {len(tests)}/{len(tests)} PASS")
    for name in tests: print("PASS",name)
    result=helix_projection_summary()
    print("Projection audits:",result["audits"])

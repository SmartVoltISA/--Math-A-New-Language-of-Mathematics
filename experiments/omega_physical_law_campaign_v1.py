"""Physical-law validation harness for Ω Observer v2.5.
Synthetic trajectories generated from four textbook physical models.
Tests transfer of generic residual/model selection, not discovery of physical laws.
"""
import numpy as np, json, importlib.util, pathlib
from collections import Counter

SRC=pathlib.Path(__file__).with_name("omega_geometry_observer_v2_5.py")
spec=importlib.util.spec_from_file_location("omega_v25",SRC)
omega=importlib.util.module_from_spec(spec); spec.loader.exec_module(omega)
SYSTEMS=("newton_projectile","harmonic_oscillator","elastic_collision","rc_circuit")
TRUTHS=("H0","STATE_CHANGE","COMMON_GAIN","NONLINEAR_RESPONSE","LOCAL_OBSERVER_FAULT","NOISE_INFLATION","MIX_STATE_GAIN","MIX_LOCAL_NOISE","UNMODELLED")

def physical_signature(system, params):
    t=np.linspace(.1,1.,8)
    if system=="newton_projectile":
        g,v,theta=params["g"],params["v"],params["theta"]
        x=v*np.cos(theta)*t; y=v*np.sin(theta)*t-.5*g*t*t
        speed=np.hypot(np.full_like(t,v*np.cos(theta)),v*np.sin(theta)-g*t)
        vals=np.column_stack([x,y,speed])
        ya=v*np.sin(theta)*t-.5*(g*1.35)*t*t
        delta=np.column_stack([np.zeros(8),ya-y,np.zeros(8)])
    elif system=="harmonic_oscillator":
        m,k,A=params["m"],params["k"],params["A"]; w=np.sqrt(k/m)
        x=A*np.cos(w*t); vel=-A*w*np.sin(w*t); E=.5*k*x*x+.5*m*vel*vel
        vals=np.column_stack([x,vel,E]); wa=np.sqrt(1.3*k/m)
        delta=np.column_stack([A*np.cos(wa*t)-x,np.zeros(8),np.zeros(8)])
    elif system=="elastic_collision":
        m1,m2,u1,u2=params["m1"],params["m2"],params["u1"],params["u2"]
        v1=((m1-m2)*u1+2*m2*u2)/(m1+m2); v2=(2*m1*u1+(m2-m1)*u2)/(m1+m2)
        vals=np.column_stack([np.full(8,v1),np.full(8,v2),np.full(8,.5*m1*u1*u1+.5*m2*u2*u2)])
        va1=((m1-m2)*(1.15*u1)+2*m2*u2)/(m1+m2)
        va2=(2*m1*(1.15*u1)+(m2-m1)*u2)/(m1+m2)
        delta=np.column_stack([np.full(8,va1-v1),np.full(8,va2-v2),np.zeros(8)])
    else:
        R,C,V=params["R"],params["C"],params["V"]; tau=R*C
        vc=V*(1-np.exp(-t/tau)); cur=(V/R)*np.exp(-t/tau); E=.5*C*vc*vc
        vals=np.column_stack([vc,cur,E]); tau2=1.3*tau; vc2=V*(1-np.exp(-t/tau2))
        delta=np.column_stack([vc2-vc,np.zeros(8),.5*C*(vc2*vc2-vc*vc)])
    return vals,delta

def generate(system,truth,rng,strength):
    params={"newton_projectile":dict(g=9.81,v=18.,theta=.72),
      "harmonic_oscillator":dict(m=1.2,k=8.,A=.7),
      "elastic_collision":dict(m1=1.4,m2=.9,u1=2.2,u2=-.3),
      "rc_circuit":dict(R=1000.,C=470e-6,V=12.)}[system]
    base,delta=physical_signature(system,params)
    scale=np.maximum(np.std(base,axis=0),np.maximum(np.mean(np.abs(base),axis=0)*.08,1e-4))
    b=(base/scale).reshape(-1); d=(delta/scale).reshape(-1); q=b*b
    y=b+rng.normal(0,.12,size=b.shape); ids=np.repeat(np.arange(8),3)
    if truth=="STATE_CHANGE": y+=strength*d
    elif truth=="COMMON_GAIN": y+=strength*.25*b
    elif truth=="NONLINEAR_RESPONSE": y+=strength*.20*q
    elif truth=="LOCAL_OBSERVER_FAULT": y[ids==3]+=strength*np.array([.65,-.5,.55])
    elif truth=="NOISE_INFLATION": y+=rng.normal(0,.24*strength,size=b.shape)
    elif truth=="MIX_STATE_GAIN": y+=strength*d+strength*.25*b
    elif truth=="MIX_LOCAL_NOISE":
        y[ids==3]+=strength*np.array([.65,-.5,.55]); y+=rng.normal(0,.24*strength,size=b.shape)
    elif truth=="UNMODELLED":
        y+=strength*((-1.)**np.repeat(np.arange(8),3))*np.tile(np.array([.4,-.2,.3]),8)
        y+=strength*.15*np.sin(np.arange(len(y))*1.7)
    if rng.random()<.5:
        for j in range(8):
            z=rng.normal(0,.07); y[j*3:(j+1)*3]+=z*np.array([1.,.7,-.4])
    if rng.random()<.5: y+=rng.normal(0,.05,size=y.shape)
    return y,b,d,q,ids

def run_campaign(seed,trials=200):
    rng=np.random.default_rng(seed); result={}
    for system in SYSTEMS:
        result[system]={}
        for truth in TRUTHS:
            counts=Counter()
            for _ in range(trials):
                strength=float(rng.choice([.35,.65,1.]))
                args=generate(system,truth,rng,strength)
                counts[omega.diagnose(*args)[0]]+=1
            result[system][truth]=dict(counts)
    return result

def law_invariants():
    t=np.linspace(0,2,1001); g=9.81; v=20.; th=.6
    y=v*np.sin(th)*t-.5*g*t*t
    m,k,A=1.2,8.,.7; w=np.sqrt(k/m); x=A*np.cos(w*t); vel=-A*w*np.sin(w*t)
    E=.5*k*x*x+.5*m*vel*vel
    m1,m2,u1,u2=1.4,.9,2.2,-.3
    v1=((m1-m2)*u1+2*m2*u2)/(m1+m2); v2=(2*m1*u1+(m2-m1)*u2)/(m1+m2)
    p0=m1*u1+m2*u2; p1=m1*v1+m2*v2
    e0=.5*m1*u1*u1+.5*m2*u2*u2; e1=.5*m1*v1*v1+.5*m2*v2*v2
    R,C,V=1000.,470e-6,12.; tt=np.linspace(0,5*R*C,1001)
    vc=V*(1-np.exp(-tt/(R*C))); cur=(V/R)*np.exp(-tt/(R*C))
    return {"projectile_equation_max_error":float(np.max(np.abs(y-(v*np.sin(th)*t-.5*g*t*t)))),
      "oscillator_energy_relative_range":float((E.max()-E.min())/E.mean()),
      "collision_momentum_relative_error":float(abs(p1-p0)/abs(p0)),
      "collision_energy_relative_error":float(abs(e1-e0)/e0),
      "rc_kvl_max_relative_error":float(np.max(np.abs(V-vc-R*cur))/V),"rc_time_constant_s":R*C}

if __name__=="__main__":
    print("INVARIANTS",json.dumps(law_invariants(),indent=2))
    print("V2_5_SELF_TESTS",omega.self_tests())
    for seed in (20270131,20270201):
        print("CAMPAIGN",seed,json.dumps(run_campaign(seed,200),sort_keys=True))

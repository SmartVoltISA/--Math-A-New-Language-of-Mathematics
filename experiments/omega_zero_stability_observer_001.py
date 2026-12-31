#!/usr/bin/env python3
"""Ω-ZERO Stability / Robust Observer 001. Standard library only."""
from fractions import Fraction as F

def ratio(p, x, y):
    return abs(p(x)-p(y))/abs(x-y)

def check(name, condition):
    if not condition:
        raise AssertionError(name)
    print(f"PASS: {name}")

def main():
    check("identity injective on sample", len({F(x) for x in range(-5,6)}) == 11)
    check("identity pairwise ratio exactly 1", all(ratio(lambda x:x,F(x),F(y))==1 for x in range(-5,6) for y in range(x+1,6)))
    eps=F(1,1000); p_eps=lambda x:eps*x
    check("small-gain map injective for epsilon > 0",p_eps(F(1))!=p_eps(F(2)))
    check("small-gain lower ratio equals epsilon",ratio(p_eps,F(-2),F(3))==eps)
    eta=F(1,10000)
    check("small-gain inverse amplifies noise by 1/epsilon",abs((p_eps(F(2))+eta)/eps-F(2))==eta/eps)
    cube=lambda x:x**3
    check("cube strictly increasing on ordered rational sample",all(cube(F(x))<cube(F(y)) for x in range(-4,4) for y in range(x+1,5)))
    r1=ratio(cube,F(0),F(1,100)); r2=ratio(cube,F(0),F(1,1000))
    check("cube secant ratio collapses near zero",r2<r1 and r2==F(1,1000000))
    delta=F(1,10**9)
    check("cube-root inverse amplifies tiny output displacement",float(delta)**(1/3)>float(delta)*100)
    square=lambda x:x*x
    check("square has exact sign collision on R",square(F(-2))==square(F(2)) and F(-2)!=F(2))
    check("square injective on nonnegative ordered sample",all(square(F(x))<square(F(y)) for x in range(5) for y in range(x+1,6)))
    check("square lower ratio approaches zero at boundary",ratio(square,F(0),F(1,1000))==F(1,1000))
    check("zero-noise square observation remains sign-ambiguous",square(F(-3))==square(F(3))==9)
    check("cube zero preimage is zero on tested points",[x for x in map(F,range(-3,4)) if cube(x)==0]==[F(0)])
    check("square collision can occur at nonzero output",square(F(-3))==square(F(3))==9)
    print("RESULT: 14/14 checks PASS")

if __name__=="__main__":
    main()

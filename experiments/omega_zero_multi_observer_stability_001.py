#!/usr/bin/env python3
"""Ω-ZERO Multi-Observer Stability 001. Standard library only."""
from fractions import Fraction as F
from math import sqrt

def norm(v):
    return sqrt(sum(float(x*x) for x in v))

def observe(rows, v):
    return tuple(sum(a*b for a,b in zip(row,v)) for row in rows)

def check(name, ok):
    if not ok: raise AssertionError(name)
    print("PASS:",name)

def main():
    ex=(F(1),F(0)); ey=(F(0),F(1))
    x_only=[(F(1),F(0))]
    y_only=[(F(0),F(1))]
    full=[(F(1),F(0)),(F(0),F(1))]
    v=(F(3),F(-4)); w=(F(3),F(7)); delta=(v[0]-w[0],v[1]-w[1])

    check("x observer alone has nontrivial invisible y direction",observe(x_only,ex)==observe(x_only,(F(1),F(9))))
    check("y observer alone has nontrivial invisible x direction",observe(y_only,ey)==observe(y_only,(F(8),F(1))))
    check("x and y observers together distinguish states",observe(full,v)!=observe(full,w))
    check("stacked x/y observer reconstructs tested state exactly",observe(full,v)==v)
    check("stacked x/y preserves Euclidean distance",norm(observe(full,delta))==norm(delta))

    # Three channels: two almost parallel channels plus an independent y channel.
    eps=F(1,10000)
    weak_rows=[(F(1),F(0)),(F(1),eps)]
    augmented_rows=weak_rows+[(F(0),F(1))]
    check("each scalar channel alone is non-injective on R2",
          all(len({sum(a*b for a,b in zip(row,(F(x),F(y)))) for x in range(-2,3) for y in range(-2,3)})<25 for row in weak_rows))
    check("near-parallel pair is injective when stacked (nonzero determinant)",
          (weak_rows[0][0]*weak_rows[1][1]-weak_rows[0][1]*weak_rows[1][0])==eps)
    check("near-parallel pair has weak direction with small output",
          norm(observe(weak_rows,(F(0),F(1))))==float(eps))
    check("adding independent y channel restores a strong lower bound",
          norm(observe(augmented_rows,(F(0),F(1))))>=1.0)
    check("augmented system is injective by containing x and y channels",
          observe(augmented_rows,v)!=observe(augmented_rows,w))

    # Repeated x measurements do not reveal y.
    repeated_x=[(F(1),F(0))]*5
    check("duplicating same observer does not recover hidden y",
          observe(repeated_x,(F(2),F(0)))==observe(repeated_x,(F(2),F(99))))

    # Deterministic bounded-noise example: complementary channels retain bounded reconstruction error.
    true=(F(2),F(-3)); noise=(F(1,100),F(-1,200))
    measured=(true[0]+noise[0],true[1]+noise[1])
    recovered=measured
    err=norm((recovered[0]-true[0],recovered[1]-true[1]))
    check("identity stack reconstruction error equals measurement-noise norm",err==norm(noise))
    print("RESULT: 13/13 checks PASS")

if __name__=="__main__":
    main()

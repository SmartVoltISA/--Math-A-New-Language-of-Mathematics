# Ω-ZERO Nonlinear Observer 001

**Status:** finite exact nonlinear-map audit  
**Date:** 2027-01-01  
**Scope:** distinguish zero outputs from indistinguishable states for nonlinear observers.

## 1. Motivation

For a nonlinear observer, matrix rank and linear-kernel criteria do not generally apply. The central question is whether distinct states can produce the same observation.

Let \(P:X\to Y\) be any map. Define the observer-induced equivalence relation
\[
x\sim_P y\iff P(x)=P(y).
\]
The observer is injective on a declared domain \(D\subseteq X\) exactly when
\[
\forall x,y\in D,\quad P(x)=P(y)\Rightarrow x=y.
\]
Equivalently, there are no distinct points in \(D\) with the same output.

The zero preimage remains
\[
Z_P=P^{-1}(\{0_Y\}).
\]
This is distinct from the collision relation: two states can be indistinguishable even when their common output is nonzero.

## 2. Exact examples

### Squared norm
\[
P(x,y)=x^2+y^2.
\]
Then \(P(3,4)=P(-3,-4)=25\), although the states differ. The zero preimage over \(\mathbb R^2\) is only \((0,0)\). Thus nonzero-output collisions do not require a zero output.

### Product map
\[
Q(x,y)=xy.
\]
Its zero preimage is the union of the coordinate axes. It contains many nonzero points and is not a vector subspace: for example, \((0,1)\) and \((1,0)\) map to zero, but their sum \((1,1)\) does not. Therefore a nonlinear zero preimage need not be a linear kernel.

### Adding observations
The pair \(P_1(x,y)=(x^2+y^2)\), \(P_2(x,y)=x+y\) cannot distinguish \((1,2)\) from \((2,1)\). Adding \(P_3(x,y)=x-y\) separates them. More observations help only when they remove actual collisions on the domain of interest.

## 3. General nonlinear recoverability criterion

For arbitrary (not necessarily linear) joint observer
\[
P^*:D\to W,
\]
exact recovery on \(D\) is possible precisely when \(P^*\) is injective on \(D\):
\[
P^*(x)=P^*(y)\Rightarrow x=y,\quad x,y\in D.
\]
Equivalently, every fibre
\[
(P^*)^{-1}(w)\cap D
\]
contains at most one point.

This fibre criterion generalizes the linear trivial-kernel condition. In a linear map, equality of outputs is equivalent to the difference lying in the kernel. For a general nonlinear map, subtracting inputs does not produce a fixed linear kernel.

## 4. Finite exact checks

The runner performs twelve checks:
1. distinct states collide under squared norm;
2. collision occurs at nonzero output;
3. distinct states have equal nonzero squared norm;
4. squared norm has only the origin in its zero preimage over \(\mathbb R^2\);
5. product map has nonzero points in its zero preimage;
6. two nonlinear observables still collide on a swapped pair;
7. adding a third observable separates that pair;
8. augmented map separates five declared states;
9. domain restriction removes the sign collision for the squared coordinate;
10. pairwise injectivity criterion on a finite declared domain;
11. observer-induced indistinguishability is reflexive and symmetric;
12. nonlinear zero preimage need not be a linear subspace.

Run:
`python experiments/omega_zero_nonlinear_observer_001.py`

Recorded local result: **12/12 PASS**, using exact rational arithmetic.

## 5. Decision and limitations

The general nonlinear criterion is injectivity on the declared domain, equivalently singleton fibres. This is a standard mathematical definition/characterization, not a newly discovered theorem. The finite runner verifies representative examples only.

The criterion establishes exact recoverability in a noiseless mathematical model. Stability under noise is a separate question: an injective map can still be practically impossible to invert robustly. Continuity, conditioning, topology and measurement precision must be declared for such claims.

No physical or quantum-mechanical law is established.

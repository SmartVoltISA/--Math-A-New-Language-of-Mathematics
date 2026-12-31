# Ω-Observer v1.0 — Relative-Zero Observation Audit

**Status:** finite deterministic linear-algebra audit  
**Date:** 2027-01-01  
**Scope:** distinguish a zero measurement from a zero source difference.

## 1. Hypothesis

A nonzero difference between two states can produce a zero result under a particular observer. Combining observers restores the difference only when the combined measurement map is injective on the domain of interest.

## 2. Definitions

Let the state space be a vector space (V), let (A,B\in V), and define
\[
\Delta=A-B.
\]
A linear observer is a map (P:V\to W). The observed difference is
\[
z_P=P(\Delta).
\]
A **relative observational zero** occurs when
\[
P(\Delta)=0_W\quad\text{while}\quad\Delta\ne0_V.
\]
For a linear observer, the set of differences invisible to it is its kernel:
\[
\ker(P)=\{v\in V:P(v)=0_W\}.
\]

For observers (P_1,\ldots,P_k), define the joint observer
\[
P^*(v)=(P_1(v),\ldots,P_k(v)).
\]
The original difference is recoverable from the joint measurements on a domain (D\subseteq V) exactly when (P^*\) is injective on (D). In the full finite-dimensional vector space, this is equivalent to a trivial joint kernel:
\[
\bigcap_{i=1}^{k}\ker(P_i)=\{0\}.
\]

## 3. Worked example

\[
A=(3,4),\qquad B=(3,-4),\qquad\Delta=(0,8).
\]
For the X observer (P_x(x,y)=x):
\[
P_x(\Delta)=0.
\]
For the Y observer (P_y(x,y)=y):
\[
P_y(\Delta)=8.
\]
The joint observer gives:
\[
P^*(\Delta)=(0,8),
\]
and its matrix has rank 2, so it is injective on \(\mathbb R^2\).

Two observers are not automatically sufficient. The pair (P_1(x,y)=x), (P_2(x,y)=2x) has rank 1 and cannot recover arbitrary two-dimensional differences. Independent X and Y measurements have rank 2 and can.

## 4. Preregistered finite checks and result

The runner performs eight deterministic checks:
1. source difference is nonzero;
2. X observer returns a relative zero;
3. Y observer detects the difference;
4. joint X/Y observer preserves it;
5. parallel observers remain rank-deficient;
6. independent observers reach full rank;
7. rotating a one-dimensional observer changes its response;
8. the zero-response class equals the X observer's kernel.

Run:
`python experiments/omega_observer_v1_0.py`

Expected result: **8/8 PASS**. These are finite implementation checks of stated linear-algebra properties, not empirical evidence about nature.

## 5. Interpretation

The result supports a precise distinction:
- **absolute/source zero:** \(\Delta=0\);
- **relative/observational zero:** \(P(\Delta)=0\) despite \(\Delta\ne0\).

A zero measurement is therefore observer-relative. It does not establish that the underlying difference is absent.

## 6. Relation to wave functions

There is a limited structural analogy: a state description and a measurement rule are distinct, and different measurement choices can expose different aspects of a state.

This model is **not** a quantum wavefunction. It contains no complex probability amplitudes, Born rule, noncommuting observables, interference, or quantum state-update rule. The analogy is a research prompt, not a physical identification.

## 7. Conclusion and next test

The finite checks establish the kernel/rank criterion for this linear model. The next mathematical step is to extend the observer family to nonlinear maps and restricted domains, then determine which recovery conditions survive. Only after that should we test whether a complex-amplitude model adds explanatory or predictive value beyond ordinary projection geometry.

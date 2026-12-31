# Ω-ZERO General Observer Theorem 001

**Status:** finite exact audit of standard linear-algebra criteria  
**Date:** 2027-01-01  
**Scope:** arbitrary finite numbers of contributions and linear observers.

## 1. Definitions

Let (V) be a finite-dimensional vector space over a field (for the real/complex wave-amplitude setting, typically \(\mathbb R\) or \(\mathbb C\)). Let \(n\) contributions be \(\Psi_j\in V\). Define the summation map
\[
S:V^n\to V,\qquad S(\Psi_1,\ldots,\Psi_n)=\sum_{j=1}^{n}\Psi_j.
\]
The resultant is \(\Psi=S(\Psi_1,\ldots,\Psi_n)\).

For \(k\) linear observers \(P_i:V\to W_i\), define the joint observer
\[
P^*:V\to W_1\oplus\cdots\oplus W_k,\qquad
P^*(v)=(P_1(v),\ldots,P_k(v)).
\]

## 2. General zero sets

**Contribution cancellation:**
\[
Z_{\mathrm{sum}}=\ker S
=\left\{(\Psi_1,\ldots,\Psi_n):\sum_{j=1}^{n}\Psi_j=0_V\right\}.
\]
This set can contain tuples whose every component is nonzero.

**Observer-relative zero:**
\[
Z_{P^*}=\ker P^*
=\bigcap_{i=1}^{k}\ker P_i.
\]
A nonzero state is invisible to all selected observers exactly when it belongs to this joint kernel.

The two sets live in different spaces: \(Z_{\mathrm{sum}}\subseteq V^n\), while \(Z_{P^*}\subseteq V\). They are not the same zero set and should not be conflated.

## 3. Recoverability theorem

For a linear joint observer \(P^*:V\to W\), the following are equivalent:
1. \(P^*\) is injective on all of \(V\);
2. \(\ker P^*=\{0_V\}\);
3. the matrix of \(P^*\) has full column rank (for finite-dimensional coordinate representations).

If only a declared attainable subspace \(U\subseteq V\) matters, the exact condition is
\[
U\cap\ker P^*=\{0_V\}.
\]
Equivalently, the restriction \(P^*|_U\) is injective. Full rank on all of \(V\) is not necessary when the attainable domain is smaller.

For recovering a state from its measurements, injectivity is the criterion. For recovering a difference between two states in a domain \(D\), the corresponding condition is
\[
P^*(x)=P^*(y),\ x,y\in D\implies x=y.
\]
For a linear subspace of admissible differences \(U\), this reduces to \(U\cap\ker P^*=\{0\}\).

## 4. Distinct mechanisms in one system

The resultant can be nonzero while one observer returns zero:
\[
\Psi=\sum_j\Psi_j\ne0,\qquad P_1(\Psi)=0.
\]
A different observer may detect it:
\[
P_2(\Psi)\ne0.
\]
Conversely, full cancellation occurs when \(\sum_j\Psi_j=0\), in which case every linear observer necessarily returns zero. The implication is one-way:
\[
\Psi=0\implies P_i(\Psi)=0,
\]
but \(P_i(\Psi)=0\not\implies\Psi=0\) unless the observer is injective on the relevant domain.

This is the key distinction between a source/resultant zero and an observer-relative zero.

## 5. Finite exact audit

The standard-library runner uses rational/integer arithmetic for twelve deterministic checks:
1. nonzero contributions in the sum-map kernel;
2. a single observer's nontrivial kernel;
3. injective joint observation on the full 2D space;
4. redundant observers;
5. a restricted domain where an observer remains insufficient;
6. a restricted domain where one observer is sufficient;
7. component cancellation without full cancellation;
8. observer-relative zero on a nonzero resultant;
9. joint observation recovering the residual;
10. trivial joint kernel in 3D;
11. observation count versus matrix rank;
12. pairwise injectivity on a declared finite domain.

Run:
`python experiments/omega_zero_general_observer_001.py`

Recorded local result: **12/12 PASS**.

## 6. Ω-ZERO unified typed schema

For any declared map \(F:X\to Y\) with specified zero \(0_Y\):
\[
Z_F=F^{-1}(\{0_Y\}).
\]
This is the common formal schema. It does not erase the distinctions between:
- the summation map \(S:V^n\to V\);
- an observer map \(P^*:V\to W\);
- an amplitude map, intensity map, or other operation with its own domain/codomain.

A zero claim is incomplete until the object, domain, map, codomain zero, reference and scope are declared.

## 7. Limits and decision

The recoverability statements are standard finite-dimensional linear algebra, not a new theorem of mathematics. The runner verifies representative exact cases, not every possible matrix. The general theorem follows from the kernel criterion for injective linear maps.

No quantum-mechanical or physical-law conclusion follows. Nonlinear observers, noisy measurements, infinite-dimensional spaces and quantum measurement postulates require separate treatment.

**Decision:** accept the kernel/rank criterion as the current general linear-observer result within its stated domain. Keep the sum-kernel and observer-kernel as distinct typed zero classes under the shared preimage schema.

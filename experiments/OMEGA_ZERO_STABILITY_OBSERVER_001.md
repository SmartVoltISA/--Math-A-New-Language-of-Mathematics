# Ω-ZERO Stability / Robust Observer 001

**Status:** deterministic finite checks PASS; analytic conclusions are stated separately.
**Runner:** `experiments/omega_zero_stability_observer_001.py`

## Question
Does injectivity guarantee reliable reconstruction when measurements contain noise?

## Definitions
For an observer (P:D\to Y), injectivity means (P(x)=P(y)\Rightarrow x=y). It guarantees uniqueness for exact observations, but not numerical stability.

A sufficient condition for a stable inverse on metric spaces is a lower-Lipschitz bound:
[
d_Y(P(x),P(y))\ge c\,d_X(x,y),\qquad c>0,\quad x,y\in D.
]
In a normed setting, if (y=P(x)+\eta) and exact inversion is available, the reconstruction error is bounded by (\|\eta\|/c). Thus (1/c) bounds noise amplification.

## Cases
1. **Identity (P(x)=x):** globally injective and lower-Lipschitz with (c=1).
2. **Small gain (P(x)=\epsilon x), (\epsilon>0):** injective, but (c=\epsilon); inverse noise amplification is (1/\epsilon).
3. **Cube (P(x)=x^3):** strictly increasing and injective on (\mathbb R), but
   [
   \frac{|x^3-0|}{|x-0|}=x^2\to0\quad(x\to0).
   ]
   No positive global lower-Lipschitz constant exists on an interval containing zero. An output perturbation (\delta) at zero gives input displacement (\delta^{1/3}).
4. **Square (P(x)=x^2):** not injective on (\mathbb R), because (P(-a)=P(a)). It is injective on ([0,\infty)), but its secant ratio from zero is (h\to0), so there is no positive global lower-Lipschitz constant there.

## Reproducible checks
The runner uses exact rational arithmetic for finite comparisons, except one cube-root magnitude comparison using floating point with a wide margin. It checks identity, small-gain noise amplification, cubic injectivity and ratio collapse, square's sign collision and restricted-domain injectivity, and the difference between zero-preimage and nonzero-output collision.

Expected output: **14/14 checks PASS**.

## Ω-ZERO interpretation
Keep three cases separate:
- **Non-identifiability:** distinct states have exactly the same observation.
- **Observer-hidden difference:** a difference is invisible to one observer but may be exposed by another independent observer.
- **Formally recoverable but unstable information:** the observer is injective, yet small measurement errors can cause large reconstruction errors.

The observer audit therefore asks two separate questions:
1. Is (P) injective on the declared domain?
2. Is the inverse stable there, with a quantified bound?

Finite tests verify the listed examples and implementation, not global properties by themselves. The global claims above follow from the analytic properties of the displayed functions.

## Limits
This is a mathematical observer/noise model, not a physical measurement claim. Real systems also need a noise model, finite precision, sampling constraints, calibration, and a specified reconstruction algorithm. The lower-Lipschitz condition is sufficient and useful, but not necessary for every weaker notion of stability.

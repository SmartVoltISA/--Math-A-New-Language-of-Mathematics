# Ω / PLEC — Time, Transition and Possibility: Mathematical Working Note v0.1

**Status:** Research formalization derived from TIME / POSSIBILITY 001–002. Not canonical Ω-Math and not a physical law.

## 1. Separate observable state from internal state

Let the full internal state be \(z_t\), the externally measured observable be \(y_t\), the external input be \(u_t\), and the dwell duration be \(\Delta t\).

\[
y_t=G(z_t).
\]

The observation map \(G\) may be many-to-one. Therefore:

\[
G(z_t)=G(\tilde z_t)
\]

does not imply \(z_t=\tilde z_t\).

If two internal states have the same observable but respond differently to some common future input, the observable is not a sufficient predictive state:

\[
\exists u,\Delta t:\quad
G(F(z_t,u,\Delta t))\neq
G(F(\tilde z_t,u,\Delta t)).
\]

This is the precise mathematical form of hidden-state aliasing tested in TIME 001 and 002.

## 2. State, history and memory

Let the input history be:

\[
\mathcal H_t=(u_0,\Delta t_0,\ldots,u_{t-1},\Delta t_{t-1}).
\]

A deterministic system may be written:

\[
z_{t+1}=F(z_t,u_t,\Delta t_t).
\]

If \(z_t\) is a complete state, then the raw history is not additionally required for prediction:

\[
P(z_{t+1}\mid z_t,u_t,\Delta t_t,\mathcal H_t)
=
P(z_{t+1}\mid z_t,u_t,\Delta t_t).
\]

The history matters because it has shaped \(z_t\). This distinction prevents us from confusing an archive of past events with state variables that encode the functional consequences of those events.

If the transition rules themselves evolve, introduce a rule/relational state \(\theta_t\):

\[
\theta_{t+1}=A(\theta_t,z_t,u_t,\Delta t_t),
\]

\[
z_{t+1}=F(z_t,u_t,\Delta t_t;\theta_t).
\]

This is a candidate location for a PLEC mechanism: not necessarily a separate archive, but an evolving state of relations or transition rules. This remains a hypothesis until a specific \(A\) and \(F\) are preregistered and tested.

## 3. Possibility as a transition image

Given a declared set of admissible inputs \(\mathcal U\) and dwell durations \(\mathcal D\), define the one-step reachable set:

\[
\mathcal P(z_t;\mathcal U,\mathcal D)
=
\left\{
F(z_t,u,\Delta t):
u\in\mathcal U,\ \Delta t\in\mathcal D
\right\}.
\]

This is a mathematical definition of *available next states relative to a model, a state and declared constraints*. It is not a claim that possibility is an independent physical substance.

For an observation \(y_t\), the compatible internal-state set is:

\[
\mathcal Z(y_t)=\{z:G(z)=y_t\}.
\]

The observation-level possible future set is then:

\[
\mathcal P_y(y_t)=
\bigcup_{z\in\mathcal Z(y_t)}
\mathcal P(z;\mathcal U,\mathcal D).
\]

If this union contains different futures for different compatible internal states, the observation alone does not determine the future.

## 4. Time has at least two roles

Distinguish event order \(n\) from physical dwell duration \(\Delta t\).

A rate-independent transition system depends on the ordered sequence of inputs but not on the duration assigned to each input:

\[
F_{\mathrm{RI}}(z,u,\Delta t_1)
=
F_{\mathrm{RI}}(z,u,\Delta t_2)
\]

for the same transition event, within its declared idealization.

A finite-rate system depends on duration. For exponential relaxation toward a target \(q\):

\[
\dot x=\frac{q-x}{\tau},
\qquad
x(t+\Delta t)=q+(x(t)-q)e^{-\Delta t/\tau}.
\]

Thus event order and elapsed duration are not interchangeable. A complete model must declare which notion of time it uses.

## 5. What the two executed tests support

### TIME / POSSIBILITY 001 — rate-independent relay ensemble

- 100 ensembles, 12 hysterons each.
- 500,000 sampled histories.
- Exact reachable-state closure under the declared finite field grid.
- 12,033 same-macrostate internal-state pairs tested.
- All 12,033 pairs had at least one future probe with a different next macro-observable.
- Mean fraction of probe fields producing different next macro-observables: 35.74%.

Interpretation: the scalar macrostate is insufficient; hidden internal configuration shaped by history matters. The complete relay-state vector is sufficient for deterministic prediction.

### TIME / POSSIBILITY 002 — finite-rate hysteron ensemble

- 40 ensembles, 12 hysterons each.
- 40,000 sampled histories.
- 64,504 pairs within the same 0.1-wide macro-observation bin.
- 61,537 pairs (95.36%) had at least one differing future response.
- Mean fraction of future probes with different next macrostate: 95.23%.
- Same initial state and same monotone field path, dwell 0.01 s vs 0.2 s: mean absolute final macrostate difference 11.95 (95% t interval [11.545, 12.356]).
- Ideal rate-independent relay control: zero dwell-time effect for that same path.

Interpretation: coarse observation hides transition-relevant internal state, and finite-rate kinetics introduce a distinct dependence on elapsed duration.

## 6. Evidence boundary

Supported within the declared synthetic models:
- coarse observations can be insufficient to predict future response;
- history can shape hidden internal state;
- elapsed duration can matter in finite-rate dynamics;
- complete internal state can make raw history redundant for deterministic prediction.

Not established:
- a PLEC-specific advantage over conventional state-space models;
- a new physical law;
- possibility as an independent physical entity;
- a universal definition of time;
- spontaneous emergence or self-organization.

## 7. Next falsifiable gate: TIME / POSSIBILITY 003

Compare under equal data, memory and compute budgets:

1. macro-observable-only predictor;
2. complete internal-state predictor;
3. compact relational-state predictor;
4. adaptive transition-rule predictor with controlled threshold/coupling drift.

Primary endpoints:
- held-out next-state prediction error;
- transition-set reconstruction error;
- drift detection delay;
- return-to-prior-regime recovery;
- memory and compute cost.

The relational-state representation and update rule must be fixed before test outcomes are inspected. A PLEC-specific claim requires improvement over both the macro-only and conventional full-state/adaptive controls, not merely improvement over a deliberately incomplete observation.

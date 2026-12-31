# Ω-ZERO Multi-Observer Stability 001

**Status:** deterministic finite checks PASS.
**Runner:** `experiments/omega_zero_multi_observer_stability_001.py`

## Question
Can several individually incomplete or unstable observers form a stable combined observer?

## Model
Let (X=\mathbb R^2). Each scalar linear observer is (P_i(x)=a_i\cdot x). The combined observer is the stacked map:
[
P^*(x)=(P_1(x),\ldots,P_k(x)).
]
For a linear map represented by matrix (A), injectivity is equivalent to full column rank. A stable inverse in Euclidean norms is guaranteed by a positive smallest singular value:
[
\|A(x-y)\|_2\ge \sigma_{\min}(A)\,\|x-y\|_2.
]

## Experiment A — complementary channels
Take (P_x(x,y)=x) and (P_y(x,y)=y). Each channel alone is non-injective on (\mathbb R^2): its kernel contains an entire axis. Stacking them gives
[
P^*(x,y)=(x,y),
]
the identity map. The combined observer is injective and perfectly conditioned: (c=1). Each channel supplies a direction missing from the other.

## Experiment B — nearly redundant channels
Take
[
P_1(x,y)=x,\quad P_2(x,y)=x+\epsilon y,
\quad \epsilon=10^{-4}.
]
The stacked pair is injective because its matrix has determinant (\epsilon\ne0), but it is poorly conditioned: the y-direction is weakly represented. Injectivity is not enough for practical robustness.

Add (P_3(x,y)=y). The augmented stack contains the identity pair ((x,y)), so its output norm is at least the input norm. The lower-Lipschitz constant is therefore at least 1 in the unweighted Euclidean output norm used here.

## Experiment C — repetition versus complementarity
Five copies of (P_x) still cannot distinguish ((2,0)) from ((2,99)). Repeating the same measurement does not remove its nullspace. It may reduce independent random noise under a statistical model, but it does not add a missing measurement direction.

## Results
The runner performs **13/13 finite checks**:
- individual observer null directions;
- exact reconstruction and distance preservation by complementary x/y channels;
- rank/injectivity and weak direction for near-parallel channels;
- stability restored by adding an independent channel;
- failure of repeated identical channels to reveal a hidden coordinate;
- exact equality between reconstruction error and noise norm for the identity stack.

## Ω-ZERO conclusion
For linear observers, the combined invisible subspace is
[
\ker P^*=\bigcap_i\ker P_i.
]
Full state identifiability requires this intersection to be ({0}). Stable recovery additionally requires a positive lower bound on the combined map, equivalently a positive smallest singular value in finite-dimensional Euclidean spaces.

Thus:
- **complementary observers** can remove one another's blind directions;
- **redundant observers** may improve statistical precision but do not necessarily improve identifiability;
- **nearly dependent observers** can be injective yet badly conditioned.

Finite checks verify the implementation and examples. The kernel/rank and singular-value statements are standard linear algebra, not a new theorem or a physical law.

## Limits
This experiment uses exact linear maps and a deterministic noise illustration. It does not model correlated sensors, nonlinear observers, calibration drift, missing data, or stochastic noise distributions. Those require separate assumptions and tests.

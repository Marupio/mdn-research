# Rotations, halves and one-direction readings

[Start with XY](README.md) · [Window proofs and conventions](windows.md) · [Changing the observer](observers.md)

**One grid can have no half-angle while every one-direction reading admits fourteen successive halvings.** The number fourteen is sharp in a particular eight-layer problem. The same calculation gives an optimal inverse for a family of readings.

## Which circle?

We solve $A^2+B^2=1$ with **two** MDNs in the same frame. Pair multiplication is
$$
(A,B)(C,D)=(AC-BD,AD+BC).
$$
This preserves the equation. Write $i=(0,1)$ and $z=A+iB$. Conjugation negates B and gives the inverse of a circle point. The formal $i$ has been adjoined. No original positional axis has been declared imaginary. In fact $-1$ has no square root inside the forward binary ring, since restriction to a single direction would give one modulo 4. For the [different conjugation given by transposition](../symmetric_structure/README.md), the square of the antisymmetric generator is allowed to vary.

**Finite grids.** Even allowing finite backward steps in any radix, only $\{\pm1,\pm i\}$ occur. For $d\ge2$, eliminate the last step and work over the Gaussian integers with the $d$ steps inverted. Before inversion the steps are pairwise nonassociate prime polynomials. A unit after inversion must be a Gaussian unit times integer powers of these steps. Indeed, clearing denominators makes its numerator a divisor of a monomial in those primes. A circle point is such a unit because its conjugate is its inverse. Conjugation fixes every step, so all exponents must be zero. For $d=1$ backward steps instead give rational coordinates with denominators dividing powers of the base. The four-point result holds there in binary by reducing a sum of two squares modulo 4 and cancelling common factors of 2, but fails for example at $(3/5,4/5)$ in decimal. With only forward steps the four-point assertion also holds in one direction for every base.

**Infinite grids.** From here on take binary forward windows, $R=\mathbb Z_2[[x_1,\ldots,x_{d-1}]]$, $\mathfrak m=(2,x_1,\ldots,x_{d-1})$. The [proof for the coordinates](windows.md#write-one-coordinate-freely) gives four branches. Up to multiplication by exactly one of $1,i,-1,-i$, a point has
$$
A=1+2D,\qquad B=2T,\qquad D,T\in\mathfrak m.
$$
Call this branch principal. A complete parameter on it is
$$
z(t)=\left(\frac{1-t^2}{1+t^2},\frac{2t}{1+t^2}\right),
\qquad
t=\frac{T}{1+D}\in\mathfrak m .
$$
All displayed denominators are units. Substitution using $D+D^2=-T^2$ proves the inverse, after cancelling the common factor of 2 in $B/(1+A)$. No inverse of 2 is needed. Finite fractions of this kind with finite zero-origin $t$ already reach every genuine principal prefix, since we can truncate the parameter. The numerator pair and denominator form a finite Pythagorean triple. Dividing by its hypotenuse is where the infinite grid can enter.

## Addition of angles

Direct multiplication gives
$$
z(s)z(t)=z\left(\frac{s+t}{1-st}\right).
$$
This is the classical tangent half-angle law. Compare [Di Martino et al., §4 on planar rotations](https://arxiv.org/pdf/2104.06228). Its additional feature here is the behaviour on full digit layers.

There is even a linear angle coordinate. Define
$$
h(t)=t-t^3/3+t^5/5-\cdots .
$$
All denominators are odd, and successive terms retreat to higher layers. In formal series over the rationals, differentiating in $s$ gives
$$
\frac{\partial}{\partial s}\,h\left(\frac{s+t}{1-st}\right)=\frac{1}{1+s^2}.
$$
The constant at $s=0$ is $h(t)$. This proves the addition identity as a formal series with odd denominators, hence in these windows. The higher terms of $h(t)-t$ increase the order of differences by at least two. Consequently $t\gets H-(h(t)-t)$ converges to a unique parameter for any $H\in\mathfrak m$. This coordinate measures half of the usual formal angle. There is no choice of a real period or a real size for a step.

The entire rotation group is therefore isomorphic to
$$
\mathbb Z/4\mathbb Z\ \times\ (\mathfrak m,+).
$$
This also characterizes the finite-order points, since the additive factor has no torsion. On the principal branch, $h(t)$ is $t$ times a unit. If $t$ begins on layer $k$, the first nonzero B is on layer $k+1$, and $A-1$ starts on layer $2k+1$. The leading patterns are $SP$ and $SP^2$ respectively for leading layer $P$ of $t$. In the $2^j$-th power the first B pattern is $S^{j+1}P$ on layer $k+1+j$, computed over the two-element field. A nonidentity principal point has order $2^{\max(0,n-k-1)}$ when seen to depth $n$. Losing one more layer at each doubling is exact.

## Halving

A principal point is a $2^r$-th power of a circle point if and only if
$$
t\in 2^r\mathfrak m.
$$
Indeed the additive component must be divisible by $2^r$ **in $\mathfrak m$**, and the quarter-turn component of the target is zero. The unit multiplying $t$ in $h(t)$ does not affect membership. In particular a principal square root, when it exists, is unique. For a direct computation of one half, write $t=2v$ with $v\in\mathfrak m$ and iterate $u\gets v(1-u^2)$ from zero. This converges by the same difference-of-squares argument. Conversely $t=2u/(1-u^2)$ is necessary, since changing the sign of a root allows us to take it principal.

In one direction $\mathfrak m=2\mathbb Z_2$. A nonzero parameter admits exactly $v_2(t)-1$ successive halvings, where $v_2$ counts factors of two. In two or more directions a grid can start arbitrarily far out and still fail the very first halving. For example $t=(X_1\cdots X_d)^m$ with $m\ge1$ survives modulo 2 after eliminating $X_d$ since every factor is nonzero in that domain. It vanishes on all proper coordinate faces. Refining directions cannot create a half because retaining one child per original step retracts the refinement. This last statement uses the [registered splitting convention](../dimension_arithmetic/README.md).

## How much do the readings know?

Stay in the plane. A setting $a$ sends X to $a$ copies of the one forward step and Y to $1-a$ copies. In a one-direction binary grid that step equals 2 by carrying. Write $f(a)$ for the reading of **any** grid $G$. The readings preserve the carry, addition and multiplication, and a discarded tail starting on layer $m$ contributes a multiple of $2^m$. Integer settings suffice. The same formulas extend continuously to 2-adic settings, which exhaust all continuous unital readings into the one-direction binary completion. Indeed both steps must map to even elements because their powers tend to zero.

Eliminate Y. Now $G=\sum_{j\ge0}g_j X^j$ with 2-adic coefficients. Set
$$
P_j(X)=\prod_{\ell=0}^{j-1}(X-2\ell),\qquad P_0=1.
$$
These are signed finite grids, with factors $(1-\ell)X-\ell Y$. Each has order $j$ and reduces to $X^j$ modulo 2. There is a unique expansion $G=\sum_{j\ge0}c_j P_j$. To see this, the monic basis change on any finite polynomial is triangular. Replacing a monomial $X^h$ contributes multiples of $2^{h-j}$ to the coefficient of $P_j$ by the recurrence $XP_j=P_{j+1}+2jP_j$. Thus the change converges coefficientwise and respects windows. The inverse has the same bound by expanding each product. In particular $c_j\equiv g_j\bmod 2$.

The readings of $P_j$ are $2^j j!\binom aj$. With $\Delta f(a)=f(a+1)-f(a)$ this yields
$$
\Delta^j f(0)=2^j j!\,c_j.
$$
This is Newton interpolation on the even steps, closely related to [Mahler expansions](https://kconrad.math.uconn.edu/blurbs/gradnumthy/mahlerexpansions.pdf). The factor $2^j j!$ imposes a constraint on which tables can actually come from a grid. For $j=2$ it is the factor 8 in the [three-reading example](README.md#the-experiment-i-like-best).

**Optimal finite recovery.** For an arbitrary grid, its $n$ layers can be reconstructed from readings $0,\ldots,n-1$ each given to
$$
M=n+v_2((n-1)!)
$$
binary places. Both the number of settings and the uniform precision are minimal, even if alternative signed settings are available.

* For $j<n$ recover $c_j$ modulo $2^{n-j}$ using the difference identity. The power of two in its denominator costs $j+v_2(j!)$ bits, and the odd part is invertible. Sum $c_jP_j$ for $j<n$ and sweep. All uncertainty starts on layer $n$ or later.
* If only $m<n$ settings are queried, the product of $X-2a$ over those settings has order $m$ and gives the same exact readings as zero. This also defeats adaptive choices along the all-zero transcript.
* The witness $P_{n-1}$ has a visible layer $n-1$ but **all** its readings vanish modulo $2^{M-1}$, including at negative integer settings. At $a=n-1$ it is nonzero modulo $2^M$.

These are worst-case bounds for recovering a general grid from these particular instruments. They specify the precision of the readings of $G$ itself. If $G=t$ the instruments return the parameter, not a truncated coordinate pair. They do not address different instruments or total bit cost with unequal precisions. [Reconstruction code](shadows.py)

## How wrong can every separate halving test be?

Take a principal parameter $t$ whose first nonzero coefficient **after reduction modulo 2** has degree $k\ge1$. It has no half. But suppose every signed one-direction reading can be halved $r$ times. Then every parameter reading is a multiple of $2^{r+1}$, hence so is its $k$-th difference. Since $c_k$ is odd,
$$
r\le k+v_2(k!)-1 .
$$
Equality occurs for $t=P_k$, or its negative, since the readings are $2^k k!\binom ak$ and setting $k$ attains the minimum valuation. In the plane $k$ is the first layer with an odd number of parameter digits. This upper bound still applies when earlier even layers are nonempty or the parameter has an arbitrary infinite tail.

| $k$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Maximum guaranteed halvings of all the readings | 0 | 2 | 3 | 6 | 7 | 9 | 10 | 14 |

Here $-P_2=XY$. The factorial mechanism is classical, see [Prasad, Rajkumar and Reddy on fixed divisors](https://arxiv.org/abs/1709.08026). The claims here concern what those divisibilities do to a rotation, its digits and the precision necessary to recover it. This is a comparison with related mathematics, not a priority search.

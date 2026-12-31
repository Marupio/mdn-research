# Can splitting a positional direction add a root?

**Finite forward grids.** Splitting a direction preserves the exact set of roots of every nonzero polynomial in one unknown with coefficients in the old grid. A root can acquire a display on many new cells. Its value still comes from the old ring.

**Completed decimal grids.** If the polynomial itself has a coefficient that is an infinite decimal zero divisor, a split can add a root. Fable supplied an example for which we can point to the new direction in the answer. Ordinary integer-coefficient polynomials still obey the finite conclusion when comparing one forward completion to the next.

In a fresh consultation Fable chose $t^2-t$ in radix ten. The [cell-by-cell idempotent calculation and verdict](idempotent_split.md) follow that choice through a one-axis split, the original binary sweep control and decimal completion.

## Fable’s first experiment

> “My choice: t·t = 144, radix 2, refining two directions (X + Y = 2) to three (U + V + Y = 2).”

In ordinary integers, $12^2=144$ and $(-12)^2=144$. Fable picked twelve because the radix stays fixed while the behaviour of its display changes. On two binary axes twelve settles to twelve digits of 1. On three axes its frontier grows indefinitely. The embedding is $X\mapsto U+V$, $Y\mapsto Y$. It keeps every integer fixed, so the polynomial on both sides is $f(T)=T^2-144$. [Carry classification](../carry_geometry/README.md)

Carry the twelve at the origin once on the finer grid. Each pair at the origin puts one unit on **each** forward neighbour, giving $D=6U+6V+6Y$. Try changing the sign of just the $V$ digit, giving $g=6U-6V+6Y$. To compute $f$ on both, carry 144 at the origin out two layers. It first gives 72 at each neighbour, which sends 36 to each of its three children. Independently square each candidate by convolution. A mixed cell receives two ordered products. For instance, the $UV$ entry of $g^2$ is $6(-6)+(-6)6=-72$.

| Cell | 144 after sweeping two layers | $D^2$ | $g^2$ | $g^2-144$ |
|---|---:|---:|---:|---:|
| $U^2$ | 36 | 36 | 36 | 0 |
| $V^2$ | 36 | 36 | 36 | 0 |
| $Y^2$ | 36 | 36 | 36 | 0 |
| $UV$ | 72 | 72 | −72 | −144 |
| $UY$ | 72 | 72 | 72 | 0 |
| $VY$ | 72 | 72 | −72 | −144 |

These are all the cells. The residual of $D$ is empty. The residual of $g$ is $-144V(U+Y)$. Eliminate $V=2-U-Y$ to clear every remaining carry ambiguity. In these independent coordinates the entire residual is
$$
144U^2+288UY+144Y^2-288U-288Y .
$$
The $U^2$ coefficient certifies it is nonzero. Looking only at the $V=0$ face would have returned zero. The signed candidate itself is $-12+12U+12Y$ in these coordinates, so it really is outside the old ring $\mathbb Z[Y]$.

## Why this covers every finite candidate and polynomial

Fix radix $b\ge 2$ and $d\ge 1$ directions. A finite forward display is a polynomial with signed integer coefficients and nonnegative position exponents. Multiplication convolves cells. Each reversible carry is a translated copy of $b-\sum X_i$, and every polynomial multiple of this relation is a finite sum of translated carries with signs. The ring of whole numbers is therefore
$$
A=\mathbb Z[X_1,\ldots,X_{d-1},X]/(X_1+\cdots+X_{d-1}+X-b).
$$

Split the last direction by $X\mapsto U+V$. Every other shift stays fixed. Coefficients of a polynomial $f(T)\in A[T]$ go through precisely this embedding. Eliminate $X=b-\sum_{i<d}X_i$ in the old ring and $V=b-\sum_{i<d}X_i-U$ in the finer ring. We get $A=\mathbb Z[X_1,\ldots,X_{d-1}]$ and the finer ring $B=A[U]$. The embedding identifies the old numbers with exactly the polynomials constant in $U$. This includes one old direction, where $A=\mathbb Z$.

If a finer number $h$ lies outside that image, its highest $U$-row has height $m>0$ and nonzero coefficient $c\in A$. Let $f(T)=a_nT^n+\cdots+a_0$ have positive degree $n$. Only $a_nh^n$ can reach row $mn$ in $f(h)$. Its coefficient $a_nc^n$ survives because $A$ has no zero divisors. A nonzero constant polynomial has no roots either. Conversely, the embedding preserves every old root. Repeating this proof covers any finite succession of splits. For Fable’s equation, factoring $(T-12)(T+12)$ now gives exactly the two ordinary roots on both grids.

The algebraic ingredient is the classical degree formula for polynomials over an integral domain. The MDN ingredient is that the specified carry and the specified embedding actually give $A\subset A[U]$. [Degree formula, Proposition 5.15](https://www.maths.lancs.ac.uk/~calvertk/Math225Notes/S5.SS2.html) · [MDN split and its retraction](../dimension_arithmetic/README.md)

## What the exact checks covered

The first run followed Fable’s order. Raw displays were squared by integer convolution. The checker subtracted 144 at the origin and reduced the whole residual by substituting $V=2-U-Y$.

- All five positive controls gave zero. These were the origin pile, the three stages after sweeping one, two and three layers with each boundary retained, and the completely settled old two-axis display with $X$ replaced by $U+V$. The script verifies all twelve cells of the old display against an independent sweep.
- At the third stage, the settled digits alone are $U^2+V^2+Y^2$. Omitting the outgoing boundary gave a residual with constant coefficient $-128$ and coefficient 4 at $U^4$. The script prints every coefficient.
- The signed candidate gave the five-term residual above. The search then checked all 5,359,375 polynomials supported on $1,U,Y,U^2,UY,Y^2$, with the first three coefficients in $[-12,12]$ and the last three in $[-3,3]$. Only $12$ and $-12$ passed. For every one of the 5,355,000 candidates of positive $U$-height, the highest row of the residual equalled the convolution square of the candidate’s highest row. The proof covers all heights and coefficients.

For **every** finite stage, writing twelve as settled digits $D_k$ plus the full boundary $B_k$ gives $D_k+B_k=12$ by the carry rule. Its polynomial residual is zero. In the forward completion the boundary lies in the $k$th power of the forward-shift ideal and disappears from every fixed window as $k$ increases. Thus the infinite settled display also squares to 144 in that arithmetic.

Under the equal-axis **real** reading, each step has weight $2/3$. The boundary’s weight tends to a positive $L$, so the real sum of the settled digits alone is $12-L\approx 8.48372486062$. Its real square falls below 144. The checker reproduced the finite balance through layer 90 and the tail bounds on $L$ with rational arithmetic. [Carry paper, “The central mass and the permanent digits”](../manuscript/travelling_carry_fronts.tex#L579) · [Definition of the forward completion](../forward_completion/README.md)

## Where a new root does appear

Fable’s challenge was to take radix ten and start with the **completed** one-direction ring. Its numbers are pairs in $\mathbb Z_2\times\mathbb Z_5$ by the Chinese remainder theorem. Refining the old shift $X=10$ into $U+V=10$ embeds these pairs as constants in $\mathbb Z_2[[U]]\times\mathbb Z_5[[U]]$. The old ring already contains the idempotent $E=(1,0)$. Its successive residues modulo $10,100,1000$ are $5,25,625$.

Fix **the same polynomial** $f(T)=ET$ on both sides. Its old roots are all pairs $(0,c)$ with $c\in\mathbb Z_5$. In the finer ring, $h=(1-E)U=(0,U)$ gives $Eh=(0,0)$. It lies outside the old image because its second component has coefficient 1 at $U$. The old zero divisor makes one component of the equation identically zero, freeing the new digit direction in that component.

At the third window, $e_3=625$ gives
$$
e_3(1-e_3)U=-390000U=-39(U+V)^4U.
$$
Every cell on the right is at total degree five, beyond the third window. The program checked the corresponding exact carry certificates for all three residues. At arbitrary depth $k$, the two defining congruences give $10^k\mid e_k(1-e_k)$, sending the residual to at least degree $k+1$. This proves the infinite product vanishes. As a control, $T^2-T$ has exactly four roots on both completed grids. Each of the two domain components independently contributes 0 or 1. The first three two-axis windows also gave exactly four each. [Decimal idempotents and the completed grid rings](../forward_completion/README.md)

For any fixed nonzero ordinary integer polynomial, every prime component still sees a nonzero polynomial. Over a domain $D$, if $h(U)\in D[[U]]$ solves a nonzero $f\in D[T]$, then $a=h(0)$ is a root. Remove the full factor $(T-a)^r$ from $f$. The remaining factor evaluated at $h$ has nonzero constant term. Since $D[[U]]$ is a domain, $h-a=0$. Apply this separately with $D$ the old formal-series domain at each prime dividing $b$. This proves the root-set conclusion for any polynomial that is nonzero in every prime component, including every nonzero ordinary integer polynomial. The coefficient $E$ makes one component identically zero. In such a component the root may vary freely, provided the other components admit roots. Even then the split can never create a *first* root. Setting $U=0$ sends any finer solution back to an old solution.

## What changed in review

Fable’s first verdict on the finite proof was “it holds, and nothing escapes.” He asked to see an explicit report of the top-row check in the log. The check passed on every positive-height candidate. He also proposed the decimal experiment above. After receiving its full results, he wrote, “the three scopes are right, and the positive example stands, with two wording limits.” Those limits concern the prime components on which the polynomial is nonzero and the infinitely many old roots of $ET$. The proof above includes both. I checked the real tail bound separately. Fable did not independently verify its numerical value.

Fable’s follow-up kept one unknown and changed the coefficient ring. My next choice would keep ordinary integer coefficients and try Pythagorean triples. He pointed out that inserting $U$ into Euclid’s formula already gives $(U^2-1,2U,U^2+1)$, so finding such a triple is immediate. That suggests a narrower question. Which primitive triples over the refined ring, up to signs and exchanging the two legs, can Euclid’s parametrisation reach?

## Reproduce

From the checkout root, run the following with Python, NumPy and SymPy.

~~~sh
python3 research/polynomial_roots/check_split.py
~~~

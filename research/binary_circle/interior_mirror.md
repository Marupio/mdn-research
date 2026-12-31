# When can one grid do the work of two?

Press **0110** once from $(1,0)$. Its second coordinate B is $2XY$.
Both coordinates are unchanged by swapping X and Y. We could try to
pack the two grids into one by forming $W=A+JB$, since $J=X-1$ changes
sign when we swap the axes. Does that put us on
[Fable's mirror circle](../mirror_circle/README.md)?

The requirement on that circle is simple. Multiply the grid by its
transpose and the answer must be unity. The first seven layers pass.
Layer 7 fails with **00111100**. Here is why.

$$
WW^\top=(A+JB)(A-JB)=1-(1+J^2)B^2=1-(2-XY)B^2.
$$

With $B=2XY$, the first change in that product is the leading layer
of $8X^2Y^2$. Sending $X^2Y^2$ through three binary carries gives
exactly those four consecutive ones. The full expression is a finite
polynomial, so this prediction did not require generating the whole
point. In the binary forward ring $2-XY$ is nonzero, and there are no
zero divisors. For symmetric A and B the attempted packing is a mirror
turn exactly when $B=0$.

**We can nevertheless match the turns exactly by giving them the same
clock.** For the same 0110 press the corrected grid differs one layer
before the product test notices a problem.

| Grid, X end first | Layers 0 to 5 | Layer 6 | Layer 7 |
|---|:---|:---:|:---:|
| $A+JB$ | 1 00 000 0110 00110 000110 | 0011110 | 00110110 |
| Matched mirror turn | 1 00 000 0110 00110 000110 | 0001010 | 00001010 |

This gives a candidate proof of the **converse** left as a finite check
in [the mirror note](../mirror_circle/README.md#smaller-observations).
It applies to genuine completed binary forward turns. Some finite
grids can pass a product test to their cutoff and have no full extension.

## The clock shared by both circles

Take any symmetric grid H with empty unity cell. Think of H as a
half-angle, so adding two such grids composes their turns. Use

$$
P(H)=(\cos(2H),\sin(2H)),\qquad R(H)=\exp(2JH).
$$

Here P uses H directly. For a walk at rate $\Omega$ and time T one
would first form $H=\Omega T$. This distinction matters since even
for a symmetric time like XY, **the 110 rate itself is directional**.

These series make sense one digit layer at a time. For each $m\ge1$,
$2^m/m!$ has an odd denominator after cancellation and at least one
factor of 2 left on top, since the power of 2 in $m!$ is
$\sum_{k\ge1}\lfloor m/2^k\rfloor <m$. Each additional power of H
advances at least one layer. Standard formal series identities over
the rationals therefore descend to these grids, with odd denominators
inverted by the [window rule](../forward_completion/README.md).
Equivalently use [the Cayley formulas](rotations.md) on the pair side.

On swapping the axes $R(H)$ becomes $R(-H)$, its inverse. On either
side adding H values multiplies the turns. If H first appears on layer
$g\ge1$, both turns first differ from home on layer $g+1$. For R the
linear term $2JH$ has this order since J has unity digit 1, and all
other terms are later. For P the first change is in B with the same
leading pattern. Applying this argument to the difference between
two H values proves that the correspondence preserves **the first
differing layer** for every pair. This is a statement about resolution,
without identifying the two multiplication rules or their rulers.

## Why every mirror turn has such a clock

Start from [Theorem B in the mirror calculation](../mirror_circle/README.md#binary-forward-windows-a-grid-over-its-mirror-image).
It writes every mirror turn uniquely as

$$
\epsilon\frac{1+J\tau}{1-J\tau},\qquad \epsilon\in\{+1,-1\},
$$

where $\tau$ is symmetric and has empty unity. With $L=XY$ form

$$
H=\tau+\frac{(1-L)\tau^3}{3}
       +\frac{(1-L)^2\tau^5}{5}+\cdots.
$$

Every term is symmetric. The denominators are odd, and the powers
of $\tau$ push the tail beyond any prescribed layer. Multiplying by
J gives the odd series $\operatorname{atanh}(J\tau)$. The formal
identity $\exp(2\operatorname{atanh} z)=(1+z)/(1-z)$ proves the
turn is $\epsilon R(H)$. For a direct check of the identity, both
sides have constant term 1 and derivative equal to themselves times
$2/(1-z^2)$. Each coefficient is determined recursively over the
rationals before passing to the grids.

The leading-layer argument makes H unique. The sign is already
distinguishable at layer 1, where $R(H)$ still agrees with unity.
Conversely every symmetric H with empty unity gives such a turn.
On the pair side, [the unique principal half-angle](rotations.md#addition-of-angles)
of a symmetric point is itself symmetric by uniqueness under the
swap. Thus the positive mirror branch and the principal symmetric
two-grid branch agree as groups with their layer cutoffs. Including
the mirror minus sign adds the opposite branch. The two other compass
branches of the two-grid circle are outside this correspondence.

## The first price of treating J like i

For nonzero H write $g=v(H)$ for its first occupied layer and $H_g$
for the pattern there. The difference of the two exponential series
begins with

$$
R(H)-(A+JB)=2(1+J^2)H^2+\text{terms of higher layer}.
$$

Every higher coefficient contains the factor
$(J^2)^a-(-1)^a$, hence $1+J^2$, together with the even numerator of
$2^m/m!$. Since $1+J^2=2-L$ starts on layer 1 with $S=X+Y$, the
first discrepancy is on layer $2g+2$ with pattern $S^2H_g^2$.
That is **exactly the leading pattern of the squared chord of P
from home**. The mirror product defect $(2-L)B^2$ follows one layer
later with $S^3H_g^2$. For 0110, $g=2$ and $H_g=XY$.

There is a direct link back to the 110 walk. Its half-angle rate is
[X times an invertible grid](velocity.md). Its attainable half-angles
are precisely those with empty Y edge. If such a half-angle is
symmetric, its X edge must be empty too. Conversely a symmetric
half-angle with both edges empty is exactly $XY$ times a symmetric
grid. **These are precisely the symmetric clocks reachable by 110**
when any forward-completed time is allowed. A finite time expression
can specify each requested prefix. This claim does not promise a finite
time expression for the entire clock.

[Computational checks and limitations](interior_checks.md) ·
[Back to the single XY step](interior.md)

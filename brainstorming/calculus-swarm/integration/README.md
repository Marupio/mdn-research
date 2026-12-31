# A single cell can look integrable for arbitrarily many extra layers

Ordinary integration asks which input has a given derivative. Here the input
and the target are signed integer grids. One mark at position $(a,b)$ is
$X^aY^b$. Differentiation sends $a$ copies one step back along X and
$-b$ copies one step back along Y. This is $D=\partial_X-\partial_Y$,
so the reversible carry $X+Y=2$ survives differentiation.

Try to obtain one mark at $(6,2)$ by differentiating one at $(7,2)$.
The result is seven at $(6,2)$ and minus two at $(7,1)$. Keep one at
$(6,2)$ and carry the surplus six and minus two. They send **3, 2, −1**
to $(6,3),(7,2),(8,1)$ respectively. Through layer eight the result
is perfect. On layer nine two odd digits survive. **No change of input
can repair both while keeping the previous layers correct.**

To see why, use the carry backwards to rewrite each Y as $2-X$. The
target becomes $4X^6-4X^7+X^8$. Only an $X^8$ input can supply the
$X^7$ coefficient and it supplies multiples of eight. At depth nine
(layers zero through eight), the coefficient −4 is hidden, since
$4X^7=(X+Y)^2X^7$ starts on layer nine. At depth ten the coefficient
must match modulo eight, which is impossible. This test rewrites the
entire grid and assigns no scalar weight to a step.

## Exact rules

*Proved here, pending independent review.* Take $a,b\ge0$, $n=a+b+1$.
For $0\le k\le b$ put $m=n-k$ and $c_k=2^k\binom bk$.
Expanding the target by the same carry gives coefficient
$(-1)^{b-k}c_k$ at $X^{m-1}$.

**Finite grids.** The least positive number of copies with a primitive is
$$M=\operatorname{lcm}_{k=0}^b \frac{n-k}{\gcd(n-k,c_k)}.$$
Rewriting gives a unique integer polynomial in X because the carry is
monic in Y. On these representatives D is ordinary differentiation.
Each input coefficient must therefore supply its own indicated multiple
of $m$, and exact division constructs a primitive when possible.
The $k=0$ term forces $n\mid M$. Only unity among individual forward
cells has a finite primitive for one copy. Allowing finite backward
steps in the input changes nothing. A reduced denominator could only
contain X or Y. At either factor a pole of order $r>0$ differentiates
to one of order $r+1$, impossible for this target. Here reduction is
in the integer polynomial ring with $Y=2-X$.

A symmetric check gives the **odd part** of M exactly. Put
$C=n\binom{n-1}a$. Differentiating
$P=\sum_{j=a+1}^n\binom nj X^j Y^{n-j}$ cancels adjacent terms,
leaving $CX^aY^b$, so $M\mid C$. If $DQ=MX^aY^b$, then $CQ-MP$
is a constant. Reduce it separately modulo the ideals $(X)$ and $(Y)$.
Both quotient rings are copies of the integers. The constant differs
from a multiple of C by zero in the first and by $-M2^n$ in the second.
Thus $C\mid M2^n$, as claimed.

**Forward windows.** Use [the project window theorem](../../../research/forward_completion/README.md).
To read a derivative at depth $h$ take input through depth $h+1$,
since differentiation lowers a layer by one. Equality modulo $(X,Y)^h$
means matching the coefficient of $X^{m-1}$ modulo $2^{h-m+1}$ when
$m\le h$. Write $v_2$ for the count of factors of two. Solving the
coefficient congruence fails first at
$$h_* = \min_{k:\ v_2(c_k)<v_2(n-k)}\left[n+v_2\binom bk\right].$$
Indeed, failure begins when the modulus contains more factors of two
than $c_k$ and $m$ does too. An empty minimum means success forever.
The least multiplier in the completion is $2^{v_2(M)}$ because all
odd factors are invertible in every window, compatibly. For $(6,2)$
the finite factors are 9, 2 and 7, giving 126, while doubling suffices
in the completion.

**Sharp delay.** For $t\ge2$ take $b=2^{t-2}$ and $a=3b$, so
$n=2^t+1$. The leading term poses no binary obstruction. At $k=1$,
$c_1=2^{t-1}$ falls one factor short of $n-1=2^t$. For $k\ge2$,
$v_2(n-k)=v_2(k-1)<k$. Thus exactly $t-2$ extra layers separate first
visibility from first failure, and doubling suffices. This attains the
largest possible delay at that layer. Any delayed failure requires
$k\ge1$ and $k+v_2\binom bk<v_2(n-k)\le\lfloor\log_2(n-1)\rfloor$.

Polynomial integration and congruence solving are classical. The feature
of these two-direction carries is the exact delay between observing one
cell and detecting its obstruction. No priority claim.

## Finite checks

Run `python3 -B brainstorming/calculus-swarm/integration/check.py` from
the repository root. The checker enumerates the complete derivative
images through depth five by adding differentiated binary cells and
sweeping in two dimensions. Their sizes are 2, 4, 32, 256 and 4096.
Every individual target agrees with the predicted failure depth. It also
checks the example's full outgoing boundary, symmetry, odd factors and
telescoping for 2080 cells, and the delay formula for $2\le t\le10$.
The large cases check formulas only.

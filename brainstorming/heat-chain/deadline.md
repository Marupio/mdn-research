# How late can the line fail?

[Start at the two swaps](README.md) · [Switches and finite windows](proof.md)

Try just **four links**, all switches +, and endpoints 0 and 8. We can make every interior equation pass through layer 4. Nobody can make all of them pass through layer 5. Doubling the endpoint to 16 buys two more layers, even though doubling shifts an ordinary integer's first digit only one layer.

Here is the first calculation. The four basic differences are $Y^3,XY^2,X^2Y,X^3$. Their sum is
$$
D=(X+Y)(X^2+Y^2)=8-8X+4X^2.
$$
It agrees with 8 below layer 4. Use these differences and put the entire discrepancy $8-D$ on the last link. The last switch shifts that discrepancy one step farther, so balance passes through layer 4. After dividing D by 4 and discarding multiples of 2 we see $X^2$, which is why that extra layer is the last one. The general argument below proves the obstruction.

**Result for review.** Among all finite lines using these switches and all incompatible nonzero integer gaps with exactly $m$ factors of 2, the latest possible **first failing local balance layer**, counting the origin as layer zero, is
$$
\boxed{m+1+\left\lfloor\frac{(m-1)^2}{4}\right\rfloor}.
$$
For $m=0,1,\ldots,8$ the answers are $1,2,3,5,7,10,13,17,21$. The quantifier allows any number of links and new interior choices for each depth. The family below uses exponentially many links in the span. This is a precision bound, with no claim of cheap physical realization.

## Why there is a deadline

Use the [difference theorem](proof.md). Let $J$ be the earliest layer at which $DQ$ cannot match $T$. Equivalently it is the largest possible order of $T-DQ$. The first failing local balance layer is $J+1$. Multiplying by an odd unit changes no order and permutes the possible multipliers Q, so work with $T=2^m$.

Write $r$ for the span, $d$ for the order of D, and $w$ for the largest exponent for which D is divisible by $2^w$ as a whole grid. If $d>m$, then $J=m$ immediately. If $d\le m$ and $w=d$ then there is a solution. In the remaining case put
$$
F=D/2^w,\qquad a=d-w\ge1,\qquad u=m-w\ge a.
$$
F has order $a$, and some coefficient of its chart polynomial is odd. Let $b$ be the **smallest index** of such a coefficient. Thus $b\ge a$. Write $L(u)$ for the highest achievable order of $2^u-FQ$.

* At $u=a$, to beat order $a$ requires Q to have origin 1. Modulo 2, the first surviving coefficient of $FQ$ is then at index $b$. Thus $L(a)\le b$.
* Suppose $2^u-FQ$ vanishes below layer $n>b$. Modulo 2 the first $n$ coefficients of $FQ$ vanish, so the first $n-b$ coefficients of Q are even. Split $Q=2Q'+E$ where E starts at layer $n-b$ or later, by taking the low chart coefficients. Then $FE$ starts at layer $n-b+a$ or later. Removing this term and cancelling 2 gives agreement between $2^{u-1}$ and $FQ'$ below layer $n-b+a-1$. Thus for $u>a$, $L(u)\le L(u-1)+b-a+1$. This inequality also covers $n\le b$, since $L(u-1)\ge a$ by taking zero.

Induction bounds all feasible depths and proves
$$
J=w+L(u)\ \le\ d-1+(m-d+1)(b-a+1).
$$

For an odd number of links the top chart coefficient of D is $\pm1$ since the heights alternate in parity. Hence $w=0$, $a=d=r=b$, so $J=m$. With an even number that coefficient vanishes by the same alternation. Thus $b\le r-1$ and $b-a+1\le r-1$. In this remaining case $2\le r\le d\le m$. Consequently
$$
J+1\le d+(m-d+1)(r-1)
\le m+1+(m-r+1)(r-2).
$$
The two factors in the last product are nonnegative integers summing to $m-1$, giving the stated bound.

## A line attaining it

For $m\le2$ take a straight walk of span $m+1$ to force $J=m$. For $m\ge3$ choose any $3\le r\le m$ making $r-2$ and $m-r+1$ as equal as possible.

List all binary strings of length $r$ so consecutive strings differ in one bit, using the reflected Gray code. Start with 0 and 1. To add a bit, prepend 0 to the list and then prepend 1 to its reversal and append that second list. Use the count of ones as each successive link height. This visits height $j$ exactly $\binom rj$ times and gives D equal to $2^r$.

At the top insert $2^{r-2}$ additional round trips between $r$ and $r-1$. Each adds $X^r+X^{r-1}Y=2X^{r-1}$. The resulting line has $3\cdot 2^{r-1}$ links and
$$
D=2^{r-1}(2+X^{r-1}).
$$
Here $d=r$, $w=r-1$, $a=1$, $b=r-1$. It cannot divide any nonzero integer in the completed grid. To see exactly how long it can pretend, put $Z=X^{r-1}$, $u=m-r+1$, and use
$$
Q=\sum_{i=0}^{u-1}2^{u-1-i}(-Z)^i,\qquad
2^m-DQ=2^{r-1}(-Z)^u.
$$
The discrepancy starts on layer $r-1+(r-1)u$, attaining the upper bound. As in the four-link example, dumping that exact signed residual on the last link achieves the last passing local test.

The four-link example is a shorter realization at span 3. There $D=4(2V+X^2)$ with $V=1-X$ invertible. Divide the equation by V and use the same geometric sum with $Z=X^2/V$ and an extra factor $1/V$ on Q. Its first failing balance layer is $2m-1$ for every $m\ge3$.

## Every linear one-direction test accepts the constructed example

The circle study used [signed one-direction readings](../../research/binary_circle/rotations.md). A reading sends an X step to $s$ copies of the one-direction binary step, and a Y step to $1-s$ copies, for any integer $s$. The total carry is preserved. This is a separate observation into ordinary binary windows.

For the constructed family the readout of D is
$$
2^r\big(1+2^{r-2}s^{r-1}\big).
$$
The bracket is odd. For $m\ge r$ every such reading therefore has a completed one-direction solution, obtained by dividing the read gap by the read D and multiplying by the read link labels. No common two-direction solution exists. This includes every choice of the integer setting, even if chosen after inspecting the entire chain. The [circle example](../../research/binary_circle/README.md) already exhibits the distinction between individual and joint solvability. Here it coexists with the worst possible finite delay.

## Where the bound breaks

The allowed switches matter. In a reciprocal line with three link conductances $X^L,X^L,1$, the constant-flux condition gives differences $Q,Q,X^LQ$ exactly. The endpoint equation is $(2+X^L)Q=2$. For $L\ge2$ it has no whole solution by the coefficient test. Yet differences $1,1,0$ with exact endpoints already pass below layer $L$. There is no uniform deadline at $m=1$ for unrestricted conductances. Cancelling a common shift in an equation can change which layer exposes a discrepancy.


# What the eight links are testing

[Try the switches](line.html) · [Start with the example](README.md) · [How long a false balance lasts](deadline.md)

At the first switch in the example, the first two differences are $Y^3$ and $XY^2$. Shifting the first by X gives the same grid as shifting the second by Y. That single comparison is the local equation. The question is whether we can satisfy every comparison and still get the specified total difference.

These are proof arguments for review. They apply to the two-axis binary **forward** model. All sites use the same axes.

## What is finite?

A finite entry has integer counts, possibly signed, at finitely many nonnegative positions. A pair at any position can be replaced with one at each of its two forward neighbours. Thus $X+Y=2$. A finite answer means an answer by finite entries, even if a chosen normalization would continue carrying. A proof ruling out finite entries also rules out finite legal displays.

At depth $n$ sweep layers $0,\ldots,n-1$ in increasing total degree. At each cell split the incoming count into $2q+b$ with $b$ either 0 or 1. Send $q$ to both children. The complete finite result consists of those digits **and** all remaining counts including untouched terms outside. A window compares just the digits. Later cells cannot feed them. An infinite solution is a compatible sequence of such windows satisfying the equations at every depth. A finite prefix in isolation need not satisfy the infinite identity.

The [forward calculation](../../research/forward_completion/README.md) lets us keep books with $Y=2-X$. Finite entries give integer polynomials in X. The completed ring $R$ consists of formal series in X whose coefficients are compatible residues modulo all powers of two, written $\mathbb Z_2[[X]]$. This is a change of symbols using the carry relation. No size is attached to either step. In the series chart, coefficient $j<n$ is known modulo $2^{n-j}$ in a depth $n$ window.

* A grid with origin digit 1 has a unique reciprocal. Clear the product error one layer at a time, since a change on the new layer copies straight through there.
* The order of a nonzero grid is its first occupied layer. Orders add under multiplication. At the earliest possible layer the product is the ordinary convolution of two nonzero homogeneous patterns modulo 2. Higher carries leave the layer. The product cannot vanish, since the two formal position symbols on one layer are independent. In particular there is cancellation of nonzero factors.
* Divisibility by 2 in the **whole** ring means all chart coefficients are even. Reducing them modulo 2 gives a formal series over the two-element field. Products of nonzero such series are nonzero, so 2 divides a product only if it divides a factor. These are different tests from the origin test.

## How a string of switches prescribes the differences

There are $N$ links and $N+1$ sites $U_0,\ldots,U_N$. Set $U_0=0$ by subtracting a common grid. Set $U_N=T$. Write $\Delta_i=U_i-U_{i-1}$ for link $i$, numbered from 1. At site $i$ use one of

$$
\begin{aligned}
+:\quad 2U_i&=XU_{i-1}+YU_{i+1} &&\iff X\Delta_i=Y\Delta_{i+1},\\
-:\quad 2U_i&=YU_{i-1}+XU_{i+1} &&\iff Y\Delta_i=X\Delta_{i+1}.
\end{aligned}
$$

Start a list with one height 0. Append the previous height plus one at each + and minus one at each −. Subtract the minimum from all heights. Call the resulting link heights $h_i$, their maximum $r$ and their visit counts $c_j$. Put

$$
M_i=X^{h_i}Y^{r-h_i},\qquad D=\sum_i M_i=\sum_{j=0}^r c_jX^jY^{r-j}.
$$

**Claim.** All balanced differences are exactly $\Delta_i=M_i Q$ for one arbitrary grid $Q$. Thus an endpoint fits precisely if $DQ=T$, and the solution is unique when it exists. This works in both the finite and completed rings.

**Proof.** Pick a link $a$ at height zero. The adjacent identities and cancellation give $Y^{h_i}\Delta_i=X^{h_i}\Delta_a$ by walking from $a$ in either direction. At a highest link this forces $Y^r$ to divide $\Delta_a$. To see why, use Y as the series variable instead. Modulo Y the other step X becomes 2 by the carry identity, which is a nonzero divisor among integer or 2-adic coefficients. Cancel one Y at a time. Write $\Delta_a=Y^r Q$ and cancel again. Conversely these monomials match at every switch. Their sum has a nonzero first layer as shown below. Summing differences recovers every site. This reasoning never assumes a reciprocal for either step.

### Why only one layer of extra testing is needed

For **any** fixed endpoint $T$, the local equations can pass through layer $j$ inclusive precisely when $DQ$ can match $T$ on layers below $j$. This relates two finite tests, with interior values allowed to vary. It does not certify continuation of a prescribed interior.

Indeed the first uncleared layer $k<j$ of the differences must satisfy the adjacent identities on layer $k+1$ modulo 2. The same cancellation proof now works for homogeneous polynomials in two independent letters over the two-element field. The layer is zero if $k<r$. Otherwise it consists of $M_i$ times a shared layer of degree $k-r$. Subtract this exact balanced vector using a finite lift of the shared bits. Repeat through $k=j-1$. This gives a single Q matching all differences below $j$, hence their sum. Conversely take those exact balanced differences and add the entire endpoint discrepancy to the last one. It starts on layer $j$ or later, so its first possible effect on local balance is on layer $j+1$. This proves the one-layer offset, including $j=0$.

## Which ordinary integer gaps work?

Assume $T\ne0$ is an ordinary integer and write $m=v_2(T)$, the number of factors 2 in it. Let $k$ be the minimum number of factors 2 across the positive visit counts. Pull $2^k$ out of D. At least one remaining count is odd on layer $r$, so D has order $d=r+k$. Write $D=\sum_i p_i X^i$ after eliminating Y.

**Whole-grid criterion.** The gap works in the completion exactly when

$$
m\ge d\quad\text{and}\quad 2^d\mid p_i\quad\text{for all }i.
$$

If the conditions hold, $D/2^d$ has order zero and is invertible. Conversely let $w$ be the largest power exponent for which $2^w$ divides D. Then $w\le d$. In $DQ=T$ remove all factors of 2 from each factor. By the product test modulo 2 their exponents sum to $m$. The remaining product is an odd integer, so each factor has origin 1. In particular $d=w$. Zero gap always has the constant solution.

**Finite criterion.** For a nonzero integer gap a finite answer requires D to be constant, by degree of a polynomial product. This happens exactly for

$$
c_j=C\binom rj,\qquad D=C\,2^r=N.
$$

Indeed expand $(X+Y)^r$ for sufficiency. For necessity subtract $D(0)(X+Y)^r/2^r$ where $D(0)$ denotes the chart's constant coefficient $c_0 2^r$. A vanishing chart polynomial from homogeneous counts of degree $r$ has all counts zero. The least index with nonzero count would contribute that count times $2^{r-j}$ to coefficient $j$, a contradiction. Thus the counts must have the asserted form. We also need $N\mid T$ in ordinary integers. For $T=N$, the solution uses $Q=1$.

**A useful length constraint.** Whenever some nonzero integer gap works, $2^d$ divides N. To see this without assigning a numerical value to an axis, sum the chart coefficients of the finite polynomial D. Every monomial $X^j(2-X)^{r-j}$ has coefficient sum one by the binomial formula. The total is N. Divisibility follows. In particular, if any nonzero integer gap works, $T=N$ works in the completion.

**First occurrences.** For a line of at least two links, $r\ge1$. Below eight links the only possible lengths admitting a nonzero integer gap are 2, 4 and 6. At span one the walk alternates and an even length forces equal counts. At span two the only possible length below eight is four. Its two odd-height visits are at 1 and the others must cover both extremes, giving $1,2,1$. Larger spans need at least eight links. Thus below eight, D must equal N whenever a nonzero integer gap works. For gap N this always gives a finite answer. For arbitrary integer gaps the first infinite-only case is already the six-link alternating line with gap 2, since $6Q=2$ has the unique completed solution $1/3$. The one-link line always has D equal to 1.

## The two swaps and the entire infinite display

In the three presets the monomials in order of increasing height are $Y^3,XY^2,X^2Y,X^3$. The first walk has counts $1,3,3,1$ so $D=8$. The next trades one $XY^2$ for $X^3$. It adds

$$
X^3-XY^2=X(X-Y)(X+Y)=4X(X-1).
$$

That changes the leading layer from 1111 to 1010 in increasing X order. A Q with origin 0 loses the layer entirely, and one with origin 1 copies the wrong pattern. The second swap makes precisely the same trade **again**. Two copies carry one layer farther. The total becomes $8(1-X+X^2)$ and the required $Q=(1-X+X^2)^{-1}$ exists. No finite polynomial can supply it. Since the first difference is $Y^3Q$, the first interior site already requires an infinite entry. The finite divisor $1-X+X^2$ cannot divide $Y^3$ in integer polynomials, as division of $(2-X)^3$ leaves $3-6X$.

Here is the complete settled display of Q. Row numbers count Y steps, columns count X steps, both from zero.

| Row | Occupied columns |
|---|---|
| 0 | 0 and every positive odd column |
| 1 | 3 and the triples 6,7,8 then 12,13,14 and so on |
| 2 and every higher row | 3 only |

To check the entire pattern, sum its disjoint digits as
$$
1+\frac X{1-X^2}
+Y\left(X^3+\frac{X^6+X^7+X^8}{1-X^6}\right)
+\frac{X^3Y^2}{1-Y}.
$$
Multiply by $(1-X^2)(1-X^6)(1-Y)$, use $Y=2-X$ and simplify, or verify the cleared identity with [the integer check](extras.py). The result is exactly the reciprocal above. Each displayed geometric series is legitimate because its omitted terms move beyond every fixed layer. At a finite cutoff the tail remains part of the identity. Shift the pattern down three rows to obtain site 1.

## Changing the physical assumption

Keeping both weights equal to 1 and changing only site values to MDNs gives identical consecutive differences, hence $N\Delta=T$. With $T=N$ the original ramp always survives. The switches add a second choice to that substitution.

In a reciprocal conducting line put **one** conductance on each link, used from both ends. Then the flux $K_i\Delta_i$ must be constant. With $a>0$ links of conductance X and $b>0$ of conductance Y, cancellation forces differences $YQ$ and $XQ$ respectively. Now $D=aY+bX=2a+(b-a)X$. Order no longer affects feasibility. For gap $N=a+b$ the integer test gives a solution precisely when $v_2(a)=v_2(b)$, since $2^{1+\min(v_2(a),v_2(b))}$ must divide $b-a$. It is finite precisely when $a=b$. For example 1 and 3 already force $Q=2/(1+X)$, and neither permutation nor reversal can repair it. If all links have the same conductance, it cancels and the ordinary ramp returns.

The directed switches can themselves be realized with reciprocal **monomial** conductances $K_i=X^{r-h_i}Y^{h_i}$. Each basic difference then carries exactly the same flux $X^rY^r$. For a neighbouring pair the common monomial in the two conductances cancels to the required switch. This last equivalence is for exact balance. Cancelling factors which shift digits changes finite test depths.


## If the endpoint is an arbitrary grid

A different experiment fixes the switches and draws each endpoint-gap digit independently with probability one half. At four layers there are ten cells. For the three eight-link presets D starts at layer 3. Only **two of the 1,024 gap windows** can belong to exact solutions for each preset. One is zero and the other is D's visible part. Every later digit of Q is too far out to affect this test.

More generally let $B(n)=n(n+1)/2$ for nonnegative n and zero for negative n. If D starts at layer d, exactly $2^{B(n-d)}$ different n-layer gap windows extend to balanced lines, of $2^{B(n)}$ possibilities. Indeed two multipliers have the same visible product precisely when they agree below layer $n-d$, by additivity of order. Every such product is realized by using the corresponding finite multiplier on the basic differences. This answers extendibility with the **remaining endpoint digits free**. For any fixed switched line with $d>0$, the probability of an entire random endpoint fitting is zero, since the ratios tend to zero. This sampling differs from the [random-switch experiment](chance.md), where the endpoints are fixed.

As a check, [the audit](audit.py) compares all 1,024 four-layer endpoints for each of the 30 words with one to four switches. It enumerates D products by the carry sweep and solves the local equations independently using one extra layer. All 30,720 answers agree.


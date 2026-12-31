# Does a finished MDN have an order of accuracy?

[Try the comparison](one-row.html) · [Same base, one changed diagonal](one-row.md) · [Start with eight counters](README.md) · [Size of the settled grid](size.md) · [Numbers](errors.txt) · [Independent checks](checks.md)

For **one particular heat-flow measurement**, yes. The familiar binary carry gives second order, the checkerboard gives fourth, and a [24-counter rule](front.md) gives sixth. This note defines the comparison, including what was refined. These are proof arguments for review.

## A one-move experiment

Put eight counters in the corner. Use the [checkerboard](checkerboard.html) and let every digit settle. The width and outer spread scores both balance.

Try an even more sensitive score, one that includes the sixth power of distance from the middle. On the checkerboard this score changes by −1,056. The last two cells together contribute −1,648, overwhelming the other six. The sign describes a score, not an ordering of grids.

| Landing | Number of counters | Sixth score each |
|---|---:|---:|
| Layer 1, distance 1 | 2 | 16 |
| Layer 3, distance 1 | 2 | −44 |
| Layer 3, distance 3 | 2 | 324 |
| Layer 5, distance 1 | 2 | −824 |

The striking part is **the loss is always 1,056 per group moved**, no matter where the carry starts. For 64 input counters the move occurs 17 times. Hence the final digits must give $-1056\times17=-17952$. This predicts a measurement of the entire finished grid without predicting which digits fill it. Holding back remainders is included in the calculation.

## What we refine

Keep one rule fixed. Start with $M$ counters at the origin. Normalize fully with ordinary integer quotient and remainder. At a fixed input there is no approximation in that arithmetic.

A cell at $(i,j)$ is on layer $n=i+j$ and has signed sideways label $d=i-j$. To compare experiments at different $M$, lay graph paper over the result. Use sideways spacing $h=M^{-1/3}$ per unit of $d$ and layer spacing $h^2$. Thus the plotted coordinates are $x=hd$ and $t=h^2 n$. At a given layer adjacent available sites are two sideways units apart. Give each counter weight $1/M$, so the sum of all weights is one.

Why these spacings? The [size argument](size.md) puts the occupied grid inside a box of width proportional to $M^{1/3}$ and depth proportional to $M^{2/3}$, with matching lower bounds. Multiplying the input by eight halves $h$ and quarters the layer spacing. This scales the observed positions. It never gives scalar values to the MDN shifts.

## One error measure for every rule

Pick a smooth function $f(x,t)$ that solves the **backward** heat equation $f_t+\tfrac12 f_{xx}=0$. Read its value at each plotted position, once per counter. Compare that average with its value at the origin. A perfectly balanced redistribution for this test leaves the average unchanged. It is a mean-value comparison. We are not comparing a digit field pointwise with a Gaussian.

The first such polynomials are $H_0=1$, $H_1=x$, $H_2=x^2-t$. The rest can be calculated without differentiation using

$$H_{j+1}=xH_j-jtH_{j-1}.$$

The opening table uses $H_6$ at unscaled positions. All four rules below match through $H_3$. For every run take exactly the same three additional tests. With $a(i,j)$ the final digit, define

$$
E(M)=\max_{k\in\{4,6,8\}}
\frac{\left|\sum_{i,j}a(i,j)H_k(h(i-j),h^2(i+j))\right|}{M\,k!}.
$$

All three origin values vanish. The factorials fix a choice of relative units, as in a Taylor expansion. Any three fixed positive weights give the same orders. The maximum avoids cancellation between tests.

| Rule | Error at 262,144 | Error at 2,097,152 | Reduction on halving $h$ | Proposed sharp order |
|---|---:|---:|---:|---:|
| Binary | $1.438\,10^{-5}$ | $3.593\,10^{-6}$ | 4.001× | 2 |
| Seven counters | $7.874\,10^{-10}$ | $4.887\,10^{-11}$ | 16.113× | 4 |
| Checkerboard | $7.372\,10^{-10}$ | $4.639\,10^{-11}$ | 15.891× | 4 |
| 24 counters | $9.915\,10^{-14}$ | $1.557\,10^{-15}$ | 63.694× | 6 |

These last ratios are observations. The bounds below do not require convergence of the ratios. At the reported cube inputs the errors are exact rational numbers before printing, including the very small ones. [Full sequence](errors.txt) · [Integer totals](scaling.txt).

## Why it works

Each shift has layer advance $L$ and sideways displacement $D$. Write $w$ for its multiplicity in one group. A single move changes the **unscaled** $H_k$ sum by
$$
\sum_{s=1}^k \binom{k}{s}H_{k-s}(d,n) C_s,
\qquad C_s=\sum_{\rm shifts} w H_s(D,L).
$$
This follows from the addition rule for the coefficients of $\exp(dz-nz^2/2)$, or from the recurrence. The constant contribution cancels by conservation. This formula both explains why testing every translation matters and makes the first failure especially useful.

Suppose $s$ is the first positive index with $C_s\ne0$. Then the change at degree $s$ is exactly $C_s$, independent of position. Every lower sum is unchanged. The total change is $C_s Q$ after $Q$ individual group moves. This holds at every finite cutoff with all unprocessed counters included. In the full calculation the [size theorem](size.md) gives $Q/M=\Theta(h^{-2})$.

| Rule | First failure $s$ | $C_s$ per group | Sum of layer advances per group |
|---|---:|---:|---:|
| Binary | 4 | −4 | 2 |
| Seven | 6 | −528 | 12 |
| Eight | 6 | −1,056 | 24 |
| 24 | 8 | −369,312 | 120 |

Because $H_s(hd,h^2n)=h^s H_s(d,n)$, the first failed average has magnitude exactly $|C_s|h^s Q/M=\Theta(h^{s-2})$. For any higher fixed polynomial in the test list, the scaled addition rule contributes $O(h^s)$ per group before division by $M$. Indeed the scaled coordinates stay in a fixed compact box, so the factors at the starting position are bounded. Summing proves the matching upper bound. Thus the order of $E$ is sharp. No assumption about the distribution of the digit remainders is made.

There is also a useful check on the choice of measurement. Divide the first failed average by the mean plotted layer time. If $\Lambda=\sum w L$, the signed ratio without the factorial is **exactly** $C_s h^{s-2}/\Lambda$ whenever $Q>0$. The seven and eight rules both give $-44h^4$. They differ in the actual cells occupied and the average time. Measured per unit of time they have identical leading sixth-score loss.

## Beyond three polynomials

For any fixed sufficiently smooth backward heat solution on a neighbourhood of the scaled boxes and the move segments, Taylor expansion at a site gives
$$
f(x+hD,t+h^2L)
=\sum_{j=0}^{s-1}\frac{h^j}{j!}\,\partial_x^j f(x,t)\,H_j(D,L)+O(h^s).
$$
This uses $\partial_t f=-\partial_x^2 f/2$ for every time derivative. Smoothness on the compact region suffices for a uniform remainder. Weighted summation cancels lower terms and gives the same $O(h^{s-2})$ bound on the difference between the finished average and $f(0,0)$. Some individual tests can give zero error exactly.

In particular, any weak subsequential limit of the plotted probability measures reproduces the value at the origin for every such test. Subsequences exist by compact support. Such a limit has planar density at most $(b-1)/2$ almost everywhere. In the $(d,n)$ plane the grid has one point per area two, and the rescaling multiplies areas by $h^3=1/M$. Bound the mass of an open rectangle by counting sites times $(b-1)/M$ and pass to the limit. This gives the stated density bound, possibly loose if the rule only reaches a sublattice.

**Limits of the claim.** These estimates do not prove that different MDNs converge to the same shape, that any one rescaled digit distribution has a unique limit, or that a temperature field has been approximated to sixth order. The heat equation selects the observations. The arithmetic and the group count determine how quickly their errors shrink. See the [comparison with heat balls and sandpiles](checks.md).

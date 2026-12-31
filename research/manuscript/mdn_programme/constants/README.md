# How much work can a final MDN hide?

Suppose somebody hands us the final binary grid but we missed every carry. Can we recover the work? For the two-direction rule the answer is exact.

Put four units at unity. Each use of $2=X+Y$ moves **two** units one layer forward. After settling, the four occupied squares are $(2,0),(0,2),(2,1),(1,2)$. Their layer numbers sum to $2+2+3+3=10$. The work was $10/2=5$ pair exchanges. This counts individual carries even if a program batches them.

**Proposed bound for large piles.** With $M$ initially at unity in the empty nonnegative quadrant, no exterior inflow and no cutoff losses, let $Q$ count pair exchanges until extinction. I obtain

$$
0.221841 < \liminf_{M\to\infty} Q/M^{5/3}
\ \le\ \limsup_{M\to\infty} Q/M^{5/3}<0.511312 .
$$

The former internal estimate from density and packing alone was $0.208$ to $0.645$. The largest finite experiment in the [scaling draft](../../../../output/pdf/directed-chip-firing.pdf) gives about $0.352979$ at $M=256^3$. That experimental value does not establish convergence. The new bounds use finite support estimates from pages 3 and 7 of the draft, independently of its proposed viscosity comparison. If convergence holds they constrain the limiting work constant. The argument below is an AI-developed research proposal awaiting review.

## From individual carries to averages

For a cell $(x,y)$ write $n=x+y$, $d=x-y$. A pair at $(n,d)$ is replaced by one unit each at $(n+1,d-1)$ and $(n+1,d+1)$. At every finite stage include the pending units with their full multiplicities. Each exchange increases the sums of $n$ and $d^2$ by two and preserves the sum of

$$
d^4-6nd^2+3n^2+2n.
$$

This follows by substituting the two child locations. For the four-unit example the final displacements are $2,-2,1,-1$, whose squares also sum to ten. The last polynomial takes values $-16,-16,16,16$. The correction $2n$ is essential on the finite grid.

Set $H=M^{1/3}$, $t=n/H^2$, $z=d/H$ and give every final one mass $1/M$ at $(t,z)$. The resulting probability measure $\mu_M$ has

$$
E_M t=E_M z^2=2Q/H^5.
$$

### The box and the density cap

Here is precisely what is used from the [finite estimates](../../chip_firing/scaling/directed-chip-firing.tex). Let $N$ count receiving layers, $R$ be the maximum firing displacement, $f_n(d)$ count firings, and $P_n(d)$ be the probability that an unbiased unit-step walk is at $d$ after $n$ steps.

* The triangular barrier gives $(R-a)(R-a+1)+2\le M P_{a^2}(a)$ for $1\le a\le R$. Indeed $a^2$ is a maximizing compatible time and $f_n\le \lfloor M/2\rfloor P_n$. Taking $a=\lfloor R/3\rfloor$ and using $a P_{a^2}(a)\to\sqrt{2/(\pi e)}$ gives $\limsup (R+1)/H\le 3(\sqrt{2/(\pi e)}/4)^{1/3}<1.484$. A bounded $R$ along a subsequence would already suffice there. A final digit can be one step beyond the last firing.
* At even $n\ge2$, $N\le n+2f_n(0)$ by the decreasing centre estimate. Take even $n$ nearest $sH^2$ for fixed $s>0$. The central binomial estimate gives $\limsup N/H^2\le s+\sqrt{2/(\pi s)}$. Choose $s=(2\pi)^{-1/3}$ to get $3/(2\pi)^{1/3}<1.626$.

Thus every weak subsequential limit $\mu$ lies in $[0,T]\times[-W,W]$ with $T=1.626$ and $W=1.484$. The measures eventually have common compact support. In any fixed rectangle the grid has layer spacing $H^{-2}$ and lateral spacing $2/H$ on each layer because $n+d$ is even. At most one settled digit fits per site. Dividing the site count by $M=H^3$ gives an upper bound of half the rectangle area plus $o(1)$. Apply the open-set weak convergence inequality to open rectangles and then cover measurable sets to obtain $\mu\le dt\,dz/2$. In particular the boundary carries no mass.

### More constraints than mass and mean

For $k=1,\ldots,6$ put

$$
P_{2k}(t,z)=\sum_{j=0}^k
\frac{(-1)^j(2k)!}{2^j j!(2k-2j)!}t^j z^{2k-2j}.
$$

Here the two-argument $P_{2k}$ denotes a polynomial, distinct from the walk probability above. It satisfies $P_t+P_{zz}/2=0$ by cancellation of adjacent terms. In particular $P_2=z^2-t$ and $P_4=z^4-6tz^2+3t^2$.

One firing changes the sum of polynomial values by

$$
P(t+H^{-2},z+H^{-1})+P(t+H^{-2},z-H^{-1})-2P(t,z)
= H^{-2}(2P_t+P_{zz})+O(H^{-4}).
$$

Spatially odd terms cancel. The remainder is uniform since every fired site and child lies in the bounded box for large $M$. The initial sum vanishes, and $Q\le M(N-1)/2=O(H^5)$. After dividing by $M$ the total error is $O(H^{-2})$. Hence $E_\mu P_{2k}=0$ exactly. This step accounts for the full history of every unit.

## Turning those constraints into rational bounds

Along a converging subsequence let $q=E_\mu t/2$. For $\sigma=\pm1$ use the even polynomial

$$
g=c_0+\sigma t+\sum_{k=1}^6 c_kP_{2k}.
$$

The moments and density cap give

$$
c_0+2\sigma q=E_\mu g\le
\int_0^T\int_0^W\max(0,g(t,z))\,dz\,dt.
$$

Evenness cancels the factor one half. An upper estimate $U$ on this integral gives $q\ge(c_0-U)/2$ for the negative sign and $q\le(U-c_0)/2$ for the positive sign. A numerical search suggested the coefficients. The proof uses only these exact finite decimals.

| coefficient | lower test, $\sigma=-1$ | upper test, $\sigma=1$ |
|---|---:|---:|
| $c_0$ | 0.74059 | −0.69792 |
| $c_1$ | −0.55682 | 0.48149 |
| $c_2$ | −0.6348 | −0.27288 |
| $c_3$ | −0.36313 | −0.047975 |
| $c_4$ | −0.079494 | 0.0091839 |
| $c_5$ | −0.00644216 | 0.0012542 |
| $c_6$ | −0.000155313 | 0.000034656 |

### Certifying the integral

Divide the positive half-box into $128^2$ equal rectangles. In the unit coordinates of each rectangle expand $g$ in products of Bernstein polynomials of degrees 12 in space and 6 in time. The basis of degree $p$ consists of $\binom{p}{i}x^i(1-x)^{p-i}$. Its functions are nonnegative, sum to one and each integrates to $1/(p+1)$. Consequently $\max(0,g)$ is bounded above by the same expansion with every negative coefficient replaced by zero. Multiply the mean of the clipped coefficients by the rectangle area. Summing gives an upper bound, including on boxes crossed by a zero curve. There is no quadrature error to estimate.

[certificate.py](certificate.py) uses $x^r=\sum_i \binom{i}{r}B_i^p(x)/\binom{p}{r}$ and midpoint subdivision, keeping integers with a common denominator. On boxes with coefficients all of one sign the integral is already exact. [check.py](check.py) instead builds the polynomials by the heat equation and computes every rectangle directly. For a monomial of degree $r$, coefficient $i$ on $[a,b]$ is the average product of $r$ entries drawn without replacement from $p-i$ copies of $a$ and $i$ copies of $b$. This follows by expanding the product of $r$ linear interpolants and elevating to degree $p$. Both implementations use the same chosen test coefficients and box dimensions.

| Intervals on each axis | Lower bound rounded down | Upper bound rounded up |
|---:|---:|---:|
| 8 | 0.220758 | 0.512092 |
| 32 | 0.221777 | 0.511365 |
| 128 | 0.221841 | 0.511312 |

The last outward roundings are strict. Apply the result to subsequences attaining the lower and upper limits. Both implementations agree as rational numbers before rounding. This checks the arithmetic of the certificate. The support and moment arguments still require review.

Run from this directory with Python 3.9 or later, standard library only.

~~~sh
python3 -B certificate.py
python3 -B check.py
~~~

**Where to push next.** The tests above allow any bounded digit density satisfying six moment constraints. They ignore whether a particular density is attainable by rounded carries. A sharper result could restrict the early-time support using the binomial bound and the triangular barrier up to each time, before raising the polynomial degree. This note does not determine the exact work, width or duration constants.

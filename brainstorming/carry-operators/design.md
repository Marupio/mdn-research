# Two ways to judge a replacement for six binary layers

[Start with the counters](README.md) · [Arithmetic and boundaries](arithmetic.md) · [Checks](checks.md)

The two rows on layer 6 have identical binary digits there, yet only one gets the fourth heat moment right. This note asks how far each success can go. All proof arguments here await review. A finite witness for each of the four minima is given directly or by an exact algorithm.

## Specify the comparison first

Choose a jump $k\ge1$. Consume $B=2^k$ counters at a cell. Send $w_j$ counters to the shift $X^{k-j}Y^j$ for $0\le j\le k$. Require nonnegative integers, reflection symmetry, and total $B$. The signed displacement of that shift is $D=k-2j$. Write $E f(D)$ for the finite weighted sum divided by $B$. The binary batch has $w_j=\binom{k}{j}$.

Consider the heat equation $u_t=\tfrac12 u_{xx}$ on a line, with unit impulse at zero. Integration by parts twice gives $M'_a=\binom a2 M_{a-2}$ for its spatial moments, since the Gaussian and its derivatives decay at both ends. Thus the target at time $k$ is

$$E D^{2a}=(2a-1)!!\,k^a,\qquad E D^{2a+1}=0.$$

Here the double factorial multiplies the odd integers from 1 to $2a-1$, with empty product 1. This unit choice gives the same mean square per layer as ordinary binary carrying. For a sum of $k$ independent fair steps of size one, the second moment is $k$ and the fourth is $k+6\binom{k}{2}=3k^2-2k$. Counting all paths encodes the raw binary batch. No random sampling of MDNs is involved.

### Why this controls mixed layers

For a single counter at displacement $d$ on layer $n$, define the polynomials $H_a$ by collecting the coefficients of a bookkeeping letter $z$ in

$$\sum_{a\ge0}H_a(d,n)\frac{z^a}{a!}
 =\exp(dz-nz^2/2).$$

The first few are $1,d,d^2-n,d^3-3nd,d^4-6nd^2+3n^2$. Each solves the backward heat equation $H_n+\tfrac12 H_{dd}=0$, with subscripts here denoting derivatives. A shift of a counter multiplies the bookkeeping series by $\exp(Dz-kz^2/2)$. The weighted average multiplier equals 1 through degree $m$ precisely when the moments match through $m$, by multiplying back by $\exp(kz^2/2)$. This proves necessity at the origin and sufficiency at **every** translated cell.

Sum $H_a$ with signed multiplicity over an entire finite entry. Each allowed carry preserves this sum for $a\le m$, in either direction. In particular the sum descends to finite arithmetic as an additive measurement. Include all input outside the window and all outgoing carries. There is no presumption the sum extends to an infinite grid.

For the binary pair the multiplier is $\exp(-z^2/2)\cosh z=1-z^4/12+\cdots$. The change in the fourth sum is $2(4!)(-1/12)=-4$ per pair. Thus the discrepancy equals $-4$ times the sum of the **signed** quotients during a sweep. The 64-counter binary batch makes 32 pair moves per layer on six layers, losing 768. The correction in the opening example has precisely this fourth sum.

### Where numerical accuracy makes sense

On smooth test functions consider the averaging step $f(x)\mapsto E f(x+hD)$ and physical time step $kh^2$. Hold $k$ fixed. If the moments match through $2r+1$, Taylor expansion through that degree with bounded derivative of order $2r+2$ gives one-step error $O(h^{2r+2})$ against the heat kernel, whose moments are finite. Both averages contract the uniform norm by positivity. A telescoping sum at a fixed final time on the time grid gives $O(h^{2r})$ error on such functions. Derivatives of the heat average have the same uniform bounds. A mismatch at degree $2r+2$ gives a nonzero leading local term on a suitable test function.

This is a weak approximation of heat flow by *repeated full redistributions*. An MDN sweep holds remainders back. Its exact consequence is the polynomial conservation law above. There is no general heat error estimate here for normalized digits. For the digits themselves we use first disagreement below.

## Smallest jumps

**Claim.** Within the stated design class the possible jumps are exactly as follows. Strict positivity and endpoint counts equal to 1 are attainable in every listed case.

| Highest required even power | Allowed jumps | Smallest packet |
|---|---|---|
| 2 | all positive integers | 2 |
| 4 | multiples of 3 starting at 6 | 64 |
| 6 | multiples of 45 | $2^{45}$ |
| 8 | multiples of 315 | $2^{315}$ |
| 10 | multiples of 1,575 | $2^{1575}$ |

**Necessity.** All reductions below can be done on the unnormalized sums. The packet size is invertible modulo every odd modulus used.

* $D^4-D^2$ is always divisible by 3. Thus $3k^2-k$ is, so $3\mid k$. At $k=3$, $D^4\le9D^2$ would have to be equality on the support. That would force all counts to $|D|=3$ since zero is unavailable, contrary to the second moment.
* $D^6-D^2$ is divisible by 5, forcing $5\mid k$. Also $D^2(D^2-1)(D^2-4)$ is divisible by 9. Either $3\mid D$ or both bracketed factors are divisible by 3. Hence $9\mid 15k^3-15k^2+4k$, forcing $9\mid k$ since $3\mid k$.
* $D^8-D^2$ is divisible by 7, and $7\mid105$, forcing $7\mid k$.
* $D^2(D^2-1)^2(D^2-4)^2$ is divisible by 25, by the squares modulo 5. Its term of lowest degree is $16D^2$. The other moments are already multiples of 25 since $5\mid k$. Hence $25\mid k$.

**Sufficiency.** For the fourth target use the rows below. At jump 6 the most general symmetric row has entries $a,b,c,e,c,b,a$. The moment equations force $b=14-6a$, $c=15a-8$, $e=52-20a$, so $a=1$ or $2$. Only the first has unit endpoints.

| Jump | Counts, starting at the X end |
|---|---|
| 6 | 1, 8, 7, 32, 7, 8, 1 |
| 9 | 1, 9, 48, 48, 150, 150, 48, 48, 9, 1 |

For jump 45 take the binomial row and add $2^{37}$ times the following changes **at each sign**. All unlisted changes vanish.

| Absolute displacement | 1 | 3 | 5 | 7 | 9 | 15 |
|---|---:|---:|---:|---:|---:|---:|
| Change in units of $2^{37}$ | −3 | −12 | 24 | −3 | −7 | 1 |

Direct summation gives moments $1,45,6075,1366875$ in even degrees zero through six. The counts remain positive. For 315 and 1,575 the finite certificates are [design.py](design.py), using the exact interpolation recipe below with $(k,r,s)=(315,4,16),(1575,5,40)$. [audit.py](audit.py) checks every resulting count and tests heat polynomials by a different recurrence at three starting cells. These two existence steps use finite computation.

Multiply two rows by convolution. Counts stay positive, endpoint counts multiply, jumps add and packet sizes multiply. The two averaged bookkeeping multipliers multiply, so every shared moment condition survives. Every multiple of 3 from 6 on is a sum of sixes and nines. Repetition gives the other rows of the table.

**Dependence on the packet.** With 12 counters at jump 4 the row $1,2,6,2,1$ already matches the second and fourth targets. The threshold at six comes from keeping the binary packet size. It is no universal lower bound on heat stencils.

## How late can an arithmetic change be hidden?

Compare the proposed raw row with the binomial row in **binary** arithmetic. Both lie on layer $k$. Let $v$ be the largest integer such that every difference is divisible by $2^v$, assuming at least one difference. Then

$$\text{first differing layer}=k+v.$$

Indeed, the signed difference sweeps forward $v$ times without leaving a bit. On the next layer its pattern modulo two is the divided difference multiplied by $(X+Y)^v$ modulo two. The extreme nonzero term of a product of nonzero patterns survives, so the pattern cannot vanish. Uniqueness of windows identifies the first differing layer even when we normalize each side separately.

For a symmetric correction write $\Delta_d$ for the change at one positive displacement $d$. The full fourth sum must increase by $2k\,2^k$. Because total and second sums stay fixed, we may replace $d^4$ by a more revealing polynomial.

* Even $k$. Use $d^2(d^2-4)$, divisible by 192 for even $d$. To see it put $d=2u$ and use $12\mid u^2(u-1)(u+1)$. The centre contributes zero.
* Odd $k$. Use $(d^2-1)(d^2-9)$, divisible by 384 since at $d=2u+1$ it is $16(u-1)u(u+1)(u+2)$.

Both signs contribute equally. Dividing by two now gives $192\cdot2^v\mid k2^k$ or $384\cdot2^v\mid k2^k$, respectively. Thus $v\le k+v_2(k)-6$ in the even case and $v\le k-7$ in the odd case. Here $v_2$ counts factors of two.

The 6, 9 and explicit 45 rows attain these bounds with $v=1,2,37$. For jump 45 the row first differs on layer **82** even though it already differs as a raw grid on layer 45. The test uses finite windows and says nothing about a small scalar error. The other symmetric jump-6 row differs immediately on layer 6.

## Constructing a row to any fixed order

**Claim, proof for review.** Fix $r$. For all sufficiently large jumps, an integer interpolation test is both necessary and sufficient for a positive symmetric row matching through $2r$, even with endpoints 1. Infinitely many jumps pass. This establishes existence without an efficient bound on the first jump.

Work on one half of a symmetric row. Keep the positive displacements and half the centre count if present, an integer by symmetry and even total. Write $V(d)=(1,d^2,\ldots,d^{2r})^T$ and let $T$ be the target moment column times $2^{k-1}$. Set $p=k\bmod 2$. Form the square matrix $A$ with columns $V(p+2j)$ for $j=0,\dots,r$. The nodes have distinct squares, so interpolation is unique.

1. **Integer test.** Require $A^{-1}T$ integral. In fact $A^{-1}V(p+2u)$ is integral at every integer $u$. Each component is a polynomial in $u$ of degree at most $2r$, taking values 0 or 1 at $u=0,\dots,r$ and their reflections $-u-p$. These cover at least $2r+1$ consecutive integers. Vanishing differences of order $2r+1$ extend integrality in both directions. Hence every permitted integer half-row must pass. To obtain infinitely many passing jumps, use even $k$ divisible by the absolute determinant of the **even** matrix. All target entries beyond the first are divisible by that determinant, and the first coordinate vector is itself the column $V(0)$.
2. **Spread the correction.** Start with the binomial half-row. Solve for additions at $d=p+sj$, $j=0,\dots,r$, where $s$ is an even integer asymptotic to $\sqrt{k}$. Solve the linear system with columns $V(d)$ and right side $T$ minus the current moment sums. Round each addition to a nearest integer. For the finite certificates the specified steps are exact, with ties to even.
3. **Repair rounding.** Recompute the residual. Solve once more on the small nodes of $A$. This time the corrections are integers by step 1. Add them exactly. For finite examples check positivity explicitly. [The code](design.py) uses coefficients of the interpolation polynomials $\prod_{y\ne x}(z-y^2)/(x^2-y^2)$ to solve for the weight at $x$.

**Why positivity eventually holds.** Divide moment equation $a$ by $2^{k-1}k^a$. The binomial moments then miss the targets by $O_r(1/k)$. In the expansion of a sum of fair signs to power $2a$, only even multiplicities survive. The pairings give $(2a-1)!!\,k(k-1)\cdots(k-a+1)$, and terms using fewer distinct indices have degree at most $a-1$ in $k$. The wide matrix after scaling its rows by $k^{-a}$ tends to the invertible matrix on squared nodes $0^2,1^2,\ldots,r^2$. The first additions are therefore $O_r(2^k/k)$ counts. Rounding leaves residuals at most $O_r(k^r)$ in raw counts and moments. The small matrix depends only on parity and $r$, so its repairs are also $O_r(k^r)$.

Meanwhile each chosen binomial count is at least $c_r 2^k/\sqrt{k}$ for some $c_r>0$ and large $k$, by Stirling's formula within a fixed multiple of $\sqrt{k}$ of the middle. This dominates both corrections, including where nodes coincide. All other cells retain their positive counts, including the endpoints for large $k$. This finishes the argument.

The construction is meant to answer an existence question. The large packets are a serious drawback for ordinary digit arithmetic. Optimizing the first binary disagreement for general $k,r$ and finding efficient rules with multiple destination layers remain open here.

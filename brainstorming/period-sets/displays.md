# Two X tenths and eight Y tenths

In this experiment one letter is a **whole limiting canonical array**. A second, equivalent experiment uses only 45 digits of each actual finite product. The letters are read in order of the positive common term count $n$. No cells are traversed as time advances. The GUI depth is $n-1$. A window length $N$ counts letters, and $p$ is a shift between letters.

For intuition shrink the cycle to eight labels $0,\ldots,7$. Identify 0 with 4 and 2 with 6, leaving the odd labels alone. At window length five a shift of four compares one pair. It passes on even starts and fails on odd starts. At length six it compares two pairs and always hits an odd start. This is exactly the mechanism for the large cycle.

## Result

Write $T=250\,000\,000$, $S=T/2$. The existing [collision proof](../../research/general_products/PHASE_COLLISIONS.md) gives equality at shift $p$ precisely if $T\mid p$, or $p\equiv S\bmod T$ and the initial term count is even. The latter condition cannot hold on two consecutive positions. Therefore every period set at length $N$ consists of the positive multiples of $T$ below $N$, plus **only** the optional shift $N-1$ when $N-1\equiv S\bmod T$ and the starting count is even. Both parities occur. Hence Ellipsis's deduction is correct:
$$f(N)=1+\mathbf 1_{\{N\equiv125\,000\,001\bmod250\,000\,000\}},\qquad N\ge1.$$
The word has $T/2+T/4=187\,500\,000$ letters in its alphabet. If one uses distinct residue labels as letters, the answer would be identically one. If one uses complete finite carry classes, distinct counts never agree and the sole period set is empty.

## A finite reading and an independent certificate

Use term-count subscripts as in [the manuscript](../../research/manuscript/mdn_carry_dynamics.tex). The two entries are
$$L_n=X^{-1}\sum_{i=0}^{n-1}(-Y/X)^i,\qquad R_n=Y^{-1}\sum_{i=0}^{n-1}(-X/Y)^i.$$
These are formal shifts of digits. A carry subtracts ten at one site and adds one at each forward neighbour. With $E=(-Y/X)^n$ the complete finite product $G_n=L_n^2R_n^8$ satisfies $10^{10}G_n=(1-E)^2(1-E^{-1})^8$. The highest power of the formal ratio $-Y/X$ is $2n$ with nonzero coefficient, so these certificates differ. The ratio is transcendental in the finite carry algebra, as seen by eliminating $Y$ via $Y=10-X$ in the rational function field. No value is assigned to either shift.

For a finite input, read just
$$\boxed{(x,y)=(k-2,-k-8+j),\qquad 0\le j\le8,\quad j-8\le k\le0.}$$
This is the whole ancestry triangle through eight steps ending at $(-2,0)$. Use digits $-4,\ldots,5$, i.e. carry $h(v)=\lfloor(v+4)/10\rfloor$ at incoming coefficient $v$ and leave $v-10h(v)$. Zero cells count. The raw layer $j=0$ is the only occupied layer before carrying.

At every $-8\le k\le0$ the raw coefficient is $(-1)^k I(n,k)$ with
$$I(n,k)=\binom{2n+k+7}{9}-10\binom{n+k+7}{9}.$$
Indeed reverse the two X indices in the unsigned convolution and take coefficient $2n+k-2$ in $(1+z+\cdots+z^{n-1})^{10}$. In expanding $(1-z^n)^{10}/(1-z)^{10}$ all terms beyond the first two vanish. The displayed binomial tops are nonnegative even at $n=1$ on this triangle, so the polynomial is valid **from the first input**. At general fixed $k$ it holds eventually with an extra $n$-independent term $45\binom{k+7}{9}$ for $k\ge2$. That term cancels in comparisons.

Put $D(k)=I(n+p,k)-I(n,k)$. The incoming difference at layer $j$, conditional on agreement at lower ancestors, is
$$(-1)^k\nabla^j D(k)/10^j,\qquad \nabla D(k)=D(k)-D(k-1).$$
This follows by adding the outgoing carries from indices $k$ and $k-1$. Thus agreement of the 45 readings is exactly divisibility by $10^{j+1}$ of $\nabla^j D(k)$ there. At layer $j$ this polynomial in $k$ has degree at most $8-j$. Its $9-j$ consecutive tests suffice at **all** integer $k$ by the binomial finite-difference expansion with integer coefficients. At layer 9 the comparison vanishes. Every fixed cell has finite ancestry, so the same divisibilities are necessary and sufficient for agreement of the limiting arrays once their labels are defined. The triangle is therefore faithful, with no minimality claim.

Here are compact certificates for the cycle, checked independently in [check.py](check.py).

1. The eighth difference equals $-8p$, forcing $S\mid p$.
2. At shifts $T$ for all $n$ and $S$ for even $n$, compute each backward difference by differencing the raw row. Test the indicated layer indices for $n=1,\ldots,9-j$ or $n=2,4,\ldots,2(9-j)$ respectively. This rectangular calculation uses $\sum_{i=1}^9 i^2=285$ tests per shift. The comparison polynomial has degree at most $8-j$ separately in the count parameter and in $k$. Newton expansion in both variables extends these divisibilities to all integers, using $n=2u$ for the even case. In particular $T$ gives existence of each cellwise limit along a residue by eventual equality of successive samples.
3. At $j=6,k=0,p=S$ the backward difference is
$$\frac S3(4-3n^2-3Sn-S^2).$$
For odd $n$ this has exactly six factors of 2, below the required seven. This identity also follows by interpolation at three counts since the degree in $n$ is at most two.

This proves the equality rule, including shifts beyond a cycle, and the precise finite scope. The [general product proof](../../research/general_products/PROOFS.md) supplies the framework. The same ancestry argument works for any mixed counts $a,c$ by taking the bottom row $1-c\le k\le a-1$ and removing the leftmost index per layer through layer $a+c-2$. Its $a+c-1$ bottom indices give nonnegative binomial tops and no cutoff-independent extra term for every $n\ge1$. This observation does not impose the collision rule of $(2,8)$ on other products. Independent cutoffs or a different display convention require separate analysis.

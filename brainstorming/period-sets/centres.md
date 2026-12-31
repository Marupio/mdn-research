# What does one digit say when we lengthen every input?

A letter here is the digit **at one particular position in a newly computed finite grid**. For three axes that position is $(-1,-1,-1)$. Advance the term count $n$ from 1 to 2 on every axis. The empty choice contributes 1. Each of the three pairs can exchange one step, giving another 3. The two directed triangles have three minus signs each, giving $-2$. The raw centre is $1+3-2=2$. The square prediction would have given 4. This is the first error.

The sequence begins $1,2,9,2,5,6$ in residues 0 to 9. Changing to signed digits $-4,\ldots,5$ is a bijective relabelling and preserves all tests. The 2 at $n=4$ comes from $-8$. The finite grids remain different objects when their centre letters happen to match.

## Recovering the earlier digit formula

The calculation through the two small tables is **previous project work**, rederived here from [centre.md](../astra-6-3/centre.md). [laguerre.md](../astra-6-3/laguerre.md) gives another reading. The new question concerns period sets of the resulting word.

Let $X_i$ denote a positional shift, $S=\sum_i X_i$, $u_i=-\sum_{j\ne i}X_j/X_i$. One decimal carry at a cell removes 10 and sends one to each forward neighbour. We take one finite factor per axis
$$H_i(n)=X_i^{-1}\sum_{a=0}^{n-1} u_i^a,\quad SH_i(n)=1-u_i^n.$$
The endpoint is retained. Multiply by finite convolution. The whole raw product is on total-degree layer $-d$ for $d$ axes. Nothing enters from below, so the canonical digit at $(-1,\ldots,-1)$ is its coefficient $C_d(n)$ modulo ten. We need only this first layer, with no assumption about termination at arbitrarily high dimension. No scalar value has been assigned to a shift.

After the initial backward steps, let $A(\mathbf a)$ count signed returns with $a_i$ letters sent from each axis to other axes. The number received at each axis must equal its number sent. Every letter has sign $-1$. Then $C_d(n)=\sum_{0\le a_i<n}A(\mathbf a)$ and $W_d(m)=A(m,\ldots,m)$. To count by lengths set
$$D(\mathbf z)=\prod_i(1-z_i)\left(1+\sum_i z_i/(1-z_i)\right).$$
The series for $A$ is $1/D$. Indeed, forbid self-addressed letters by inclusion-exclusion. Leaving $t_i$ slots free in block $i$ gives $\prod_i\binom{a_i}{t_i}$ choices and the multinomial count of arrangements with multiplicities $t_i$. The combined sign is $(-1)^{\sum t_i}$. Summing over the $a_i$ uses $\sum_{a\ge t}\binom at z^a=z^t/(1-z)^{t+1}$. Grouping by total free slots gives a geometric series and the displayed denominator.

Modulo a prime $p$, $1/D=D^{p-1}/D(\mathbf z^p)$. The numerator has individual degrees below $p$, so $A(p\mathbf a+\mathbf r)=A(\mathbf a)A(\mathbf r)$ modulo $p$ for digit vectors $\mathbf r$. In the box $n=pm+r$, split each coordinate into full low-digit sides of length $p$ and the final side of length $r$. Summing one full side in $D^{p-1}$ sets that variable to 1, leaving $\prod_{j\ne i}(1-z_j)^{p-1}$ with all coefficients 1 modulo $p$. Two full sides therefore give zero. The blocks with exactly one full side have low sum $r^{d-1}$. Their high weights sum to $1-W_d(m)$ by taking coefficient $(m,\ldots,m)$ in
$$(1+\sum_i z_i/(1-z_i))/D=1/\prod_i(1-z_i).$$
The all-partial corner gives $W_d(m) C_d(r)$. Thus for $d\ge2$,
$$C_d(pm+r)\equiv r^{d-1}+(C_d(r)-r^{d-1})W_d(m)\pmod p.$$
Take $C_d(0)=0$. For $p=2$ this is just parity of $n$. For $p=5$, $W_d$ is the product of the entries $w_r$ at the base-five digits of $m$. The needed small counts are

| $d$ | $C_d(0),\ldots,C_d(4)$ exact | $w_0,\ldots,w_4$ mod 5 | corrections $C_d(r)-r^{d-1}$ mod 5 |
|---|---|---|---|
| 3 | 0,1,2,9,−8 | 1,3,0,4,1 | 0,0,3,0,1 |
| 4 | 0,1,8,117,4672 | 1,4,2,3,1 | 0,0,0,0,3 |

These entries can be obtained by the small inclusion-exclusion sum or the explicit convolution in the checks.

## Three axes

A position $n$ differs from $n^2\bmod10$ exactly when its last base-five digit is 2 or 4 and none of its higher digits is 2. There are $2\cdot4^k$ such counts through $5^{k+1}$, with natural density zero by comparison to the next power. There are infinitely many errors, so this word is not ultimately periodic. Unbounded period-set complexity now follows from [Rampersad–Shallit Theorem 1](https://arxiv.org/html/2612.19321v1#S3). Linear growth needs more.

**Direct proof of the proposed slide.** For $N\ge20$ let $h$ be the largest power of 5 at most $N/4$, so $h\ge5$ and $N<20h$. Take any power of five $H>N$. Throughout $[2H,3H)$ the leading 2 is a higher digit. Throughout $[3H+2h,3H+3h)$ the digit at place $h$ is a higher 2. Both are clean. Put $J=3H+2h$. The digits of $J-1$ are 3, zero or more zeros, 1, then one or more 4s. This is an error. The lower restriction $h\ge5$ matters.

For $1\le t\le h$ take the $N$-letter window $[J+t-N,J+t)$. Its first $h$ positions are in the first clean interval, since $N<H$ and $N\ge4h$. Test overlaps $1\le b\le h$ with $b\equiv N\bmod10$. The shift is $p=N-b$, so the two square predictions agree. If $b\le t$ the suffix is clean. If $b>t$ it contains $J-1$, which faces a correct square. Thus the successful lengths in this class are **exactly** those up to $t$. Taking $t$ in the same class gives at least $\lfloor h/10\rfloor$ different sets. Other shifts cannot merge them. This proves the lower bound, including $f_3(N)>N/200-1$.

**Upper bound and exact computation.** For $N\ge1$ let $B$ be the least power of five at least $\max(5,N)$. In an aligned block $mB,\ldots,(m+1)B-1$, the weight at offset $t$ is $W_d(m)W_d(\lfloor t/5\rfloor)$ in the correction. Adjacent high weights $(a,b)$ have children
$$(a w_0,a w_1),\ (a w_1,a w_2),\ (a w_2,a w_3),\ (a w_3,a w_4),\ (a w_4,b w_0).$$
This is a finite closure starting at $(1,w_1)$. Appending a base-five digit visits precisely the child for that digit, so no unobserved pair is omitted. There are 17 pairs for three axes and 12 for four, each realized at some positive $m$ (verified in [mdn.py](mdn.py)). Moving from $m=0$ to a positive representative therefore does not add or lose any period set. Dropping $mB$ in parity flips all parities together when odd, preserving equality. Every window lies in two blocks. Enumerate each pair and each of the $B$ starts, and take the distinct sets. This is an exact finite answer for every input length, using $O(N^2)$ time with the prefix function and at most quadratic storage for explicit sets. In particular $f_3(N)\le17 B\le85N$. The ordinary factor bound costs at most one further parity bit. Thus
$$\boxed{f_3(N)=\Theta(N).}$$
The automatic sparse theorem in [sparse.md](sparse.md) gives a second proof. The same digit rule can be implemented by remembering the product before the last base-five digit, that last digit, and parity as digits arrive. Consequently [Rampersad–Shallit Theorem 10](https://arxiv.org/html/2612.19321v1#S4) gives 5-regularity of the counts. Our program enumerates finite factors exactly. It does not claim a minimized matrix representation.

**What the 100-letter windows show.** With $H=125,h=25$, $J=425$ the exceptional position 424 is $3144_5$. The first proposed window ends there ($t=0$), and the next two expose 10 and 20 clean suffix letters. The restricted argument controls only the tested shifts. Direct comparison of **all** 99 shifts, using independently computed coefficients, gives

| first and last term counts inclusive | period set |
|---|---|
| 325–424 | $\varnothing$ |
| 335–434 | $\{90\}$ |
| 345–444 | $\{80,90\}$ |

The other three sets over the entire infinite word are $\{98\}$, $\{90,98\}$ and $\{10,20,\ldots,90\}$. The shift 98 illustrates why counting just multiples of ten is a lower-bound device. Use `python3 -B mdn.py 3 100 --show` for witnesses.

## Every decimal dimension with one factor per axis

Rotate five axis names, including senders and destinations. Nonfixed configurations occur in groups of five with equal signs. In a fixed configuration outside senders cannot name a rotated axis, hence the five senders cannot send outside by balance. One word of length $t$ determines its five translates and each receives $t$ letters. Its signed multiplicity is $(-1)^{5t}4^t\equiv1\bmod5$. Summing over $t<n$ gives a factor $n$. Thus for $d=5a+j$ and $n>0$ the residue modulo five is
$$n^a\cdot(1,\ 1,\ n,\ C_3(n),\ C_4(n))_j.$$
The zero-axis factor is empty, one axis can send nothing, and with two axes the chosen lengths must coincide. Parity is always $n\bmod2$. This is the earlier dimension reduction.

* For $j=0,1,2$ the word is periodic of period dividing 10. For five and six axes the letter is $n\bmod10$, so there is exactly one set at every length. For all these dimensions the ten starting residues give an exact answer.
* For $j=3$ the reference becomes $n^{a+2}\bmod10$. The error positions are unchanged since their low digits are units modulo 5. The same slide gives $\Theta(N)$.
* For $j=4$ the subsequence at $n=5m+4$ recovers $W_4(m)$ by an invertible affine change modulo 5. This weight word has no ultimate period by the ratio test in [four.md](four.md) (any proposed shift reduces to a nonmultiple of five by cancelling the low digits). The centre word is automatic, so the power conclusion in [remark6.md](remark6.md) holds. The exact Fibonacci formula in [the four-axis calculation](four.md) is claimed for $d=4$ only.

Adding 20 axes preserves the letters for $d\ge2$ by Fermat's theorem at units, and by the zero residue at multiples of 5. These are classifications of the centre observation. No full higher-dimensional grids are equated, and no mixed multiplicity or general composite-radix conclusion is needed.

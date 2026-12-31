# One more multiplication

[Programme](README.md) · [Small grid check](grids.py) · [Exact coefficient checks](moments.py) · [Earlier question](../../brainstorming/astra-6-3/messages.md)

**Question.** Suppose we keep both operands, every power of each, and their product, all as settled displays in the limit of longer finite entries. Can we multiply the product by the first operand again?

**Draft theorem, 30 December 2026.** Even if we keep the result of multiplying by the second operand again, the answer is no. We can hold the first sequence of finite grids fixed throughout. One digit in the other answer can be any of 0, 2, 4, 6 and 8. Progressively larger patches of that answer can distinguish an arbitrary stream of base-five digits. AI-derived proof and independent AI checks. Human review and novelty remain open.

## See the problem before the proof

On one diagonal label the position $(k,-k,0)$ by $k$. A mark here means one unit. Multiplying two single marks adds their labels. Let the first mark A be at 2. Put B at either −4 or −6. AB lands at −2 or −4. Both miss the origin. Multiply again by A. One comes home to 0, the other stops at −2. Replacing 2 by growing $k$ and the other two labels by $-2k,-3k$ makes both inputs, every separate positive power, AB and even AB² disappear from every fixed window. A²B still distinguishes the cases.

**Objection.** Anyone can arrange a collision with hand-placed marks. Can the ordinary finite expansions of one tenth do it when the only inputs are the term counts? This is what the proof below addresses.

### A real finite example

Each operand is the complete product of three directional decimal tenths, with the same number of terms on all three axes within that operand. Use 400 terms for A in both runs. Change only B. Each entry in the middle columns counts occupied positions, with all zeros retained for testing. In each column inspect the entire part of its first layer with all three coordinates strictly below 8.

| Terms for B | B, 325 cells | B², 406 cells | AB, 406 cells | A²B at (−9,0,0) |
|---:|---:|---:|---:|---:|
| 2,000 | 72 | 0 | 144 | 8 |
| 3,200 | 72 | 0 | 144 | 6 |

The three pairs of patches agree **cell for cell**. The last column uses residues. The signed digits are −2 and −4. This calculation does not test agreement of all powers, nor of AB². The infinite families below are different.

[grids.py](grids.py) multiplies complete finite first layers, with exact integer convolution in smaller grids. To see why that is enough, for a prime power $q=p^j$ the identities below give $P_{qn}=S^{3(q-1)}P_n(X^q,Y^q,Z^q)$ modulo $p$. Cancel $S^3$ on finite polynomials after using Frobenius on $Q_n$. Use $q=16,25$ for the two prime components and expand the remaining steps of $S$ by counting paths. As a control the script also computes every requested coefficient directly at one fifth the three lengths, without the reduction, and checks the reduced algorithm against it. The control **fails** as a witness. B has 72 occupied cells in each run, yet 72 locations differ. B² and AB differ in 171 and 261 locations. Reading the origin count as a digit without enough trailing divisibility would give wrong predictions here.

## Precisely what is retained

Let $X,Y,Z$ denote forward shifts and $S=X+Y+Z$. Use finite raw integer Laurent polynomials, with exponents specifying positions. Write $u_i=1-S/X_i$ for axes $X_i=X,Y,Z$. The directional entry, its product and the endpoint numerator are

$$
H_i(n)=X_i^{-1}\sum_{j=0}^{n-1}u_i^j,\qquad
P_n=\prod_i H_i(n),\qquad Q_n=S^3P_n=\prod_i(1-u_i^n).
$$

For example the first two X terms are $X^{-1}-(Y+Z)X^{-2}$. Keep every term and multiply before any limit. The raw layer of $P_n^rP_m^s$ is $x+y+z=-3(r+s)$. Start with zero inflow. At each cell keep the representative in $-4,\ldots,5$ of the incoming integer modulo ten. Send the remaining multiple of ten divided by ten to **each** forward neighbour. A finite sweep keeps its outgoing boundary. Equality of observed patches means equality of each retained digit. Limit means eventual agreement at each fixed cell, with no identification of distinct finite cutoffs. The degree of a cell is its layer index.

Write $C_{rs}(n,m)$ for the coefficient of $(0,0,0)$ in $Q_n^r Q_m^s$. A pair $(u,v)$ specifying a limit of these integers means residues $u$ modulo every power of two and $v$ modulo every power of five, equivalently all last decimal digits. An arbitrary five-adic integer is simply a compatible choice of those latter residues, one new base-five digit at a time.

**Theorem 1.** There is one increasing sequence $n_a$ and for every five-adic $z$ an increasing sequence $m_a(z)$, with $m_a/n_a\to\infty$ and both divisible by $10^a$, such that for $A=P_{n_a},B=P_{m_a}$ all separate positive powers have limits independent of $z$ and identical between A and B. The following mixed products converge as entire digit displays, with count limits

| product | at two | at five |
|---|---:|---:|
| AB | 10 | 16 |
| AB² | 34 | 64 |
| A²B | 34 | $64-6z$ |

Thus the two first mixed displays are fixed. The five residues $z=0,1,2,3,4$ give A²B digits $8,6,4,2,0$ at $(-9,0,0)$. No assertion about every possible family outside this construction is needed. In particular this construction does **not** promise fixed powers of AB. A second result below keeps those too, for two outcomes.

### 1. Why one count controls a display

Here are the details behind the [earlier transfer lemma](../../brainstorming/astra-6-3/square.md). Put $D=3(r+s)>0$, $F=Q_n^r Q_m^s$, $T_j=F/S^j$ for $0\le j\le D$ and $g=\gcd(n,m)$. All quotients are finite. Every partial of $F$ vanishes modulo $g$. Differentiate and cancel $S^{j-1}$ to get $S\partial_i T_j=-j T_j$ modulo $g$, hence $\partial_i T_{j-1}=-(j-1)T_j$ there. Cancellation works even over residues by the leading coefficient in X. Thus the three partials of $T_1$ agree modulo $g$. Its coefficients at the three negative unit vectors equal $C_{rs}/3$ exactly by symmetry.

For a fixed exponent $w$ of degree −1 with $w_i>0,w_j<0$, compare coefficients of the partials to obtain
$$w_iT_1[w]\equiv(w_j+1)T_1[w-e_i+e_j]\pmod g.$$
Each move lowers the sum of positive coordinates. At any fixed position this reaches a negative unit vector or a zero multiplier. Clearing the finitely many fixed denominators costs only a fixed number of extra digits of precision. The same applies to $\partial_X^{D-1}T_1\equiv(-1)^{D-1}(D-1)!T_D$. Consequently convergence of the counts at all precisions implies coefficientwise convergence of $T_D$ and the pure X position $(-D,0,0)$ reads $C_{rs}/3$ in the limit. At height $h$ above the raw layer, the finite backward cone needs at most $h+1$ decimal places of its raw coefficients. This proves sufficiency for carried digits.

Conversely let $d_j$ be the retained digit polynomial on layer $-D+j$. Unwinding the sweep gives
$$
[X^{h-D}Y^0Z^0]\sum_{j=0}^h10^j S^{h-j}d_j
\equiv [X^{h-D}Y^0Z^0] S^{h-D}F\pmod{10^{h+1}}\quad(h\ge D).
$$
The outgoing boundary carries a factor $10^{h+1}$. At either prime the support of $F$ at this fixed precision lies eventually on a lattice of spacing greater than $h$ by the next paragraph. Only its origin can contribute. Thus a finite patch recovers the count at any requested precision. Division by six at five then recovers $z$.

### 2. How to keep separated positions independent

For any integral Laurent polynomial $G$, prime $p$ and $K\ge a-1$,
$$G^{p^K}\equiv G(X^{p^{K-a+1}},Y^{p^{K-a+1}},Z^{p^{K-a+1}})^{p^{a-1}}\pmod{p^a}.$$
First use Frobenius modulo $p$, then raise to the $p$th power $a-1$ times. Each step gains one power of precision by the binomial theorem. Hence the origin weight at a sufficiently high position equals that at $K=a-1$. If the absolute exponents of the product of lower blocks are all less than $p^{K-a+1}$, a return to the origin requires each side to return separately. Apply from the highest block down. This works also for an unknown high part after a prescribed low binary pattern.

Use $L(i,j,k)=[1]u_X^i u_Y^j u_Z^k$, where $[1]$ extracts the origin. A step pays one shift on its own axis and sends it to either other axis, with sign −1. Counting returns by the number $t$ sent from X to Y gives
$$
L(i,j,k)=(-1)^{i+j+k}\sum_t {i\choose t}{j\choose k-i+t}{k\choose j-t}
$$
with out-of-range choices zero. Write $\lambda(i,j,k)$ for the limit at five of $L(5^K i,5^K j,5^K k)$. For each of the three axes independently choose a label $(i,j)$ from $0\le i\le r,0\le j\le s$ with coefficient $(-1)^{i+j}{r\choose i}{s\choose j}$. The three lengths in the return count are $in+jm$ for the respective labels. At a high isolated base-five column $(x,y)$ of the two lengths the weight is $\lambda(ix+jy,\ldots)$ using all three labels. Multiply the column weights, then sum with the three label coefficients. This is an expansion of the endpoint product, with no digitwise independence assumption.

### 3. Binary precision and a common first operand

At stage $a\ge1$ work through powers $0\le r,s\le a$, also including the two cubic products by taking $a\ge2$ when testing them. Choose $2^{b-1}>2a$. Prescribe in both lengths the same low binary pattern of $a$ separated blocks $2^b-1$, beginning at positions at least $\max(a,2)$, ending with a long zero gap up to bit $M$. Take every gap large enough for §2 for the finite list of tests. Each positive multiplier $l=i+j\le2a$ gives
$l(2^b-1)=(l-1)2^b+(2^b-l)$ with bit $b-1$ set. If all three labels are nonzero, the local return count is even. Indeed modulo two decompose each word into binary steps by Frobenius. At each bit every coordinate of the exponent lies between −1 and 2. For a nonempty subset of sending axes an all-even exponent requires every sender to receive exactly one (its exponent is −1, 0 or 1), leaving nothing for nonsenders. Thus the low bit must balance separately, and recursively so must every bit. At the stated bit all three send, giving two possible cycles. The $a$ blocks therefore kill every positive triple modulo $2^a$.

With a zero label the remaining lengths must be equal to balance, with weight one. Choose $m>a n$ so lengths identify the labels for the tested powers. The surviving constant is
$$1+3\left({2r\choose r}{2s\choose s}-1\right)$$
by summing squared binomial coefficients, giving 10 and 34 above. For a separate power the identical argument applies.

At five give **each** length $N=4\cdot5^a$ copies of digit 1 and $N$ copies of digit 2. All nonzero positions in the union are high and separated except specified coincidences. For a separate power, each return weight is a product of two weights raised to $N$, eventually 1 for units and 0 for nonunits modulo $5^a$. This proves convergence and equality for every fixed separate power.

To realize both primes reserve a solitary 1 on each side. Place all other positions at sufficiently separated multiples of the order of five modulo $2^M$, starting at or above $a$. Their sum on each side is $3N-1\equiv-1\bmod4$. To reach the prescribed binary residue the final 1 needs a power of five congruent to 1 modulo 4. All such residues occur since repeated squaring gives $v_2(5^{2^l}-1)=l+2$. Put the reserved 1 of n high, then the one of m still higher. Fix n first independently of the target, leaving its reserved position unavailable for overlaps. Choose overlaps from its other positions, then add unshared m positions above n. Arbitrarily high representatives and gaps are available, so the sequences can increase at every stage.

### 4. The calculation that frees the third product

Write $c,d,e,f$ for the numbers of columns $(1,1),(2,2),(1,2),(2,1)$ respectively. Require $c,d,e\ge a$ and at least $a$ solitary copies of each digit on each side. For a shared column define
$$
b_{xy}=\lambda(y,x,x+y),\qquad
w_{xy}=\frac{\lambda(x,2x+y,2x+y)}{\lambda(x,2x,2x)} .
$$
The first is a limiting binomial coefficient since the longest word must supply both others. The denominators of the second are units by $L(1,2,2)=-4,L(2,4,4)=44$. Write $u,w$ for the products of the respective weights over all shared columns, with repeats.

Here is a certificate for $C_{21}$. The labels $00,01,10,11,20,21$ have coefficients $1,-1,-2,2,1,-1$. Zero labels give 34. For positive triples keep only the classes surviving solitary columns. To verify exhaustiveness, at an isolated second-side digit 2 the three j indices must be all zero or a permutation of 011. At solitary first-side digits 1 and 2, the sorted i indices must be 000, 011, 022, 112 or 122 by the sum for L. Remove zero labels, combine and permute. The coefficient includes all permutations. A column with a multiple of five repeated at least $a$ times kills that term.

| Labels | Coefficient | Weight after all columns modulo $5^a$ |
|---|---:|---|
| 01 10 11 | 24 | $u$ |
| 01 20 21 | 6 | 0 from column 22, $L(2,4,6)=15$ |
| 10 10 20 | 12 | 1 by the separate first-side weights |
| 10 11 21 | 24 | 0 from 22, $L(2,4,6)=15$ |
| 10 20 20 | −6 | 1 by the separate first-side weights |
| 10 21 21 | −6 | $w$ by dividing out those same unit weights |
| 11 11 20 | 12 | 0 from 11, $L(2,2,2)=10$ |
| 11 20 21 | −12 | 0 from 22, $L(4,4,6)=500$ |

For AB only the first of these positive classes is possible, now with coefficient 6. Swapping operands for AB² leaves $u$ unchanged and kills the reversed $w$ because $e\ge a$ and $L(2,5,5)=70$. Consequently
$$ C_{11}=10+6u,\qquad C_{21}=40+24u-6w,\qquad C_{12}=40+24u\pmod{5^a}. $$

### 5. Choose w without changing u

The exact binomial sum at scale five gives the following residues modulo 25, in the column order above.

| weights | 11 | 22 | 12 | 21 |
|---|---:|---:|---:|---:|
| $b$ | 2 | 6 | 3 | 3 |
| $w$ | 14 | 8 | 2 | 5 |

Set $h=4\cdot5^{a-1}$ and $d=h$. The powers of $b_{11}$ run through all units modulo $5^a$. Its order modulo five is four and its fourth power differs from 1 by exactly one factor of five, so each fifth powering increases that valuation by one. Take $g$ with $b_{11}^g=b_{12}=b_{21}$ modulo $5^a$. Then $g=7\bmod20$ for $a\ge2$. Choose $c\equiv-g(e+f)\pmod h$ in $[a,a+h)$. This sets $u=1$ and leaves

$$ w=(w_{12}w_{11}^{-g})^e (w_{21}w_{11}^{-g})^f\pmod{5^a}. $$

The first base is 13 modulo 25 and is again a generator by the same fourth-power test. The second has exactly one factor of five. Take $f$ equal to the number of factors of five in the requested residue, capped at $a$ for zero. Vary $e$ in $[a,a+h)$ to obtain any required unit part after removing that factor. At $a=1$ use the reductions from precision two. Since $N=5h$ and $a\le h$, at least $a$ solitary digits of each kind remain. This gives $w=z\bmod5^a$ at each stage. The three count limits and §1 now prove Theorem 1.

### A different strengthening

**Theorem 2.** If all powers of AB must also agree, there are still two different outcomes for A²B. Here AB² varies too. Use just the digits 1,1,2 on each side. In the first pair share one 1 of n with the 2 of m. In the second share the 2 of the **same** n with one 1 of the alternative partner. No other coincidences. The binary construction still works since the digit sum is four and a solitary 1 remains. At five the two column multisets are transposes. For every fixed pair of powers each finite list of isolated weights stabilizes at each precision. Exchanging the two indices therefore transposes the two limiting tables, and separate powers agree because the digit multisets agree. The binary formula is symmetric too. Thus every diagonal count $C_{rr}$ agrees. The ordered 216-term expansion in [moments.py](moments.py) gives $C_{21}=3,0\bmod5$ respectively. For a hand check, in the first orientation the solitary 1s on side two and 1,2 on side one filter the triples. In the reverse orientation the solitary 1s on side one and 1,2 on side two do so. The script evaluates all terms without filtering. Since both counts are even, §1 gives digits 6 and 0. This does not give arbitrary streams under the extra diagonal constraint.

## Checks and limits of the claim

Run from the project root with Python 3.9+ and NumPy for the first script.

~~~sh
python3 -B research/programme_2026-12-30/grids.py
python3 -B research/programme_2026-12-30/moments.py
~~~

The second script checks the full ordered expansions for all 5, 25 and 125 targets, without using the survivor formula for the sums. It does not build the huge entries from §3. A fresh AI referee also reconstructed the counts by coefficient recurrence and checked the two constructions. These checks leave proof review distinct from computation.

The earlier [pairing construction](../../brainstorming/astra-6-3/messages.md) varied AB itself. The extra step is compensating for the change to AB while a second independent unit weight remains available. Classical neighbours include [Vidunas on block derangements](https://arxiv.org/abs/1401.5400), [Beukers, Houben and Straub on Gauss congruences](https://arxiv.org/abs/1710.00423) and [Straub on Lucas congruences](https://arxiv.org/abs/2511.01174). The arbitrary-mark example already explains why general continuity can fail. The claim requiring scrutiny is simultaneous control in these specific matched finite decimal entries.

**Next question.** Can one keep every separate power, every power of AB and AB² itself while varying A²B? The two theorems give different portions of that requirement. They cannot be combined by assertion.

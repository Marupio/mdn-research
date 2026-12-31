# I can show you every digit and still not tell you the square

**Deduced here, unreviewed.** There are two ways to take longer and longer *matched* products of the same three decimal tenths for which every fixed displayed digit settles, with exactly the same answer in both experiments. Square each finite product before taking the limit. At $(-6,0,0)$ one experiment eventually shows **0** and the other **4**.

This is an obstruction to defining squaring by continuity on these bare limiting displays. It holds even if one keeps the length to every fixed decimal precision. The full finite arithmetic remains unambiguous. Identical finite inputs always have identical squares in a fixed convention.

## A finite experiment first

Let $P_n=H_X(n)H_Y(n)H_Z(n)$, with $n$ geometric terms on each axis, including both ends. [The existing convention](../../research/carry_geometry/triple_fractions.md) has $H_X(n)=X^{-1}\sum_{a<n}(-(Y+Z)/X)^a$ starting at $a=0$. Use the same product throughout.

| Observation | 200 terms | 400 terms |
|---|---:|---:|
| Digits in the patch | 325 | 325 |
| Nonzero digits there | 72 | 72 |
| Digit at $(-3,0,0)$ | 4 | 4 |
| Digit at $(-6,0,0)$ after squaring | **4** | **0** |

The patch consists of **all** positions on $x+y+z=-3$ with $x,y,z<8$. The two arrays agree entry by entry. The [finite check](square.py) forms the complete residue grids by multiplying their three shifted endpoint differences, then performing three exact polynomial divisions. It cross-checks that calculation against the project's existing direct convolution at 2, 3, 7 and 12 terms. For the square it sums the actual pairs of reflected cells over the complete grid. No predicted Franel numbers enter that calculation.

The initial product layer has no incoming carries. Its digits are its coefficients modulo ten. The same applies to the initial layer of the square. Carrying the first product before squaring changes nothing in this measurement, since higher layers cannot contribute to degree $-6$.

A finite window can of course be too small. The point of the proof below is that **every** fixed window will be too small, even one that includes all the carried layers of interest, and even when one is allowed to wait arbitrarily long for the digits in it to settle.

## A general observation about powers

Use raw shifts, $S=X+Y+Z$, $u_i=1-S/X_i$, and define
$$
 Q_n=S^3P_n=\prod_i(1-u_i^n),\qquad
 K_l(n)=[1]Q_n^l .
$$
Here $[1]$ extracts the origin. We will arrange $n\to\infty$ ordinarily and $10^k\mid n$ eventually for every fixed $k$. Call this last condition **trailing zeros**.

**Lemma.** Along such lengths, for any fixed positive $l$, if $K_l(n)$ settles modulo every power of ten, then so does each fixed raw coefficient of $P_n^l$. Its limiting value at $(-3l,0,0)$ is $K_l/3$, where $K_l$ is the limiting origin count. If we ask only about that digit, it suffices that $K_l(n)$ settle modulo ten. The same raw coefficient conclusion holds to any one requested precision given that precision of the origin count and sufficiently many trailing zeros of the length.

Here is an elementary proof. For $0\le j\le 3l$ put $A_j=Q_n^l/S^j$. Each is a **finite Laurent polynomial** by construction. Each derivative $\partial_i Q_n^l$ is divisible coefficientwise by $n$. Differentiate $S^j A_j=Q_n^l$ and cancel $S^{j-1}$ modulo $n$. Cancellation here is legal since $S$ is monic in $X$ on finite Laurent polynomials, even over the ring of residues. For $j\ge1$ this gives
$$
 S\partial_i A_j\equiv-j A_j\pmod n,
 \qquad \partial_i A_{j-1}\equiv-(j-1)A_j\pmod n.
$$
In particular the three partial derivatives of $A_1$ agree modulo $n$ by the first identity and one more finite cancellation. Its three coefficients at $-e_i$ are exactly $K_l(n)/3$ by symmetry and $S A_1=Q_n^l$. Every other degree $-1$ coefficient follows by the relation
$$
 w_i A_1[w]\equiv(w_j+1)A_1[w-e_i+e_j]\pmod n
 \qquad (w_i>0,\ w_j<0).
$$
The sum of the positive exponents decreases. For a fixed cell only finitely many fixed integer divisions occur. Any precision lost by dividing by a factor of ten, two or five requires care. In this recurrence the right-hand multiplier may be zero, and the inputs at $-e_i$ need to be known only to the requested precision. Choose a negative coordinate of largest magnitude and transfer all positive units to that one. If it reaches $-1$ before a transfer, the multiplier zero forces the coefficient to vanish to the requested precision for sufficiently divisible $n$. Otherwise the resulting product of ratios is a signed multinomial coefficient, as detailed below.

For clarity, with exactly one negative coordinate, write the two others as $a,b\ge0$. The transfer factor after clearing fixed denominators is $(-1)^{a+b}\binom{a+b}{a}$. With two negative coordinates the receiving one must reach $-1$ before the transfers finish, so the factor is zero. In either case the coefficient is congruent at every fixed precision to an integer multiple of $K_l(n)/3$ once the length is sufficiently divisible.

Finally $\partial_i^{j-1}A_1\equiv(-1)^{j-1}(j-1)!A_j\bmod n$. After dividing by the fixed factorial this again only takes integer multiples of the corresponding $A_1$ coefficients, since the falling factorial divided by $(j-1)!$ is an integral generalized binomial coefficient. At $(-j,0,0)$ the multiple is 1 when $i=X$. This proves the lemma. A fixed cell $h$ layers above the raw input depends on only finitely many raw cells modulo $10^{h+1}$, so the lemma also implies convergence of the entire digit display when $K_l(n)$ converges in last digits.

**In fact the limit array is explicit.** Write $E$ for the mean of the expansions about X, Y and Z, as in [the limit calculation](limits.md). Then $P_n^l$ tends coefficientwise to $K_l E(1/S^{3l})$. The $A_1$ coefficients just obtained are precisely $K_l E(1/S)$, and the derivative identity gives the higher powers. This proof needs no infinite-array cancellation.

## What squaring adds

With $F(n)=(-1)^n\sum_k\binom nk^3$ the signed Franel number, direct expansion gives $K_1(n)=4-F(n)$. In a pair of equal endpoints a balanced exchange has exactly one choice. Singles miss the origin. For the second power define
$$
 B(n)=\binom{2n}n,\qquad
 J(n)=(-1)^n\sum_{k=0}^n\binom nk\binom{2n}k\binom{2n}{n-k}.
$$
Then
$$
 \boxed{K_2(n)=16-8F(n)+12B(n)-6J(n)+F(2n).} \tag{12}
$$
To check the coefficients, choose the exponents $0,n,2n$ of each $u_i$, with weights $1,-2,1$. The empty choice and equal nonempty pairs give $1+3(4+1)=16$. A single nonempty axis or an unequal pair cannot balance. The remaining four types of length triples are $(n,n,n)$, $(2n,n,n)$, $(2n,2n,n)$, $(2n,2n,2n)$ up to permutation. They give respectively $F(n),B(n),J(n),F(2n)$ before weighting. For $J$, let the short word send $k$ letters to X and $n-k$ to Y. The two long words then have $\binom{2n}k$ and $\binom{2n}{n-k}$ possible orderings. This is the [balanced word calculation](centre.md) again.

## Two explicit families

At stage $k\ge1$ prescribe the following nonzero base-five digits of $n$. Place them far apart at positions at least $k$, with successive gaps at least $k+1$.

| Family | Number of 1s, $r$ | Number of 2s, $s$ |
|---|---:|---:|
| A | 2 | $2k+1$ |
| B | 4 | $2k+2$ |

We can impose an additional binary condition. Take $b_j=j(k+2)$ and $M=b_k+k+2$. Require
$$
 n\equiv 2^{b_1}+\cdots+2^{b_k}\pmod {2^M}.
$$
To see this is possible, leave one base-five 1 adjustable. Take all the other positions to be large multiples of the order of five modulo $2^M$. They contribute $r+2s-1\equiv-1\bmod4$. The desired binary residue is a multiple of four. Their difference is 1 modulo four, hence a power of five modulo $2^M$ because five has order $2^{M-2}$. The order follows by repeated squaring from $v_2(5^{2^l}-1)=l+2$. Choose the adjustable position in the corresponding residue class as far out as needed. This gives trailing zeros at both primes.

**The products agree in the limit.** The isolated digits multiply their Franel weights modulo $p^k$ by [the gap argument](zero.md), equations (8)–(10). In brief, $f=u_Xu_Yu_Z$ has exponents from −1 to 1 on each axis. Modulo $p^k$ the support of $f^{p^j}$ lies on the grid of multiples of $p^{j-k+1}$, by Frobenius followed by $k-1$ lifts. A low block smaller than that spacing can meet the high block at the origin only by returning to the origin itself. This separates the constant terms. Every isolated binary 1 contributes an even weight and every isolated base-five 2 a multiple of five, by $F(1)=-2$, $F(2)=10$ and Frobenius. There are at least $k$ of each, so $10^k\mid F(n)$. Thus $K_1(n)\to4$ in both families. The lemma at $l=1$ proves identical digit limits on every fixed window.

**The squares disagree.** Doubling these base-five digits causes no carry. By the digit factorization of the balanced counts in [the centre proof](centre.md), modulo five,
$$
 F(n)=F(2n)=0,\qquad B(n)=2^r,\qquad J(n)=4^s .
$$
Indeed a 1 gives weights $2,1$ for $B,J$, and a 2 gives $6,44$ respectively, before reduction. Both families contain both digits. Therefore $K_2$ is $16+12\cdot4-6(-1)\equiv0$ in A and $16+12\cdot16-6\equiv2$ in B modulo five. It is even in both by (12) and $F(2n)$ even. Divide by three modulo ten in the lemma to obtain the eventual displayed digit **0 in A and 4 in B** at $(-6,0,0)$. If limits of the entire squared arrays are desired, take converging subsequences in the finite digit alphabet. The distinguishing digit persists.

## Why the small pair works

The finite pair 200 and 400 illustrates the mechanism independently of the large families. For $q=p^a$, $n=qm$, Frobenius gives $Q_n=Q_m(X^q,Y^q,Z^q)$ modulo $p$. If $q\ge 3l$, then
$$
 P_n^l\equiv S^{q-3l}\left(\frac{Q_m^l}{S}\right)(X^q,Y^q,Z^q)\pmod p.
$$
On any degree $-3l$ position whose three coordinates are each below $q$, the high factor can use only a coefficient at $-e_i$. Those three are $K_l(m)/3$. For $p=5$ take $q=25$ and $m=8,16$ respectively. Their first origin counts both reduce to 2, and their second counts to 2 and 0. For $p=2$ take $q=8$. The two origin counts at both powers are even. This proves the observed agreement and the two squared digits.

## The question it left

If we retain the limits of the first two powers, can a third still surprise us? More generally, does any finite list of powers determine all the rest? At trailing-zero lengths the lemma turns this into the concrete question of which sequences of origin coefficients $[1]Q_n^l$ can be prescribed simultaneously. I went on to investigate this in [No finite list of powers is enough](powers.md).

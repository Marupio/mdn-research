# What the last digit knows about three far ends

**Deduced here, with finite checks.** For the finite directional tenths in [the existing three-axis experiment](../../research/carry_geometry/triple_fractions.md), the centre has no eventual period. It agrees with the last digit of the square of the common term count on a set of natural density one. Every decimal residue occurs infinitely often. Four axes give eight equally frequent residues, with two absolutely forbidden. Five axes restore the ten-step clock.

Here and below we sample successive **positive integer term counts** with equal weight, one more term on *every* axis at once. A digit means its residue 0 through 9. In the signed display read 6, 7, 8, 9 as −4, −3, −2, −1. The statements concern a single cell after carrying, with the exact finite boundaries included in multiplication. They do not identify different finite grids.

## A game on the axes

Take one directional fraction on each of $d\ge2$ axes. Write $S=\sum_i X_i$, $u_i=1-S/X_i=-\sum_{j\ne i}X_j/X_i$, and

$$
H_i(n)=X_i^{-1}(1+u_i+\cdots+u_i^{n-1}),\qquad
S H_i(n)=1-u_i^n .
$$

Here $S$ is a formal polynomial. Keep it that way when extracting coefficients. The carry relation is $S=b$, and the digit at $(-1,\ldots,-1)$ in the product is its raw coefficient $C_d(n)$ reduced modulo $b$. This works because the entire raw product has total degree $-d$. Nothing feeds this layer from below in a forward sweep.

Strip off the initial backward steps. A term of $u_i^{a_i}$ is a word of length $a_i$ sent by axis $i$. Each letter names another axis. It pays one step on $i$ and earns one on the named axis. **Getting back to the centre means every axis receives as many letters as it sends.** Weight every letter by $-1$. Let $A(\mathbf a)$ be the resulting signed count, and let $F_d(m)=A(m,\ldots,m)$. Then

$$
 C_d(n)=\sum_{0\le a_1,\ldots,a_d<n} A(\mathbf a).
$$

For $d=2$ the two lengths must match, so $C_2(n)=n$. For $d=3$, $n=2$, the empty arrangement contributes 1, the three possible swaps contribute 3, and the two oriented triangles contribute $-2$. The answer is 2. The triangles are already telling us why the third axis is different.

If all three lengths equal $m$, specifying how many of the X letters go to Y determines the other five counts by conservation. Each word can be ordered in $\binom{m}{k}$ ways. Hence

$$
 F_3(m)=(-1)^m\sum_{k=0}^m\binom{m}{k}^3.
$$

These are signed **Franel numbers**. The words are classical block derangements. See [sources and limits](sources.md).

## Why the square appears

Here is a proof using integer polynomials and finite counts. Use auxiliary variables $z_i$ for word lengths. Put

$$
 D(\mathbf z)=\prod_i(1-z_i)\left(1+\sum_i\frac{z_i}{1-z_i}\right).
$$

The generating function of $A$ is $1/D$ by MacMahon's master theorem. The matrix has zero diagonal and −1 elsewhere, so its determinant formula gives this $D$. A direct counting proof is given below. Two simple features do the work.

1. **A coordinate total is one.** Fix the lengths on all but one axis. Sum $A$ over every possible length on that axis. Substituting $z_i=1$ leaves $1/\prod_{j\ne i}(1-z_j)$, so the sum is 1. The sum is finite since the recipients must have enough letters to pay back the sender. A sharper identity follows from multiplying $1/D$ by $1+\sum_i z_i/(1-z_i)$. At any index $\mathbf a$,
   $$
   A(\mathbf a)+\sum_i\sum_{0\le t<a_i} A(\mathbf a\text{ with }a_i\text{ replaced by }t)=1. \tag{1}
   $$
2. **The count separates digit by digit modulo a prime.** Every variable occurs in $D$ with degree at most one. In characteristic $p$,
   $$
   \frac1{D(\mathbf z)}=D(\mathbf z)^{p-1}\frac1{D(\mathbf z^p)} .
   $$
   The first factor has degree at most $p-1$ in each coordinate. Its coefficients inside that box are exactly the low coefficients of $1/D$ modulo $p$. Thus $A(p\mathbf a+\mathbf r)\equiv A(\mathbf a)A(\mathbf r)$ for $0\le r_i<p$. In particular $F_d(m)$ is the product of its one-digit values over the base-$p$ digits of $m$.

Now write $n=pm+r$, $0\le r<p$, and cut the length box into blocks of side $p$. For each axis the high digit is either less than $m$ (a full low side) or equal to $m$ (a partial low side of length $r$).

- With one full side, summing over that side of $D^{p-1}$ sets its variable to 1. This gives $\prod_{j\ne i}(1-z_j)^{p-1}$, with every coefficient 1 modulo $p$. The other low coordinates contribute $r^{d-1}$.
- With at least two full sides, the sum is zero. The second full side sums $p$ ones.
- Without a full side, the corner block contributes $F_d(m)C_d(r)$.

By (1) the high-index weights of all the blocks with exactly one full side sum to $1-F_d(m)$. Therefore for every prime $p$,

$$
\boxed{ C_d(pm+r)\equiv r^{d-1}+\big(C_d(r)-r^{d-1}\big) F_d(m)\pmod p. }\tag{2}
$$

Here $C_d(0)=0$. The exponent $d-1$ simply counts the low coordinates left free after summing along one axis. With three directions we get a square.

## Decimal, three axes

Modulo two (2) always gives $n\bmod 2$. Modulo five the two small tables, starting at 0, are

| $r$ | 0 | 1 | 2 | 3 | 4 |
|---|---:|---:|---:|---:|---:|
| $F_3(r)$ mod 5 | 1 | 3 | 0 | 4 | 1 |
| $C_3(r)$, exact | 0 | 1 | 2 | 9 | −8 |
| $C_3(r)-r^2$ mod 5 | 0 | 0 | 3 | 0 | 1 |

Consequently the marked term counts, where the digit differs from $n^2\bmod 10$, are **exactly** the base-five words with last digit 2 or 4 and **no 2 anywhere to its left**. Leading zeros do no harm. For $0\le n<5^{k+1}$ this gives exactly $2\cdot4^k$ exceptions. Equivalently the same count holds for $1\le n\le5^{k+1}$. Their counting exponent is $\log_5 4$, so their natural density is zero. Bounding by the next power of five proves this between complete blocks too.

There are infinitely many exceptions, for example $5^k+2$ for $k\ge1$. An eventually periodic sequence that agrees with a periodic one with density one must eventually agree everywhere. Apply this to the indicator of exceptions to prove **no eventual period**. The density of each residue is the frequency of that residue among squares modulo ten.

Even the four zero-frequency residues occur infinitely often. Take $r=2$. The pairs $(m\bmod 2,F_3(m)\bmod5)$ with no base-five 2 realize all of $\mathbb Z/2\times\mathbb F_5^\times$. A base-five 1 contributes $(1,3)$ and a 3 contributes $(1,4)$, generating the group. Concatenation adds parity and multiplies weights. Trailing zeros in $m$ preserve both. Thus the $r=2$ branch realizes every residue except those congruent to 4 modulo 5, and the latter are already ordinary squares.

A further curiosity. Just one word of scale is repeated in each of four subintervals and erased in the fifth. The sign and size of its difference from the square are multiplied modulo five by the corresponding weights $1,3,0,4,1$. Four repeated copies on the page arise even though there are three physical axes.

## Decimal, four axes

| $r$ | 0 | 1 | 2 | 3 | 4 |
|---|---:|---:|---:|---:|---:|
| $F_4(r)$ mod 5 | 1 | 4 | 2 | 3 | 1 |
| $C_4(r)$, exact | 0 | 1 | 8 | 117 | 4672 |
| $C_4(r)-r^3$ mod 5 | 0 | 0 | 0 | 0 | 3 |

There is no zero weight. For $n\not\equiv4\pmod5$ the digit is $n^3\bmod 10$. For $n=5m+4$, the residue modulo five is $4+3F_4(m)$, which can never be 4. This proves the complete exclusion of 4 and 9. For $n=4$ the centre is 4672, so its digit is 2. For $n=14$ the weight is 2 and the residue modulo five is 0, so the digit is 0.

**Even sampling on a fixed arithmetic progression cannot freeze the exceptional branch.** On any infinite arithmetic progression of $m$, the weights $F_4(m)$ are equally distributed on $1,2,3,4$. To see this, write each weight as $2^{h(m)}$ modulo five, adding the digit scores $h(0),\dots,h(4)=0,2,1,3,0$ modulo four. For a nontrivial fourth root $\omega$ of unity and real $\theta$,
$$
 \left|\sum_{r=0}^4 \omega^{h(r)}e^{2\pi i r\theta}\right|\le \rho<5.
$$
Equality with 5 would require the five terms to agree. The first two force $e^{2\pi i\theta}=\omega^{-2}$, the third then forces $\omega=1$. Compactness gives a uniform bound, and we can take $1<\rho<5$. In an aligned block of $5^k$ consecutive integers the weighted sum over $m$ factors over digits, so its magnitude is at most $\rho^k$. Decompose a prefix into at most four aligned blocks of each size to get $o(N)$ for length $N$. A finite Fourier sum imposes any fixed residue class on $m$. Orthogonality of the four characters now yields the claim.

Each of the eight ordinary last-digit classes of $n$ contributes frequency $1/10$ to its distinct cube. The two remaining classes ($4,9$) each distribute $1/10$ among four permissible digits of their parity. Each of the eight allowed residues therefore has frequency $1/8$.

**Best periodic prediction.** A fixed periodic predictor can be right on at most $4/5+(1/5)(1/4)=17/20$ of all cutoffs. Refine its period by 10 and apply the progression result on the two exceptional classes. The bound is attained by using the cubes elsewhere and any fixed allowed digit of the right parity in each exceptional class. This separates four dimensions from three even if one tolerates errors of density zero.

![Endpoint weights at 15,625 successive values of m](weights.png)

The chart folds the sequence into 125 columns. Its axes index **lengths**. They are separate from the positions in an MDN. Each colour is the weight of the high block. At the plotted cutoffs the correction to the square or cube vanishes exactly on grey squares.

## How high can the centre count the axes?

For each prime $p$,

$$
 C_{d+p}(n)\equiv n C_d(n)\pmod p,\qquad F_{d+p}(n)\equiv F_d(n)\pmod p. \tag{3}
$$

Rotate $p$ of the axis labels, including the names of their senders and recipients. Nonfixed orbits have size $p$. Fixed words from outside the cycle cannot name an axis in it. By conservation the cycle sends nothing outside either. On its axes one word of length $t$ over $p-1$ letters determines the other words by rotation. Each axis receives exactly $t$ letters. The signed count is $(-1)^{pt}(p-1)^t\equiv1\pmod p$. Sum over $t<n$ for the first formula, or hold it fixed for the second. The empty product has count 1, and one isolated axis permits only an empty word.

Thus in decimal $C_d(n)$ always has the parity of $n$. For $d=5a+j$, modulo five use $n^a$ times the entry below.

| $j$ | 0 | 1 | 2 | 3 | 4 |
|---|---:|---:|---:|---:|---:|
| Factor | 1 | 1 | $n$ | $C_3(n)$ | $C_4(n)$ |

Consequently the original clock returns in dimensions 5 and 6. The centre digit repeats under **adding 20 axes** for every $d\ge2$. If $5\mid n$, use (2) to handle $a=0$ before applying Fermat's theorem for the other inputs. This is about one cell. The underlying grids have changed dimension.

## A counting proof of the generating function

Start with arrangements of $a_i$ copies of each letter into ordered blocks of lengths $a_i$. Forbid each block's own letter by inclusion-exclusion. After choosing $k_i$ positions left unforced in each block, there are $(\sum k_i)!/\prod k_i!$ ways to fill them. The sign of inclusion-exclusion times the word sign is $(-1)^{\sum k_i}$. Thus
$$
 A(\mathbf a)=\sum_{0\le k_i\le a_i} (\sum k_i)!\prod_i\frac{(-1)^{k_i}}{k_i!}\binom{a_i}{k_i}.
$$
Sum against $\mathbf z^{\mathbf a}$ using $\sum_{a\ge k}\binom ak z^a=z^k/(1-z)^{k+1}$. Group by $\sum k_i$ and apply the multinomial theorem and then the geometric series. The result is precisely $1/D$. This proof also gives a way to compute the tables with small integers, and a [second reading using Laguerre polynomials](laguerre.md).

# How much of a fraxis display is occupied?

Count the cells that show a nonzero digit when a decimal is entered on one fraxis and carried into the digits −4 through 5. Every rational input occupies a proportion tending to **zero**. For almost every input chosen by independent uniform decimal digits, the lower limiting proportion is **at least 31/40**. For a repeating decimal we can also give the growth rate of the count from the factorization of its denominator.

![Fraxis displays of one third, one ninth, one twenty-first, and a pseudorandom prefix](figures/support_growth.png)

Place increases to the right and row increases upward. Each rational panel shows the limit digits. The last panel shows the direct finite carry sweep of a reproducible 240-digit pseudorandom prefix. Its 90.4% occupancy is one finite observation. The probability statement below concerns infinite streams.

## The square being counted

Write $s=m-1\ge0$ for the decimal place counted from zero, and $i\ge0$ for the row. Their grid position on the X fraxis is $(-s-1-i,i)$. The Y fraxis gives the transposed picture. Let $D(N)$ count occupied cells with $0\le s,i<N$. First take the finite-prefix limit at each cell, then increase $N$. Counting uses positions and digits only.

| Input | Growth of $D(N)$, up to constant factors | Occupied in an 81 × 81 square |
|---|---|---:|
| 1/3 | $N^{d_3}$ | 1,296 |
| 1/9 | $N^{d_3}\log N$ | 2,943 |
| 1/21 | $N^{d_7}$ | 3,370 |

Here $d_3=\log_3 6\approx1.63093$ and $d_7=\log_7 28\approx1.71241$. Changing 3 to 9 makes the picture thicker by a factor of order $\log N$. Changing 3 to 21 changes the exponent itself. These are growth exponents for occupied lattice cells in expanding squares.

## 1. Finite entries select the branch at 0.555…

Let $\tau_m=0.d_md_{m+1}\ldots$ be the ordinary decimal tail. In row zero each cell has a single incoming carry. For a general supported base $b$ and lowest digit $\ell<0$, its outgoing integer carry for a prefix ending at $K$ is

$$
h_K(m,0)=\left\lfloor\sum_{j=m}^K(d_j-\ell)b^{m-1-j}\right\rfloor .
$$

Indeed, the row recurrence takes the floor of $(d_m-\ell+h_K(m+1,0))/b$, starting at zero. Nested floors combine since $d_m-\ell$ is an integer. The sum increases strictly to $\tau_m-\ell/(b-1)$, so the selected carry is

$$
h(m,0)=\left\lceil\tau_m-\frac{\ell}{b-1}\right\rceil-1 .
$$

For $5/9$ the shifted tail is exactly 1. Every finite row-zero carry is zero on the run of fives, and the row displays +5. An incoming carry of one at the far boundary would select −4 throughout that run. The project truncates with incoming carry zero.

This settles row zero at each fixed place for every stream. For a rational input, each higher row $i>0$ contains arbitrarily distant places with $q\mid\binom{s+i}{i}$, where $q$ is the original reduced denominator. For example take $s+i$ a large multiple of $qi$ and use $\binom{s+i}{i}=(s+i)\binom{s+i-1}{i-1}/i$. There the limiting share is an integer. The finite residual bounds below force the integer carry to settle to that share once the prefix is sufficiently long. To settle a given cell, start from one such place farther along its row and sweep back. The finitely many feeding cells in the row below have already settled by induction. This proves existence for **every rational**, including all decimal tails ending in fives. The two-dimensional residual argument and the cellwise notion of convergence are developed in [the carry proofs, §§1–4](PROOFS.md).

## 2. A visible digit lies within bounded distance of each surviving residue

Set $c_{s,i}=(-1)^i\binom{s+i}{i}$. The integer carry out of a cell is its share $c_{s,i}\tau_{s+1}$ plus a residual $\epsilon_{s,i}$. The local carry identities give

$$
-5/8\le\epsilon_{s,i}\le1/2,\qquad
g_{s,i}=\epsilon_{s+1,i}+\epsilon_{s+1,i-1}-10\epsilon_{s,i},
\qquad \epsilon_{s,-1}=0 .
$$

Here $g$ is the displayed digit. The same bounds and identity hold with truncated tails and finite carries. They follow by subtracting the share recurrence from the carry recurrence and using the digit bounds. [Derivation, §2](PROOFS.md)

Take a reduced rational with denominator coprime to ten, $q>1$. Every decimal tail has the same reduced denominator. Thus $\epsilon_{s,i}=0$ exactly where $q\mid c_{s,i}$. In one direction the residual is then an integer in an interval containing only the integer zero. In the other direction a zero residual makes the share integral. Every nonzero residual has magnitude at least $1/q$.

Call the cells where $q\nmid c_{s,i}$ the Pascal support. The following two inclusions transfer counts to the carried display.

1. Every nonzero digit has a Pascal support cell at the cell itself or at one of its two feeding cells. This follows directly from the identity for $g$.
2. From every Pascal support cell, a nonzero digit can be reached in at most $L-1$ steps toward its feeding cells, where $L\ge1$ is any integer with $(5/8)5^{-L}<1/q$. In fact, if all digits at distances zero through $L-1$ vanish, iterating the identity bounds the original residual by $(5/8)(2/10)^L$. Below row zero the missing terms contribute zero. The bound contradicts $|\epsilon|\ge1/q$.

For sevenths one can take $L=1$, so each surviving residue already gives a nonzero digit at that very cell. For ninths one needs at most one step. In the 1/9 panel, $(s,i)=(2,12)$ has signed residue 1 and digit 0, while $(8,4)$ has residue 0 and digit −1. Carrying can both erase and create individual pixels.

Write $S(N)$ for the number of Pascal support cells in the square. The first inclusion gives $D(N)\le3S(N+1)$. The second gives $S(N-L)\le L(L+1)D(N)/2$ for $N>L$, since a witness digit can serve at most $1+2+\cdots+L$ starting cells. The distance bound depends only on the denominator. It transfers the growth law at arbitrarily large scales.

## 3. Which factor of the denominator sets the exponent?

Factor the reduced denominator as $2^u5^v q$, with $q$ coprime to ten. After at most $\max(u,v)$ decimal places all tails have reduced denominator $q$. The omitted columns contain at most $O(N)$ cells in our square. If $q=1$, all later tails and digits vanish, so $D(N)=O(N)$.

**Counting theorem.** When $q>1$, let $p$ be its largest prime factor and $e$ the exponent of that factor in $q$. Then

$$
D(N)=\Theta\!\left(N^{d_p}(\log N)^{e-1}\right),
\qquad d_p=\log_p\!\left(\frac{p(p+1)}2\right).
$$

The constants may depend on the fraction. Every $d_p$ lies strictly between 1 and 2, so the initial columns make no difference and $D(N)/N^2\to0$.

**Proof for a prime power.** In a square of side $p^k$, write $s,i$ in base $p$ with $k$ digits each. Kummer’s theorem says the exponent of $p$ in $\binom{s+i}{i}$ is the number of outgoing carries when those digit strings are added, including a carry out of the top digit. Thus the coefficient survives modulo $p^e$ exactly when there are fewer than $e$ carries. Kummer’s counting interpretation has long been used for Pascal’s triangle. [Rowland, *The number of nonzero binomial coefficients modulo prime powers*](https://arxiv.org/abs/1001.1783)

Let $A=p(p+1)/2$, $B=p(p-1)/2$. At a single place, the incoming and outgoing carries agree for $A$ digit pairs and switch for $B$ digit pairs, with the incoming state fixed. The initial state is zero. For a prescribed string with $j$ ones there are at most $2j$ switches, so the number of realizations is between $(B/A)^{2j}A^k$ and $A^k$. There are $\binom{k}{j}$ strings. Summing over $0\le j<e$ gives $\Theta(k^{e-1}A^k)$ for fixed $e$. At intermediate square sizes monotonicity between successive powers of $p$ yields the same growth law in $N$.

For example the raw support modulo 9 in a square of side $3^k$ has exactly $6^k(k+5)/4$ cells for $k\ge1$. A single carry at the last digit requires one switch. A single carry at any earlier digit requires two. At side 81 this gives 2,916 raw cells and the carried picture has 2,943 occupied cells.

**Composite denominators.** A coefficient survives modulo $q$ precisely when it survives modulo at least one of the full prime powers dividing $q$. The union count lies between the maximum and sum of their counts. The exponent $d_p$ increases strictly with $p$. Indeed $d_p=1+f(\log p)/\log p$, where $f(t)=\log((e^t+1)/2)$ is strictly convex and $f(0)=0$. Hence the largest prime wins even against fixed powers of the logarithm. The two local bounds in §2 now give the asserted count for the display itself, also after omitting the fixed initial strip.

Pascal divisibility fractals, including their prime-power structure, are classical. The step particular to the MDN is the bounded-distance comparison after signed carrying. For composite denominators the conclusion concerns occupied-cell counts in expanding squares. [von Haeseler, Peitgen and Skordev, *Pascal’s triangle, dynamical systems and attractors*](https://doi.org/10.1017/S0143385700006908)

## 4. Almost every digit stream has positive occupied density

**Theorem.** Choose the decimal input $\alpha$ uniformly in $[0,1)$, equivalently by independent uniform decimal digits. With probability one its cellwise limit exists and

$$
\liminf_{N\to\infty}D(N)/N^2\ \ge\ 31/40.
$$

**Proof.** The rowwise metric result already gives simultaneous existence at every cell almost surely. To count in expanding squares we also need a two-dimensional distribution statement. [Existence, Theorem 5](PROOFS.md)

The fractional part of the residual equals the fractional part of $n_{s,i}\alpha$, where $n_{s,i}=-c_{s,i}10^s$ is an integer. In a fixed row the magnitudes of these integers increase strictly with $s$. Thus each particular integer occurs at most $N$ times in the square of $N^2$ cells. For any fixed nonzero integer $h$, average $\exp(2\pi\mathrm{i}h n_{s,i}\alpha)$ over that square. Integrating its squared modulus over $\alpha$ counts pairs of equal frequencies divided by $N^4$, at most $N^3/N^4=1/N$. Along $N=j^2$ these integrals are summable, so the averages tend to zero almost surely. The fraction of cells added between squares of side $j^2$ and $(j+1)^2$ tends to zero. The conclusion extends to all $N$ and simultaneously to all nonzero integer $h$. By Weyl’s criterion the residual fractional parts are uniformly distributed on the unit circle in these squares.

A zero digit requires $10\epsilon_{s,i}=\epsilon_{s+1,i}+\epsilon_{s+1,i-1}$, hence $-1/8\le\epsilon_{s,i}\le1/10$. This interval occupies length $9/40$ on the circle. Uniform distribution puts at most that limiting proportion of cells at zero, giving the stated lower bound. The exact typical frequency is $9/10$, with every digit equally frequent: [proof](TYPICAL.md). The occupied density of a named irrational such as $\sqrt2-1$ remains open.

## Reproduce

From the repository root run

```bash
python3 -m unittest discover -s research/fraction_fractals -v
python3 research/fraction_fractals/make_support_figure.py
python3 research/fraction_fractals/backend_check.py
```

The tests compare the branch selection and local support bounds with complete finite Python carry sweeps, enumerate prime-power square counts, and check the zero-digit constraint using exact integers. The existing C++ probe also agreed on both fraxes for 5/9, 1/18, 7/45, 1/21 and 1/49 at 24 decimal places and depth 29. Those ten additional cases matched the full model grids and all 4,110 sampled interior digits. These finite checks exercise the arithmetic used in the proofs.

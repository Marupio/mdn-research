# When does a whole number run out of digits?

Put eight units at the origin. In ordinary binary this gives a single 1 in the fourth place. With two forward directions it gives a finite pattern of eight 1s. With three forward directions it produces nine new 1s on every layer from layer three onward. After every three layers the entire incoming pattern reappears one place farther along each axis. There is no finite grid of binary digits anywhere on the integer lattice that represents this eight.

![Four triangular sections show the complete incoming pattern returning after three layers.](binary_eight.png)

This is a statement about the digit displays of an MDN. The original eight units at the origin are a perfectly good finite entry. Each finite stage, including its advancing boundary, represents exactly the same number.

The [three-fraction experiment](triple_fractions.md) reaches this same travelling front by multiplying directional X, Y and Z half entries. It classifies every finite triple of cutoff lengths under signed binary carrying and follows the front across the unity planes $x=0$, $y=0$ and $z=0$.

## The binary classification

Start with a nonnegative integer $N$ at the origin. At a site with two units available, keep any remainder and send one unit to each of the $d$ forward neighbours for each pair. A layer consists of the sites whose coordinates sum to $n$. The **frontier** is the full grid of amounts arriving on that layer before its carries.

| Directions | Finishes with finite binary digits | Eventually translates periodically | Frontier grows exponentially |
|---|---|---|---|
| 1 or 2 | Every $N$ | None | None |
| 3 | 0–7 | 8–11 | 12 and above |
| 4 | 0–3 | 4–7 | 8 and above |
| 5 or more | 0–3 | None | 4 and above |

For the third column, an entire nonempty frontier recurs after translation by one cell in each direction. For the fourth, the total units **on the incoming frontier** divided by $(d/2)^n$ tends to a strictly positive constant. These counts describe where carries are going. They assign no magnitude to the MDN.

For every exponentially growing finite nonnegative input in three dimensions, the smallest occupied coordinate on layer $n$ grows on the order of $\log\log n$ along each axis. [Face-retreat proof and finite checks](face_retreat.md)

One arithmetic consequence is visible before any large calculation. In three directions, four has a finite standard display. Adding that display to itself gives eight, which has none. The class of numbers admitting finite binary digit displays already fails closure under addition. The ring of finite integer grids modulo carries continues to support addition.

## Definitions and the boundary

Fix $b\ge2$ and $d\ge1$. A finite entry $g$ assigns integers to finitely many sites of $\mathbb Z^d$. A forward carry at $x$ subtracts $b$ there and adds one at each $x+e_i$. A **legal** forward carry requires at least $b$ units at the source. Finite carry equivalence allows both directions. A standard digit lies in $0,\ldots,b-1$. The termination theorem below concerns entries with nonnegative coefficients.

Let $A_n(x)$ be the incoming amount at $x$ on layer $n$, including any initial entry there. The sweep sets

$$
q_n(x)=\lfloor A_n(x)/b\rfloor,\qquad s_n(x)=A_n(x)-bq_n(x).
$$

The next incoming amount equals the original amount there plus the sum of the $q_n$'s at its parents. Beyond the initial support this gives the layer map $T(A)(x)=\sum_i\lfloor A(x-e_i)/b\rfloor$. It is monotone, translation invariant, and superadditive on nonnegative arrays by the corresponding facts about integer division. All sites below a processed cutoff keep their settled digits. The complete boundary on the next layer and any unprocessed original entries stay in the grid.

**Uniqueness and obstruction.** If any finite standard-digit grid equivalent to the input exists, the sweep produces it and ends. Indeed, record the net signed carries of any finite path as $h(x)$. Its target digit is $g(x)+\sum_i h(x-e_i)-b h(x)$. Below the finite supports of the starting grid, the target and the carries, all three vanish. Induction on total degree then forces $h(x)$ to be the Euclidean quotient of $g(x)+\sum_i h(x-e_i)$ by $b$ at every site, with the target as its remainder. For nonnegative input this is exactly the legal sweep. Consequently allowing negative coordinates, signed intermediate digits or inverse carries cannot give any of the nonterminating entries a finite standard-digit display. This argument imposes no digit restriction on other representatives.

**Signed displays.** There is a stronger obstruction. For any nonnegative finite input whose sweep never stops, **no finite equivalent grid can have all digits at most $b-1$**, even if negative digits have no lower bound. Suppose such a target $t$ and a finite net-carry array $h$ exist. Let $q(x)$ be the legal sweep's total firings at $x$. Start below the supports and induct over total coordinate. If $h$ dominates $q$ at all parents of $x$, then $g(x)+\sum_i h(x-e_i)$ is at least the sweep input $u=g(x)+\sum_i q(x-e_i)$. Since $bh(x)=g(x)+\sum_i h(x-e_i)-t(x)$ and $t(x)\le b-1$, integrality gives $h(x)\ge\lceil (u-b+1)/b\rceil=\lfloor u/b\rfloor=q(x)$. Thus every finite candidate would have to fire at every site where the infinite sweep fires, a contradiction. At each individual site the quotient is finite, so infinitely many firings require infinitely many sites. In particular the three-axis eight has no finite display even with digits $-1,0,1$.

## When every finite nonnegative entry stabilizes

**Theorem.** Every finite nonnegative entry stabilizes in base $b$ precisely for $d\le b$.

*Fewer directions than the base.* Every firing reduces the total number of units in the whole current finite entry by $b-d>0$. Some legal sweeps may thus be long, but all are finite.

*As many directions as the base.* Above the last initial layer, write $M_n=\sum_x A_n(x)$ and $D_n=\sum_x s_n(x)$. Here $M_{n+1}=M_n-D_n$, so the nonnegative integer counts eventually stay constant. Suppose that constant were positive. All later settled digits would be zero and every arriving coefficient divisible by $b$. Choose the lexicographically largest occupied site $x$ on such a layer. Its child $x+e_1$ is the next lexicographically largest site. Any other parent of that child would have first coordinate $x_1+1$ and would be larger than $x$. Its amount is therefore exactly $A_n(x)/b$. Repeating along this leading edge forces a positive integer to be divisible by every power of $b$, which is impossible. The frontier becomes empty.

*More directions than the base.* Consider a single origin pile. Put $r=b/d<1$. The layer counts satisfy

$$
M_{n+1}=(M_n-D_n)/r,\qquad
0\le D_n\le(b-1)\binom{n+d-1}{d-1}.
$$

The second inequality counts all possible sites on the nonnegative layer. Define its remaining **capacity** as

$$
K_n=(b-1)\sum_{j\ge0}r^j\binom{n+j+d-1}{d-1}.
$$

The geometric factors are a bookkeeping device for frontier units. In particular $K_0=(b-1)(1-r)^{-d}$. If $M_n>K_n$ at any one layer, iteration gives $r^k M_{n+k}\ge M_n-K_n>0$ for all $k$. Also $r^nM_n$ decreases weakly to a limit $L$, since $D_n\ge0$. The strict inequality gives $L>0$, so $M_t\sim L(d/b)^t$. Any integer seed exceeding $K_0$ is enough. This proves the other direction and supplies a finite certificate of exponential growth.

For exact calculation, Vandermonde's binomial identity and $\sum_{j\ge0}\binom{j}{k} r^j=r^k/(1-r)^{k+1}$ give

$$
K_n=(b-1)\sum_{k=0}^{d-1}
\binom{n+d-1}{d-1-k}\frac{r^k}{(1-r)^{k+1}}.
$$

For fixed $d,b$, this is a polynomial in $n$ of degree $d-1$. In the translating examples $r^nM_n\to0$, even though the boundary never vanishes. Finite stabilization and a vanishing weighted limit are different tests.

## Certificates for the binary table

The rows below refer to exact applications of the layer rule. Every threshold follows from a short finite computation and an induction. The prototype and its independent legal-firing check reproduce these computations.

**Three directions.** Seed 7 has successive frontier totals $7,9,9,9,3,0$. Monotonicity settles every smaller seed. Seeds 8 through 11 all have the same frontier by layer two. For eight, the following table gives the value at every coordinate permutation of each displayed triple. All unlisted sites are empty.

| Layer | Orbit representatives with their incoming amounts |
|---|---|
| 3 | $(3,0,0)\mapsto1,\ (2,1,0)\mapsto3,\ (1,1,1)\mapsto6$ |
| 4 | $(3,1,0)\mapsto1,\ (2,2,0)\mapsto2,\ (2,1,1)\mapsto5$ |
| 5 | $(3,2,0)\mapsto1,\ (3,1,1)\mapsto2,\ (2,2,1)\mapsto5$ |
| 6 | $(4,1,1)\mapsto1,\ (3,2,1)\mapsto3,\ (2,2,2)\mapsto6$ |

Layer six is layer three shifted by $(1,1,1)$. Translation invariance repeats the cycle forever. On each of its three layers the frontier totals 27 and exactly nine sites have an odd incoming amount. Those nine sites keep a digit 1. Seed 12 has frontier totals through layer eleven of $12,18,27,36,48,72,90,111,135,198,273,378$. Here $K_{11}=324$, proving exponential growth for twelve and all larger seeds.

The three-axis cycle has a finite arithmetic certificate. Let $P$ be the grid of 27 permanent ones left on layers 3, 4 and 5. Layers below 3 leave no ones, so the layer-3 frontier represents eight. The layer-6 frontier is its translate by $T=XYZ$. Keeping all terms gives the finite identity $8=P+8T$. Iterating it gives $8=P(1+T+\cdots+T^{k-1})+8T^k$. This recovers every repeated block while retaining the one finite shifted entry for all further work.

**Four directions.** Seeds up to three end after at most one firing. For four, layer one has two units at each $e_i$. Layer two has one at each $2e_i$ and two at each $e_i+e_j$ for $i<j$. Layer three has one at each permutation of $(2,1,0,0)$ and three at each permutation of $(1,1,1,0)$. Layer four has one at each permutation of $(2,1,1,0)$ and four at $(1,1,1,1)$. Layer five is exactly layer one shifted by $(1,1,1,1)$. All seeds 4–7 coincide by layer two. Seed eight has frontier totals $8,16,32,64,96,144,240,400$. Since $K_7=352$, every seed from eight upwards grows exponentially.

**Five or more directions.** Seeds up to three again finish immediately or after one firing. Track the squarefree positions on a chosen five-axis face, meaning the entries with $k$ coordinates equal to 1 and the others equal to zero. For seed 4 call their common incoming amount $a_k$. Every such position has exactly $k$ contributing parents, giving $a_0=4, a_k=k\lfloor a_{k-1}/2\rfloor$. The first six amounts are $4,2,2,3,4,10$. After five layers one cell holds at least two new piles of four. By translation invariance, monotonicity and superadditivity, after $5j$ layers the position with $j$ in each of these five coordinates has at least $4\cdot2^j$ units. Other dimensions cannot send back into this face. This exponential lower bound eventually exceeds the polynomial $K_{5j}$ for each fixed $d\ge5$, proving the full claimed rate $d/2$. Monotonicity extends it to every larger seed.

## Context and reproducibility

Inagaki, Khovanova and Luo study the same directed two-dimensional lattice with binary, conservative carries and power-of-two input. Bond and Levine develop order independence in abelian networks, and identify a spectral halting criterion for finite networks. Here the lattice is infinite, its diagonals are directed, and $d>b$ creates units at each firing. The results above are direct proofs for this model. No priority claim is made. [Inagaki, Khovanova and Luo](https://arxiv.org/abs/2601.09125) · [Bond and Levine I](https://doi.org/10.1137/15M1030984) · [Bond and Levine II](https://arxiv.org/abs/1409.0169)

Run from the repository root with Python 3. The numerical prototype uses only the standard library. The optional figure uses Matplotlib.

```bash
python3 research/carry_geometry/carries.py
python3 -m unittest discover -s research/carry_geometry -v
python3 research/carry_geometry/draw_front.py
```

Seven tests include an explicit signed carry certificate for the 27 ones, random-order one-at-a-time firings on 20 inputs with every boundary cell retained, exact cycle and growth certificates, and comparisons against the existing C++ two-axis probe for 24 whole-number inputs across four bases. If the local probe is absent, that last test reports a skip. Its build instructions are in the [backend regression guide](../../tests/README.md). The higher-dimensional results have a Python prototype and finite certificates. The binary classification applies to origin integers. Determining which arbitrary finite inputs translate, grow, or have a different infinite evolution is open here, as are exact integer thresholds for other supercritical bases.

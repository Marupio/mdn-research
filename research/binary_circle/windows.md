# How long can a false circle point survive?

[Start with the two neighbouring digits](README.md) · [Try it](circle.html) · [Rotations and readings](rotations.md)

Fix the first $n$ layers of two forward binary MDNs. Let later layers be free. **If the pair can pass the circle equation on layers 0 through $2n-2$, those original $n$ layers admit a genuine infinite continuation.** For $n\ge2$ in at least two directions, shortening the test by one layer fails. We can decide the question much faster by a parity test on the original digits.

All results below are arguments for the stated model, with [finite checks](checks.txt). They await independent review.

## Set-up and two uses of parity

A depth $n$ window contains layers $0,\ldots,n-1$. Write $S=X_1+\cdots+X_d$. We carry $2=S$ at every position. In an exact finite computation the discrepancy includes the entire unswept boundary. Passing a window only asks whether its settled digits vanish there.

The [forward window theorem](../forward_completion/README.md) gives unique binary digits and the ring
$$
R=\mathbb Z_2[[x_1,\ldots,x_{d-1}]],\qquad
\mathfrak m=(2,x_1,\ldots,x_{d-1}).
$$
Here $\mathbb Z_2$ consists of compatible residues modulo successive powers of two. Eliminate $X_d=2-\sum_{i<d}x_i$ as a bookkeeping step. A zero window means membership in $\mathfrak m^n$. The order of a nonzero grid is its first occupied layer. Two elementary facts do most of the work.

1. **First layer of a product.** On its earliest possible layer a product is ordinary polynomial multiplication of the two leading layers over the two-element field. Pairs carry to later layers. The product of two nonzero polynomials stays nonzero, hence orders add. In particular multiplying by 2 sends a leading pattern $P$ to $SP$ one layer later. Here the $d$ position symbols are independent on a single layer.
2. **Divisibility by 2.** For a different test, discard multiples of 2 in the whole ring. Now $S=0$ and the quotient is $\mathbb F_2[[x_1,\ldots,x_{d-1}]]$. Each homogeneous layer can be tested separately by replacing $X_d$ by the sum of the other steps. It disappears precisely when its polynomial is divisible by $S$ over $\mathbb F_2$. In the plane this means even parity of the layer. In space it is stronger, for instance $X+Y$ has even parity but fails for $S=X+Y+Z$.

Thus divisibility by 2 is more restrictive than a zero origin digit. This is the distinction behind the half-angle examples.

## The exact deadline

Take the settled $n$-layer prefixes $A,B$, provisionally filling the outside with zeros. Set $F=A^2+B^2-1$. Define the deadline to be the first layer through which **no** extension can pass, or infinity if some extension works forever.

* Sweep $F$ through layer $n$ inclusive. If a digit survives, the first such layer is the deadline.
* Otherwise look on layers $1\le k<n$ for the first layer of $A+B$ that fails divisibility by $S$ over $\mathbb F_2$. Use the cellwise sum modulo two. The deadline is $2k$.
* If there is no such layer, the deadline is infinity.

**Proof.** Changes starting on layer $n$ alter the error only from layer $n+1$ onward, since the cross terms have a factor of 2 and $2n\ge n+1$. A passing origin has one 1. Swap the coordinates if needed so $A$ has it.

Modulo 2 in the whole ring,
$$
\overline{F}=(\overline A+\overline B-1)^2 .
$$
If there is a first bad layer $k$, the first nonzero layer of this square is $2k$. No later choice can remove it. In particular $2k\ge n+1$ after the first test passes.

Suppose layers through $j$ of $F$ are clear and we are ready to choose layer $j\ge n$ of the coordinates, with $j\ge2$. Adding patterns $P,Q$ there changes layer $j+1$ of $F$ by
$$
SP .
$$
Indeed $A$ has origin 1, $B$ has origin 0, and $2j>j+1$. To clear layer $j+1$ we need its current pattern to be divisible by $S$. This is true before $2k$ by the square identity, since all preceding error layers have vanished. Division by $S$ gives the unique $P$. The pattern $Q$ is free. This reaches layer $2k-1$ when $k$ is finite. When no bad layer is present, choose $Q=P$ at each new layer, keeping the sum zero there modulo 2. Induction continues forever. At depth 1 each passing origin already has a compass point as an extension. This proves the rule.

The latest finite deadline is $2n-2$ for $d,n\ge2$, attained by $(1,X_1^{n-1})$. At $n=2$ it fails at the first extra test. In the plane at $n=5$, for instance, a prefix surviving layer 5 may first fail on layer 6 or 8, never 7. The rule gives the best possible continuation, not the outcome of every choice of later digits.

Equivalently the least exponent $\beta(n)$ such that $F\in\mathfrak m^{\beta(n)}$ guarantees an exact solution congruent to the given pair modulo $\mathfrak m^n$ is $2n-1$ for $d\ge2$. This is an **Artin function** in the convention just stated. For background see [Rond, *Artin Approximation*, §3](https://arxiv.org/pdf/1506.04717). At $d=1$ all positive-degree patterns are divisible by $S$ and $n+1$ suffices. It is sharp for $n\ge2$, witnessed by $(1+2^{n-1},0)$ for $n\ge3$ and $(1,2)$ for $n=2$.

## Write one coordinate freely

To see exactly which digits may be left blank, take an exact point with A origin 1. Modulo 2 the square identity forces $A+B=1$. Write $A+B=1+2C$ in $R$. The equation gives
$$
AB=2C(1+C).
$$
Since A is invertible, B is twice a grid. Thus $A=1+2D,\ B=2T$, and the equation becomes
$$
D+D^2=-T^2 .
$$
Reduction at the origin forces $T$ to have zero origin. Therefore B has zeros on layers 0 and 1. The two choices of origin for D distinguish the branches near $+1$ and $-1$.

Conversely choose any B with layers 0 and 1 zero and every later layer divisible by $S$ over $\mathbb F_2$. Write $B=2T$. For the branch near $+1$, start $D=0$ and iterate $D\gets -T^2-D^2$. On zero-origin grids each update gains at least one layer of agreement between two inputs, by factoring the difference of squares. The limit exists and is unique in that branch. The other root is $-1-D$, which negates A and keeps B. This proves the rule even if all remaining B digits are fixed in advance.

For a finite prefix, any permitted choices on B can be extended by zero layers. The A digits up to that cutoff are independent of the later choice of B. More precisely, if two such B grids agree below layer $r\ge2$, their T grids agree below $r-1$, their squares agree below $r$, and the corresponding D grids in the same branch agree below $r$ since $1+D+D'$ is a unit. Thus A agrees below $r+1$. This is why [the implementation](circle.py) can compute each next A layer without guessing future B digits.

If B first changes from zero on layer $r$ with leading pattern $SP$, then $T$ starts with $P$ on layer $r-1$. The first layer of $A-1$ on the positive branch is **$SP^2$ on layer $2r-1$**. Squaring in characteristic two doubles every displacement in $P$. For a neighbouring pair this predicts the precise two cells of the reply.

## Counting points

Let $L_j=\binom{j+d-1}{d-1}$ be the number of sites on layer $j$. The possible patterns $SP$ form a space with $L_{j-1}$ free bits. In particular the binary plane has one constraint per layer. More generally any one full face of a layer is recoverable from the remaining digits, since the face polynomial is the unique correction after eliminating its step modulo 2.

For $n\ge2$ the numbers $P_n$ of genuine prefixes, $E_n$ passing one extra layer, and $N_n$ passing just the requested test (including longer survivors) are
$$
P_n=4\cdot2^{\sum_{j=1}^{n-2} L_j},\qquad
E_n=P_n\,2^{L_{n-1}-L_{\lfloor n/2\rfloor}},\qquad
N_n=E_{n-1}\,2^{2L_{n-1}} .
$$
All three counts start at 2 for $n=1$.

The first formula chooses the compass branch, then each permitted B pattern. For the second, passing through layer 2 forces $B_1=0$ and $A_1=0$ or $S$ after the origin swap. Indeed $SA_1+A_1^2+B_1^2=0$ forces all coefficients of $A_1$ equal by the mixed terms, then $B_1=0$ by the squares. For each $j=2,\ldots,n-1$ the new $A_j$ is forced by the preceding layers if the divisibility test succeeds. At every $j\le\lfloor n/2\rfloor$ the sum $A_j+B_j$ must pass that test because its square will be visible. This leaves $L_{j-1}$ choices of free **bits** there. Later $B_j$ have all $L_j$ bits free. These conditions suffice by the same step of the deadline proof. The extra exponents telescope. Finally both last layers are completely free when testing only through $n-1$, which gives $N_n$.

| Depth in two directions | Pass $N_n$ | Pass one farther $E_n$ | Continue forever $P_n$ |
|---:|---:|---:|---:|
| 1 | 2 | 2 | 2 |
| 2 | 32 | 4 | 4 |
| 3 | 256 | 32 | 16 |
| 4 | 8,192 | 256 | 128 |
| 5 | 262,144 | 8,192 | 2,048 |
| 6 | 33,554,432 | 262,144 | 65,536 |

The table uses formulas. The independent matching of squares covered $N_n$ through depth 5 in the plane, and exactly which shorter prefixes occur at each of those depths. Infinity enters via the argument.

## What changes in another base?

In an odd base every passing window extends. At layer $j\ge1$ the change to the next unsettled error is $2(A_0P+B_0Q)$ modulo the base. Since $A_0^2+B_0^2=1$ there, any required correction can be made by taking $(P,Q)$ proportional to $(A_0,B_0)$ cell by cell. The factor 2 is invertible.

In decimal the [forward ring](../forward_completion/README.md) splits into its 2-adic and 5-adic components, preserving each window since $(10,x)$ becomes $(2,x)$ and $(5,x)$ respectively. Thus the 2-component alone can cause a future failure after a passing window. The same sharp $2n-1$ bound holds in at least two directions, using $(1,X_1^{n-1})$ again. To apply the binary test, project the **whole** decimal prefix, eliminate the last step as $10-\sum x_i$, then re-express it in the binary chart. Simply taking the parity of each decimal digit at the same position does not implement this projection.

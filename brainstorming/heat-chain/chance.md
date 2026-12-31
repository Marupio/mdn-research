# A squared sine hiding in the switches

[The two swaps](README.md) · [Arithmetic test](proof.md) · [Exact counts](chance.py) · [Construction checks](shape.py)

The first eight-link walk visits its four heights 1, 3, 3, 1 times. The third visits them 1, 1, 3, 3 times. Both balance with endpoints 0 and 8. **Which shapes do we tend to see on much longer lines?**

Take $N=2^m$ links with endpoints 0 and N. Toss a fair coin independently at each of the $N-1$ switches. Keep only the arrangements that balance exactly in the forward completion. For each kept line draw its walk as in [the experiment](line.html). Count how often it visits each height. A height counts X steps in a basic link difference. The horizontal position in this histogram is height divided by $m$, and the weight is the fraction of links there. No temperature or value of an MDN is being plotted.

**Prediction with proof below, awaiting review.** Almost every kept line needs an infinite solution in the limit. Its histogram spreads across the whole interval with limiting density

$$
2\sin^2(\pi x),\quad 0\le x\le1.
$$

If instead we keep only the finite solutions, the histogram concentrates at the midpoint. With probability tending to one it is precisely Pascal's row of order $m$, normalized by $2^m$. These are probability statements about arrangements, with every chosen word equally likely before filtering. Neither is a statement about random digits inside a site.

A checkable consequence of the two predicted shapes is the fraction of links between heights $m/4$ and $3m/4$. For a typical completed solution the limit is $1/2+1/\pi$, about 82%. For a typical finite solution it is 100%.

![Visit frequencies and the two limiting shapes](visits.png)

The left bars count visits across all feasible 64-link words (teal) and the finite subset (orange). Each line starts its height scale at its own minimum, so the shorter walks leave the higher bins empty. The right curves illustrate the proof. Teal is the limiting density. Orange connects the scaled masses of Pascal row 64, the finite reference at $2^{64}$ links. Neither curve is a measurement at that length. [Regenerate with Matplotlib](plot.py).

## Small counts

| Links | Finite | Infinite only | Fraction finite among those that fit |
|---:|---:|---:|---:|
| 2 | 2 | 0 | 100% |
| 4 | 6 | 0 | 100% |
| 8 | 32 | 20 | 61.54% |
| 16 | 1,192 | 2,138 | 35.80% |
| 32 | 3,740,384 | 14,809,574 | 20.16% |
| 64 | 161,133,954,594,272 | 1,566,534,773,099,194 | 9.33% |

These are exact integer counts with rounded ratios. The sample space at 64 links has $2^{63}$ words. [Code](chance.py) groups them by visit counts. Through 16 links it also checks the full table of visits with first and last heights against direct enumeration. The large-$m$ claims rely on the argument, since even 64 links means only $m=6$.

## Counting given the visits

Normalize the minimum height to zero. This is a bijection between switch words and nearest-neighbour walks with N listed heights, minimum zero. The maximum $r$ cannot exceed $m$ for a compatible line by [the integer criterion](proof.md).

Fix visit counts $c_j>0$ and start and end heights $s,t$. The number of departures at level j is $c_j-[j=t]$, where brackets denote an indicator. At level zero all departures go up. Once we know the number $u_j$ going up from j, the number coming back down from $j+1$ is
$$
v_{j+1}=u_j-[s\le j]+[t\le j].
$$
This is net crossing of a cut. Subtract that down count from the next departure count to continue. Reject impossible counts, including a departure above the top.

List the departures at each height in chronological order. At every height except t the last departure must point toward t. Otherwise returning to t requires a subsequent departure there. These restrictions suffice. Follow the lists from s until stuck. The flow counts force the stop to be t. Unused departures would form a balanced directed graph. If any remain, their last departures point successively toward t, forcing an unused departure at t, a contradiction.

Thus we count by choosing the positions of up steps in each list after reserving the last step where necessary. Multiply the binomial coefficients, then sum over s and t. This is the last-exit method for counting walks with given transitions, related to [Markov type counts](https://www.cs.purdue.edu/homes/spa/papers/aofa10.pdf).

For completion the code groups by span r and the common power $2^k$ removed from the counts. Write $z_j=c_j/2^k$. The constant chart coefficient requires $z_0$ odd. At each index $i=1,\ldots,r$ require
$$
\sum_{j=0}^i (-1)^{i-j}\binom{r-j}{i-j} z_j=0\pmod{2^i}.
$$
These are the chart coefficient tests after expanding $Y=2-X$. Each determines a residue for the next count. The two parity classes each receive half of the N visits. We use $k+r\le m$. This lists each feasible count vector once, with zero routes allowed for an unrealizable vector.

## Probability statement

Let $G_m$ and $F_m$ be the probabilities of a solution in the completion and a finite solution respectively. Natural logarithms give
$$
\log G_m=-(\pi^2/2+o(1))\,N/m^2,\qquad
\log F_m=-(1/2+o(1))\,N/m.
$$
In particular $F_m/G_m\to0$. The same squared-sine limit holds if we explicitly discard finite solutions. Both kinds of success are rare among unfiltered arrangements.

### Why a sine appears

Pad the normalized visit counts $p_j=c_j/N$ with zeros to cover $0,\ldots,m$. Let $A$ be the adjacency matrix of this path, ones immediately above and below the diagonal. Its largest eigenvalue and positive unit eigenvector are
$$
\lambda_m=2\cos\frac{\pi}{m+2},\qquad
f_j=\sqrt{\frac2{m+2}}\sin\frac{(j+1)\pi}{m+2}.
$$
The addition formula checks this, and replacing the angle by its first $m+1$ positive integer multiples gives the full spectrum. This is the ordinary fixed-end difference operator shifted by a constant. The squared eigenvector law is familiar from [maximal entropy walks](https://arxiv.org/abs/0810.4113). The issue here is whether the exact carry constraints let the line come close enough.

For a fixed directed transition table let $q_{ij}$ be the fraction of the $N-1$ transitions from i to j and $\rho_i$ its row sums. Ignoring the last-exit restriction gives a log count at most $(N-1)H$ for a fixed start, where
$$
H=-\sum q_{ij}\log(q_{ij}/\rho_i).
$$
Use zero for terms with zero mass. This follows from the binomial theorem applied to each departure list with probabilities equal to its observed fractions. There are only $\exp(O(m\log N))$ tables including the choice of start.

Replace q by $B=(q+q^\top)/2$ and let $\mu$ be its row sums. Every edge has net crossing bounded by one, so the sum of absolute changes is $O(m/N)$. Also $\|\mu-p\|_1=O(1/N)$ since only endpoint weights change. The change in H is $O(m\log N/N)$ by writing H as joint entropy minus row entropy and using continuity of $-x\log x$ on increments of order $1/N$.

Set $g_i=\sqrt{\mu_i}$. Symmetry of B and concavity of the logarithm yield
$$
H(B)=\sum_{B_{ij}>0}B_{ij}\log\frac{g_i g_j}{B_{ij}}
\le\log(g^\top A g)\le\log\lambda_m .
$$
This gives an upper bound $N\log\lambda_m+O(m\log N)$ for the log number of compatible words. It used only confinement to the allowed heights.

### Why the carry restrictions cost little at this scale

Use a slightly narrower span $r=m-\lceil5\log_2 m\rceil$ for sufficiently large m. On this span let f and $\lambda$ denote the same formulas with r in place of m. The entropy maximum is achieved by symmetric directed transition fractions
$$
B^*_{ij}=A_{ij} f_i f_j/\lambda
$$
using the shorter path matrix. They have row sums $f_i^2$ and entropy $\log\lambda$ by substitution. The upper edges have total fraction $1/2$.

Build a closed tour. For each edge $(j,j+1)$ prescribe $b_j$ steps **each way**, with
$$
b_j=\binom{r-1}{j}+2^{r-1}z_j,\qquad
z_j\ge0,\qquad \sum_j z_j=2^{m-r}-1.
$$
Here the z's are new packet counts. Allocate them proportionally to $2B^*_{j,j+1}$, rounding down and distributing the leftover packets to largest fractional remainders. Each $b_j/N$ differs from the ideal by $O(2^{r-m})$. The total number of steps is N. Start at zero, follow the closed tour, then omit the repeated final zero. This gives N link heights with $c_j=b_{j-1}+b_j$ using zero outside the edge list. Every edge is used and the last-exit construction supplies such tours.

**Carry check.** Each packet is split across adjacent heights. Their two monomials sum to twice a degree $r-1$ monomial. The initial Pascal row similarly gives $2^r$ in total. Hence
$$
D=2^r\left(1+\sum_{j=0}^{r-1} z_j X^j Y^{r-1-j}\right).
$$
The bracket has origin 1 when $r\ge2$. Thus every one of these tours admits the exact endpoint gap N. This step is what restores the arithmetic after maximizing entropy.

Counting closed tours by departure lists with final exit toward zero loses at most a factor N per level compared with unrestricted lists. The log binomial estimate $\log\binom nk=n h(k/n)+O(\log(n+1))$, where $h(x)=-x\log x-(1-x)\log(1-x)$, follows by bounding the largest binomial probability between $1/(n+1)$ and 1 at parameter $k/n$. Dropping the last zero is injective. Consequently the log count is at least $N H(B)-O(r\log N)$ for this rounded symmetric table. Each directed entry and row sum changes by $O(m^{-5})$, so the entropy change is $O(m^{-4}\log m)=o(m^{-2})$. Since $r/m\to1$, the lower bound matches the upper through order $N/m^2$. Subtract $(N-1)\log 2$ and expand $\log\cos$ to get the formula for $G_m$.

**Concentration.** The gap between the top two eigenvalues is of order $m^{-2}$. If $\|g-f\|_2$ exceeds a fixed positive tolerance on the full path, the squared projection on the top eigenvector stays bounded away from 1 since both vectors are nonnegative. The log count therefore loses at least a fixed positive multiple of $N/m^2$ by the Rayleigh bound. Such words have vanishing conditional probability by the matching lower bound. Thus $\|p-f^2\|_1\to0$ in probability, since $\|g^2-f^2\|_1\le2\|g-f\|_2$. Riemann sums give the stated density.

### The finite alternative

At span r, a finite solution forces $p_j=2^{-r}\binom rj$. Ideal closed-tour counts in each direction on edge j are $2^{m-r}\binom{r-1}j$, so the fraction going down at level j is $j/r$. Such tours exist by the same construction. For arbitrary endpoints the crossing recursion changes each directed count from the ideal by at most $O(r)$, inductively adding at most two to the error bound per level. Applying the binomial estimate to the lists, the log word count at this span is
$$
N\,\mathbb E[h(J/r)]+O(m^2\log N),\qquad J\sim\mathrm{Binomial}(r,1/2).
$$
The closed tours give the lower bound. The possible endpoints add only $O(\log m)$ to the upper bound.

For all r the deficit from $\log 2$ is at least $1/(2r)$, using $\log 2-h(1/2+x)\ge2x^2$. At $r=m$ it is
$$
\frac1{2m}+\frac1{4m^2}+O(m^{-3}).
$$
Indeed the expansion is $2x^2+\tfrac43x^4+O(x^6)$ with a uniform remainder on the closed interval by continuity of the residual divided by $x^6$. For the centered binomial fraction the second moment is $1/(4m)$, the fourth is $(3m^2-2m)/(16m^4)$ and the sixth is $O(m^{-3})$ by expanding a sum of independent fair signs. Smaller spans lose at least order $N/m^2$ compared with $r=m$, even after summing their counts. This proves the finite probability and concentration claims.

## Checks and limits

Run the two Python files linked above. The shape check verifies 55 positive route counts and exact endpoint certificates at small sizes. At larger sizes it builds only the edge multiplicities and certifies the polynomial exactly. Floating point is used to choose packets and report how well the designed profiles approximate their own span's target. These designed examples are **not** a simulation of the conditional distribution. The analytical limit, especially the conditioning step, deserves independent review. No claim is made for other length sequences, biased switches or fractional boundaries.


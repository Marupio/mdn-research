# Is the inside full of holes?

[Size proof](size.md) · [Checks](checks.md)

The size bounds give an outer box. Inside it, at least some of the early diagonals have an unbroken central run of cells that **all carry**, even if many of those cells finish with a zero digit. A cell that carried and a cell that kept a counter are different observations.

In the binary plane let $n$ be the layer and $d$ the sideways distance with sign. Before any rounding, a point at distance $d$ would receive $M 2^{-n}\binom{n}{(n+d)/2}$ counters. Floors can cost less than two incoming counters per preceding layer along an averaged path. Near the middle the unrounded count is of order $M/\sqrt{n}$. It beats a loss of order $n$ until a constant times $M^{2/3}$. This is why the same exponent shows up from inside.

**Proposed statement.** Use the notation of the [size argument](size.md). Let $\Gamma$ consist of all integer combinations of the shifts, allowing subtraction for this membership test. Fix any $A>0$. For constants $c,\delta>0$ and $n_0$ depending on the stencil and $A$, every point of $\Gamma$ satisfying
$$
 n_0\le n(x)\le \delta M^{2/(r+1)},\qquad |z_i(x)|\le A\sqrt{n(x)}\quad\text{for each }i
$$
fires at least $cM n(x)^{-(r-1)/2}$ groups. This applies for $r\ge2$ and a single pile at zero. A lattice restriction is necessary. If every shift moves two layers, no odd layer receives anything. The claim concerns the activity, not the settled digits.

**Proof for review.** There are $k$ distinct shifts. Form the integer matrix $S$ with these columns, with rank $r$. Let $p$ be the column of step probabilities and $\mu=n(Sp)$. At a point of the stated tube, $x-(n/\mu)Sp$ has norm $O(\sqrt n)$ since its layer is zero and its transverse coordinates have that bound. A fixed linear right inverse on the span gives a real solution of $Su=x$ with $u=(n/\mu)p+O(\sqrt n)$.

Membership in $\Gamma$ gives an integer solution, possibly far away. The real nullspace has a basis of $k-r$ fixed integer vectors by rational elimination. Write the difference of the two solutions in that basis and round its coefficients, obtaining an integer solution within bounded distance of the real one. Add integer multiples of these independent vectors with coefficients between zero and $\lfloor\sqrt n\rfloor$. This gives at least $n^{(k-r)/2}$ distinct integer solutions, all still within $O(\sqrt n)$ of $(n/\mu)p$. For large enough $n$ all entries are strictly positive.

For each such vector with total $j$, the probability of exactly those multiplicities in $j$ steps is at least $c_1 n^{-(k-1)/2}$. Indeed $j=n/\mu+O(\sqrt n)$, each count differs from $jp_i$ by $O(\sqrt n)$, and Stirling's formula gives the stated prefactor times a factor bounded below. For the latter, expand $\sum_i u_i\log(u_i/(jp_i))$ about $jp$. The linear part sums to zero and the quadratic remainder is bounded because each $p_i$ is fixed and positive. Distinct multiplicity vectors give disjoint events even if their totals differ, since a path cannot visit $x$ twice. Summing proves $G(x)\ge c_2 n^{-(r-1)/2}$.

The exact recurrence gives $0\le(M/b)G(x)-q(x)\le n+1$ by induction. Each step adds less than one to a weighted average of preceding losses. Choose $\delta$ small enough that the loss is at most half the lower bound on $(M/b)G(x)$ throughout the specified region. This proves the claim.

**Consequences.** Within that tube, for $n\to\infty$ and $n=o(M^{2/(r+1)})$, relative rounding error in the firing count tends uniformly to zero. At $n$ of order $M^{2/(r+1)}$ the estimate no longer forces small relative error. The number of sites with a nonzero quotient is $\Theta(M)$, even though the number of individual group moves is larger. For the lower bound take the last half of the inner layer range and a rectangular transverse box inside the tube. The lattice in the $r$ integer measurement coordinates has full rank and contains a fixed multiple of the standard integer grid. This gives order $M$ sites. The upper bound is the outer box. No choice of a limiting shape is required.

# How far does a pile carry?

[The short version](README.md) · [What this lets us measure](accuracy.md) · [Checks and literature](checks.md)

Start with a pile of counters at the origin. Carry until all counts are legal digits. Count how far we went along the diagonals, how wide we spread sideways and how many groups we actually moved.

**Proposed result.** In a plane with a fixed conservative rule sending counters in at least two directions, eight times as many starting counters gives the scales below.

| Quantity | Scale factor |
|---|---:|
| Sideways span | 2 |
| Farthest diagonal | 4 |
| Number of individual group moves | 32 |

These factors compare power laws. The theorem bounds each quantity above and below by fixed positive multiples of its power. It does not prove that successive measurements have exactly these ratios or even that their ratios converge.

The rough reason is familiar from diffusion. A pile spreading about ten cells sideways takes about a hundred layers. That region has room for roughly a thousand digits. The difficult direction is ruling out a long, thin, sparsely occupied tail. A heat kernel bound by itself is too weak. Whole counters supply the missing step.

The following proof is for review. It covers the binary rule, the checkerboard, unequal weights, skipped layers and more than two directions. The positive, conservative hypotheses matter.

## 1. Exact model and claim

Let a finite list of distinct nonzero shifts $s$ have nonnegative integer coordinates and positive integer multiplicities $w_s$ summing to the radix $b\ge2$. A move consumes $b$ counters at one site and adds $w_s$ at each corresponding shift. Start with $M$ at the origin, zero elsewhere. Write $n(x)$ for the sum of coordinates. Set $J=\max_s n(s)$.

Process sites in order of increasing $n$. At a processed site keep its remainder modulo $b$ and send the quotient onward. At any finite cutoff retain every unprocessed count, including those more than one layer away. Let $q(x)$ count individual group moves at $x$, and $a(x)$ be the final digit there. Set $q=0$ off the reachable grid. Exactly
$$
q(x)=\left\lfloor\frac{M\,1_{x=0}+\sum_s w_s q(x-s)}{b}\right\rfloor,
\qquad a(x)=M\,1_{x=0}+\sum_s w_s q(x-s)-bq(x).
$$
One site with quotient 100 accounts for 100 individual moves and one nonzero quotient. There is no assertion about wall time.

Let $r$ be the dimension of the real vector space spanned by the shifts. For now take $r\ge2$. Define $m=\sum_s w_s s$. Choose $r-1$ independent integer linear measurements $z_i$ on this span vanishing on $m$. Such coordinates exist by rational elimination. Together with $n$ they distinguish every position in the span. In the symmetric plane use $z=x-y$. With drift this measures deviations from the drift line, after an appropriate choice of linear coordinate.

Put $R=M^{1/(r+1)}$. With constants depending only on the fixed stencil and choice of coordinates, the following hold for large $M$.

* The greatest occupied layer $N$ is $\Theta(R^2)$.
* The maximum absolute value of **each** of the $r-1$ sideways coordinates on the occupied sites is $\Theta(R)$.
* The number $Q=\sum_x q(x)$ of individual group moves is $\Theta(MR^2)$. The number of occupied sites is $\Theta(M)$.
* The upper spatial bounds include all sites reached during the computation, even if their final digit is zero.

Here $\Theta(f)$ means between $cf$ and $Cf$ for some fixed $0<c\le C$. This is a statement about actual normalized grids. There is no random distribution of inputs.

## 2. Why the sweep ends, and the one-direction exception

Pick an integer linear form $\ell$ nonnegative on every shift, zero on at least one and positive on at least one. For example use a coordinate whose ratio to $n(s)$ varies, subtract its minimum ratio times $n$, and clear denominators.

Each nonzero settled digit permanently removes at least one counter from the active remainder. Thus if there were infinite movement there would be a finite cutoff after the last such loss. Among the remaining counters take the smallest label $\ell$. No larger label can feed it. Each group fired there loses at least one to a larger label. Only finitely many such firings at this label are possible, yet each sends at least one counter farther forward at the same label. After the last firing it would have to settle a nonzero digit. Contradiction. This argument works for any finite nonnegative input. By forward induction on sites no other legal order can use more firings at a site than the sweep, so every maximal legal sequence settles.

If the shifts lie on one ray, write them as integer multiples $j$ of a primitive step $T$. Write $w_j=0$ for missing multiples. Form a finite row
$$
C=\sum_{i=0}^{j_{\max}-1}\left(\sum_{j>i}w_j\right)T^i .
$$
Its front count is $b$. One firing translates the entire row forward by $T$, since $(1-T)C=b-\sum_j w_jT^j$. Thus a **finite input** can travel forever. Example for $2=T+T^2$ is $2+T$. This does not say every pile on one ray does so.

There is an exact consequence for equality. With at least two directions split any finite signed difference into two finite nonnegative inputs. Normalize both completely. Agreement at every depth implies the two finite answers coincide, hence a finite sequence of signed relations connects the inputs. On one ray the travelling row agrees with zero in every window yet is not finitely zero. For example a finite relation preserves total count, while that row has positive total. This proves the equivalence of universal positive termination, separation of finite entries by windows, and having at least two directions within the stated class.

## 3. An upper bound before we exploit rounding

Consider a helper walk from zero taking shift $s$ with probability $w_s/b$ independently. It visits a site at most once because $n$ increases. Write $G(x)$ for its probability of ever visiting $x$. Dropping the floor from the recurrence and inducting gives
$$
q(x)\le (M/b)G(x).
$$
This bounds the integer computation. The walk is used only for a proof.

For $n=n(x)\ge1$ and any one of the transverse coordinates $z$ we need
$$
G(x)\le C n^{-(r-1)/2},\qquad
G(x)\le C (1+|z(x)|)^{-(r-1)}.
$$
Here is a proof that accommodates different layer advances and possible lattice periods.

**Equal-layer choices.** Choose $r$ linearly independent shifts $u_i$. Take a common positive multiple $L$ of their layer advances. Read the independent walk in blocks. If the first step is $u_i$, take a block of exactly $L/n(u_i)$ steps. Otherwise take a one-step block. The blocks are independent with the same distribution. Call a block special if it is entirely repetitions of the selected $u_i$ in this prescription, starting with $u_i$. The $r$ special outcomes have positive probabilities and the same layer advance $L$. Their displacements are linearly independent. Let $K$ bound both the number of steps and the layer advance of a block.

Use two consecutive groups of $h=\lfloor n/(4K)\rfloor$ blocks each. They finish by layer $n/2$. Small $n$ can be absorbed into constants. Reveal the full second group and the subsequent walk. In the first group reveal the special flags and all nonspecial outcomes. The layer at the end of both groups is known. Thus at most one subsequent prefix could reach layer $n$. To hit $x$ fixes the total vector of the hidden special blocks, hence fixes all their multiplicities by independence of the vectors. Conditional on $j$ flags, their multiplicities have a multinomial law with $r$ fixed positive category probabilities. Its maximum point probability is $O((1+j)^{-(r-1)/2})$. For instance, at a maximizing count vector transferring one member between categories cannot increase probability. The resulting inequalities place each count within a fixed constant of its expected count, and Stirling's bounds give the claim. The binomial number of flags is at least a fixed positive fraction of $h$ except with exponentially small probability, or is identically $h$. This proves the first bound. Either group can serve as the hidden one.

**Far from the drift line.** If the walk hits $x$, the absolute transverse displacement of at least one of the two groups or of the subsequent prefix must be at least $|z(x)|/3$. In each of these three cases use a *different* one of the two initial groups to supply the multinomial bound. For the subsequent prefix we can enlarge the event to the maximum over the next $n$ steps after the two groups. Its walk is independent of the groups.

The transverse increments have mean zero and are bounded. Each group's sum is a partial sum of at most $Kh$ walk steps, starting afresh. The probability that the maximum absolute partial sum through $n$ steps exceeds $a$ is at most $2\exp(-c a^2/n)$. This follows by applying the exponential martingale bound to both signs, using the bounded-increment moment generating function estimate and optimizing the positive parameter. Thus each large-displacement event has probability $O(\exp(-c z(x)^2/n))$. It is independent of the group supplying the point bound. Conditional on everything else that bound still applies, since the requested target for the hidden group can be arbitrary. We obtain
$$
G(x)\le C n^{-(r-1)/2}\exp(-c z(x)^2/n).
$$
Maximizing in $n$ gives the second required inequality. This proof uses no asymptotic assumption on the arithmetic of the step lengths.

## 4. The last occupied layer

For any $T\ge1$, on all layers $n\ge T$ we have $q\le A=\lceil C M T^{-(r-1)/2}\rceil$. Apply the following construction to finitely many forms $\ell$ from section 2. They can be chosen so their sum dominates a positive constant times $n$ on the cone of reachable points. Indeed take one varying coordinate ratio, using both its distance above the minimum and its distance below the maximum, multiplied by $n$ and cleared of denominators.

Put $D=\max_s\ell(s)>0$ and choose $B$ bounding $\ell$ on the initial band $T\le n<T+J$, with $B=O(T+J)$. Consider the nonnegative integer function
$$
U(x)=\max(0,A-\lceil(\ell(x)-B)/D\rceil).
$$
It dominates $q$ in the band. Each of its parent values is at most $U(x)+1$, and at least one equals $U(x)$ since some step preserves $\ell$. Thus the **floor** of their weighted average is at most $U(x)$. Beyond the band all parents have layer at least $T$. Induction gives $q\le U$ there. Unreachable sites cause no difficulty because their quotient is zero.

Every firing has $\ell=O(T+J+A)$ for each chosen form. Summing and allowing one final step bounds all reached layers. Take $T=\lceil R^2\rceil$. Since $M=R^{r+1}$ we get $N=O(R^2)$.

## 5. Sideways width without a logarithmic loss

The point estimate already gives $q(x)\le C R^2$ wherever $|z(x)|\ge R$. To cut off the remaining tail, we need an integer function of the transverse coordinate which grows quadratically from a flat zero part and dominates the rounded update. The following construction is the delicate step.

Write $v_s=z(s)$ and for integer $t$ put
$$
\mathcal L f(t)=\sum_s w_s[f(t+v_s)-f(t)].
$$
The increments have weighted sum zero and include both signs. Start with the ramp $f(t)=\max(0,t)$. The sequence $c=\mathcal L f$ is nonnegative by convexity and has finite support because the two linear tails have zero curvature.

**Repair a single corner.** If $c(j)\ge b$, add 1 to $f(j)$. This removes $b$ from $c(j)$ and distributes $w_s$ to $j-v_s$, allowing self-loops. All counts stay nonnegative and their total is fixed. This auxiliary one-dimensional chip computation terminates.

To see why, choose a finite simple directed cycle through zero using a positive and a negative step of this auxiliary rule. One exists by taking a zero-sum word and a shortest nonempty cycle, then translating it. At any finite stage, translate this cycle through every site that has fired. Each translated cycle contains at least one chip at that stage. Take the latest firing on the cycle. It sent at least one chip to the next, different vertex, which has not fired since. Each chip belongs to at most the cycle length many translates. Hence the number of distinct fired sites is uniformly bounded. If firings continued forever some fixed site would fire infinitely often. So would each successor because the total count is finite. Repeating a nonzero shift contradicts the bound on distinct sites.

The repaired ramp $g$ is integral, satisfies $g\ge f$, equals $f$ outside a finite interval and has $0\le\mathcal Lg\le b-1$.

**Stack the repaired corners.** Choose a positive integer $P$ larger than the diameter of the support of $\mathcal Lg$. Then
$$
W(t)=\sum_{j\ge0}g(t-jP)
$$
is locally a finite sum. It is zero for sufficiently negative $t$, at least $c_0t^2$ for sufficiently positive $t$, and $0\le\mathcal LW\le b-1$ because the curvature supports are disjoint.

Now use $U(x)=W(B-z(x))$ with $B=C_1 R$ rounded up. At a parent $x-s$ the argument changes by $+v_s$. Therefore the floor of the weighted parent average is at most $U(x)$. Put $V=\max_s|v_s|$. Choose $C_1$ large enough for $U$ to dominate $q\le C R^2$ on $R\le z\le R+V$. Induct by layer for $z>R+V$, where every parent has $z>R$ and the source is absent. This forces zero firings beyond $z=B+O(1)$. Repeat with $-z$. Allow one last jump for the occupied sites. This proves the $O(R)$ bound for every transverse coordinate.

## 6. Lower bounds and the work identity

Each settled cell holds at most $b-1$ counters. The $M$ counters therefore need at least $M/(b-1)$ distinct locations. The coordinates $(n,z_1,\ldots,z_{r-1})$ distinguish these sites and are integral. A box with $O(R^2)$ layers and $O(R)$ choices in each transverse coordinate contains only $O(R^{r+1})=O(M)$ possible sites. Keeping all upper bounds except one forces the matching lower bound for that coordinate. The same argument for layers gives $\Omega(R^2)$.

At most $C R^{r-1}$ counters fit per layer. A sufficiently small fixed multiple of $R^2$ initial layers therefore holds at most half the mass. The mean final layer is $\Theta(R^2)$. Every group move increases the sum of all layer labels by the same $\Lambda=\sum_s w_s n(s)>0$. Consequently
$$
\Lambda Q=\sum_x n(x)a(x)=\Theta(MR^2).
$$
The exact identity also holds at intermediate cutoffs when all unprocessed counts are included. It is the ingredient needed for the [accuracy calculation](accuracy.md).

This gives orders of growth. It leaves the limiting shape, constants, convergence of successive ratios and dependence on changing the stencil with $M$ open.

# How far back can a primitive right triangle start?

**Euclid reaches every primitive triple on the finite binary grid. Yet all three grids can be blank through as many initial layers as we choose.** Here primitive means the only factors shared by all three are $1$ and $-1$. This answers the [finite split question](../../../research/polynomial_roots/README.md#what-changed-in-review) for that definition. Proof here, unreviewed.

For ordinary integers, three even entries would share a factor. Try the same test on grids. Each entry is a whole grid of signed integer digits at $X^iY^j$ with $i,j\ge0$. Multiply by convolution. Two units at a cell can be replaced by one at each forward neighbour, so $2=X+Y$. Equality allows finite reversible carries, keeping the entire boundary. A triple means $a^2+b^2=c^2$ with these operations. Signs are allowed and no length is assigned.

Euclid takes two inputs $m,n$ and gives $(m^2-n^2,2mn,m^2+n^2)$. Feed in $1,1+X$. The result is

$$
(-2X-X^2,\quad 2+2X,\quad 2+2X+X^2).
$$

Carry the two origin piles of 2. All three origins are blank. On the next layer the first grid is blank after carrying $-2X$, while both other grids show $X+Y$. Yet $c+a=2$ and $a$ has an odd coefficient of $X^2$. No common factor survives. **Blank at the origin and divisible by two have come apart.**

## Exactly when the first layer appears

Sweep in increasing total degree $i+j$, leaving digit 0 or 1 and forwarding the signed quotient to both neighbours. Stop as soon as any grid being compared has a nonzero settled digit. This is just a first-layer observation. Carries beyond it are retained, even if settling the full display would never end.

Let $r$ be the first occupied layer across the two inputs, excluding two zero grids. Compare their entire digit rows on that layer, counting missing digits as zero.

| Input rows at $r$ | First occupied layer across the triple | A witness |
|---|---:|---|
| Different | $2r$ | Both $a$ and $c$ |
| Identical | $2r+1$ | $b$ |

Indeed, a translated carry whose earliest change is on a given layer changes its coefficients there by even amounts. More precisely, in any nonzero difference $(2-X-Y)H$ the lowest layer is twice the lowest layer of $H$. This proves invariance of the first occupied row after sweeping, and a nonzero grid must reveal one since a nonzero polynomial after eliminating $Y$ cannot belong to all powers of $(2,X)$.

Write $M,N$ for the input rows as homogeneous polynomials with coefficients modulo two. In the product, the earliest possible row is the convolution of the first rows modulo two. At $2r$ the two outer grids both give $(M+N)^2$, while the middle gives zero. If $M=N$, both are nonzero and $2mn=(X+Y)mn$ gives $(X+Y)MN$ one layer later. This survives because polynomials over the two-element field have no zero divisors.

Every depth occurs for primitive triples. For any $r\ge0$ take $m=X^r$ and choose $n=Y^{r+1}$ for the first case or $n=X^r+Y^{r+1}$ for the second. The inputs share no factor since $X$ and $Y=2-X$ are relatively prime as factors. In both cases $m-n$ is nonzero modulo two, using $Y\equiv X$ there. The criterion below finishes the claim.

## Why Euclid covers everything

This part uses classical unique factorisation. Eliminating $Y$ by the reversible relation identifies whole grids with $R=\mathbb Z[X]$, where units are $\pm1$ and divisibility by two means **every** coefficient is even. Reduction modulo two leaves a polynomial ring without zero divisors.

For any primitive triple, $c\equiv a+b$ modulo two by squaring in that ring. Write $c=a+b+2h$ and expand the original identity. Then $ab$ is even. Exactly one leg is even since two even legs would make $c$ even too. Exchange legs to make $b$ even. Now

$$
P=(c+a)/2,\qquad Q=(c-a)/2,\qquad PQ=(b/2)^2.
$$

A prime dividing both would divide $c,a$ and also $b$, impossible. Each nonzero factor therefore has only even prime exponents, and their unit signs agree when both are nonzero. Changing the signs of $c,a$ together if needed gives $P=m^2,Q=n^2$. Choose the sign of one input to give $b=2mn$. If one factor vanishes, the other is a unit and the same construction works.

Conversely Euclid's identity holds by expansion. Its triple is primitive precisely when $m,n$ have no shared prime and $m-n$ is nonzero modulo two. A shared prime divides all outputs, and equal residues make all outputs even. Any common prime other than two would divide $c+a=2m^2$ and $c-a=2n^2$, forcing a shared input prime.

A stronger definition would require grid coefficients $u,v,w$ with $ua+vb+wc=1$. That condition rules out the blank-origin example immediately by origin parity. Unique factorisation alone does not imply this stronger condition.

## Exact checks

[Prediction](prediction.md) · [Checker](check.py). From the repository root run
`python3 brainstorming/imaginary-swarm/pythagoras/check.py` with SymPy.

All 729 ordered pairs with each digit on $1,X,Y$ independently chosen from $-1,0,1$ passed. These count input displays, including one zero pair. Polynomial gcd gave 472 primitive triples, 160 with equal first input rows. The checker separately swept two-dimensional digits and verified the two families through output depth 17. These checks exercise the forward formula and depth law. Surjectivity rests on the proof.

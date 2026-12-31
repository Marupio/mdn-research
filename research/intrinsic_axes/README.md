# Can arithmetic recover an erased grid?

**Erase every axis label, every position label and even the radix from the finite MDNs. Keep addition, multiplication and unity. With at least two directions, this determines the original radix and the unordered set of forward one-cell steps.** It follows that the whole position lattice and its forward cone can be recognized from arithmetic. The only freedom is the naming of the axes.

This has a consequence for grouping digits. In one dimension, radix ten and radix hundred describe exactly the same finite numbers with backward places allowed. In two dimensions, two rounds of decimal carrying give $100=X^2+2XY+Y^2$. The middle digit counts two ways to reach the same cell. The theorem rules out **every** change of reversible integer coordinates that could turn decimal arithmetic into the two-neighbour radix-hundred arithmetic.

## Which numbers and which operations?

Choose integers $b,d\ge2$. A display is a finitely supported array of integer digits on $\mathbb Z^d$. Multiplication convolves positions. A reversible carry replaces $b$ units by one in each forward neighbour. The number is the equivalence class of the whole array under finitely many such moves. All cutoff terms are part of its display. Unity is a single unit at the origin. Repeatedly adding it and taking additive negatives gives the ordinary integers inside the arithmetic.

Write $X_i$ for one unit in neighbour $i$. A translated carry is a monomial times $b-\sum X_i$. Its integer multiples account for every finite carry sequence, in both directions. Hence the ring of numbers is

$$R_{b,d}=\mathbb Z[X_1^{\pm1},\ldots,X_d^{\pm1}]/(b-\textstyle\sum X_i).$$

The theorem concerns arbitrary unital ring isomorphisms, including ones for which we were never given any cells. A grid interface or access to a black-box equality oracle is a separate computational question.

There is a second route using only finite forward positions. If one retains the
numbers that admit nonnegative piles, their addition already identifies the
radix, the origin, every forward step and the grid multiplication.
[Recovery from positive addition](ADDITION.md)

## Proof of recovery

1. **Recognize single cells.** Eliminate the last shift. Start with $P=\mathbb Z[X_1,\ldots,X_{d-1}]$ and allow division by each of the $d$ polynomials $X_1,\ldots,X_{d-1}, b-\sum_{i<d}X_i$. These are distinct, nonassociate prime elements. For each, setting it to zero or eliminating a variable gives an integral polynomial quotient. Unique factorization in $P$ shows that an element with a multiplicative inverse in $R$ can have only these primes in its numerator and denominator. Conversely all their signed products are invertible. Thus the invertible elements are exactly the single signed cells; their group modulo the sign has rank $d$. Among the models with at least two directions this recovers the number of directions. One-direction rings have to be distinguished first, for example by their fraction fields: those have transcendence degree zero, while the higher-dimensional ones have degree $d-1>0$. Unit rank alone can otherwise misidentify $\mathbb Z[1/30]$, which has rank three modulo sign.
2. **Recover the carry relation up to one signed translation.** For an isomorphism to another such ring, the $d$ forward shifts go to signed monomials. Their exponent vectors form an integer lattice basis because the isomorphism on units modulo sign is invertible. The same substitution therefore gives an isomorphism of the Laurent polynomial rings *before* imposing either carry. Passing to the quotient commutes with the proposed isomorphism, so this change of basis takes one defining ideal exactly to the other. Two generators of the same nonzero principal ideal in a domain differ by a unit. The only units of the ambient integer Laurent polynomial ring are signed monomials, again by unique factorization.
3. **Find the origin of the carry.** The transformed relation has one coefficient of absolute value $b$, at exponent zero; its other coefficients are $+1$ or $-1$, at distinct nonzero basis vectors. The target relation, after a signed translation, has one coefficient of absolute value $b'$ at the translation vector. Matching the terms gives $b=b'$, zero translation, and a positive overall sign when both generators start with $+b$. The remaining terms match exactly the positive single forward shifts, in some order. Conversely every permutation is realized.

In particular the abstract ring automorphism group is $S_d$. There is an intrinsic description of the actual forward cells: they form the unique unordered basis of the multiplicative units modulo sign **with signs chosen so that the sum is a positive integer at least two**. Indeed any such basis generates the ring and its relation is forced: in a Laurent basis the kernel has a generator with simplex support, and any proposed equation $c-\sum U_i$ in the kernel is an associate of that generator. To see the last assertion, the proposed relation generates a prime ideal (variable elimination followed by localization); the actual principal kernel generator divides the proposed irreducible, so they are associates. Repeated unity when $b=d$ fails the basis condition.

## Read a scrambled carry by hand

Suppose an integer Laurent presentation in anonymous reversible steps $U,V,W$ supplies the primitive relation

$$10V-U-V^2W+1=0.$$

The digit of absolute value ten marks the reference position. Divide by $V$ and orient its coefficient positively. The three forward cells are $U/V$, $VW$ and $-1/V$. Their exponent vectors form a lattice basis. A negative sign in a scrambled chart can be essential to identifying a positive step of the original grid. The prototype takes such a generator, in any lattice basis and up to signed translation, and returns the radix and all the forward cells. Extracting a presentation from an arbitrary software representation of a ring is outside its input contract.

## What changes when division is enlarged?

| Arithmetic available | What happens to the radix |
|---|---|
| Only forward positions and signed finite coefficients | Eliminating one shift gives $\mathbb Z[x_1,\ldots,x_{d-1}]$ for every radix. Erasing the marked shifts erases the radix. |
| All finite integer positions, $d\ge2$ | The theorem recovers the radix, the forward shifts and hence their forward sector. |
| Coefficients may be divided by $b$ | Write $U_i=X_i/b$ so $\sum U_i=1$. Radices with the same prime divisors now give isomorphic rings. |
| Arbitrary exact fractions of finite grids | The fraction field is $\mathbb Q(x_1,\ldots,x_{d-1})$. It retains $d$ through the number of independent variables; the radix has disappeared. |
| A single direction | The full finite ring is $\mathbb Z[1/b]$. Ten and one hundred already agree. |

For a visible new symmetry in the third line, send $X_1$ to $b^2/X_1$ and $X_j$ to $-bX_j/X_1$ for $j>1$. Their sum is $b$; applying the substitution twice returns every cell. Its images have inverses once $b$ is invertible. The fraction field and this enlargement are algebraic choices. The established iterative division and its retained remainders have a different specification. [Division study](../forward_completion/README.md)

The unit-lattice method has a classical parallel in the intrinsic torus of a very affine variety. The integer coefficients of this particular carry give a distinguished term and the exact radix-recovery conclusion above. No priority determination has been made. [Tevelev, *Compactifications of subvarieties of tori*](https://arxiv.org/abs/math/0412329) · [Unique factorization](https://stacks.math.columbia.edu/tag/034O)

## Reproduce

Run `python3 research/intrinsic_axes/recover.py` for the scrambled example and `python3 -m unittest discover -s research/intrinsic_axes -v` for the exact checks (Python with SymPy). They recover 480 scrambled presentations in dimensions 2–7, independently enumerate small signed two-dimensional frames by eliminating a variable, and check the enlarged-ring involution. The proof covers the unrestricted isomorphism claim.

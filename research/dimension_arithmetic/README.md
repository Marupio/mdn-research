# How many directions does a number need?

Take a single forward step in a two-direction number. Multiply it by a second such step. With the two directions aligned, the square still needs two directions. With the directions registered independently, the product needs **four**. Three independent copies need **eight**. This is an exact minimum among all ways of grouping and splitting the axes defined below.

The minimum can be read from the carried number itself. Two directions can share a name precisely when transferring a formal increment from one shift to the other leaves the whole number unchanged. This test distinguishes a product that uses two directions symmetrically from one that actually uses only their sum.

**Scope and status.** Sections 1–3 prove statements for signed, finite grids supported on forward positions, in any fixed integer base `b ≥ 2`. Section 4 extends the minimum-direction test to finite grids with backward positions and classifies which backward steps survive splitting. The claims have exact prototype checks. The proofs treat each number up to finite carries and allow all its equivalent digit displays. “Number of directions” below means the minimum under the specified splitting of positional directions. Allowing arbitrary algebraic substitutions would pose a different question.

## 1. What a split does to a display

Write `x_i` for the grid containing a single digit 1 one step along axis `i`. A carry removes `b` at a cell and installs one at **each** forward neighbour. A finite forward grid is an integer polynomial in the shifts. Carry classes form

    A(I) = ℤ[x_i : i ∈ I] / (sum_i x_i − b).

Indeed, every shifted carry is a monomial times the displayed relation. Conversely each polynomial multiple is a finite sum of shifted carries with integer coefficients. Eliminating any one shift identifies this with a polynomial ring over the integers on the other `|I|-1` shifts. For one direction it is just ℤ.

To split an old axis named `s` into children `u,v`, replace each occurrence of `s` by `u+v`. In a digit grid, a step in the old direction becomes two occupied cells. Two successive steps become the three cells `u²,uv,v²` with digits `1,2,1`. This replacement keeps the old carry because the sum of all new shifts is again `b`. More generally, assign each old direction a disjoint, nonempty block of children, exhausting the new directions. Replace each old shift by its block sum.

**Faithfulness and composition.** Splitting preserves distinctions between old numbers and composes in either order of successive subdivisions of the same final blocks. For faithfulness retain only the slice in which all but one chosen child of each block have exponent zero, then rename the retained pivots as the old axes. This polynomial substitution respects the carry and recovers the original class after a split. For composition, a sum of the child sums is the sum over the final children. These claims are about forward grids. A slice through a negative exponent would need separate treatment.

## 2. Find the smallest possible grouping

Let `D_{ij}` be the change to first order when replacing `x_i` by `x_i+t` and `x_j` by `x_j-t`, with `t` a formal indeterminate. Explicitly it is the directional derivative `∂ᵢ − ∂ⱼ`. This is a test on two whole formal grids and preserves their common carry relation.

**Coarsest partition theorem.** Put `i ∼ j` if `D_{ij}F=0` as a carry class. The equivalence classes give the unique coarsest partition through whose block sums the number `F` can be built. Every partition through which `F` can be built splits only those classes more finely. In particular a forward grid is an ordinary integer precisely when every pair passes the test.

**Proof.** Reflexivity and symmetry are immediate. Transitivity follows from `D_{ij}+D_{jk}=D_{ik}`. Any number built from block sums is invariant under transfers inside each block. For the converse, in each block choose a pivot. Use the block sums and the individual nonpivot shifts as coordinates. This is an integral change of variables, since the pivot is its block sum minus the other shifts. The sole carry relation is now the sum of the block sums equal to `b`. Eliminate one block sum by this relation. All other coordinates are freely variable over ℤ. In these coordinates, transferring into a nonpivot from its pivot differentiates only that nonpivot variable. Its derivative vanishes exactly when the polynomial is independent of that variable, since a nonzero integer coefficient times a positive exponent is nonzero. Apply this to every nonpivot. Only block sums remain. This also proves that first-order invariance is equivalent to invariance under the entire formal transfer.

Under any further split, the transfer test on two children is the old test on their parents, pulled into the new ring. Children of one parent always pass and faithfulness preserves old failures. Thus the minimum count survives further refinement and renaming. It remains relative to the permitted way of changing axes.

As a check on the distinction from symmetry, the three-direction grid `xy` is unchanged when `x` and `y` exchange names. Nevertheless `D_{xy}(xy)=y-x ≠ 0`, `D_{xz}(xy)=y ≠ 0`, and `D_{yz}(xy)=x ≠ 0`. All three directions are essential. If a number descends through two different partitions then it descends through the partition obtained by joining all pairs grouped by either partition and closing transitively. Thus a four-direction number describable both across the rows and across the columns of the diagram below can only be an integer.

## 3. Multiply two independently registered numbers

A registration tells how two named sets of directions meet. For independent registration take one new direction `h_{ij}` for **every** pair of old directions `i,j`. Lift the first grid by replacing its directions with the row sums, and the second by replacing its directions with the column sums. For aligned two-direction grids the registration instead has just the two diagonal pairs. More generally any subset of pairs meeting every row and column permits both lifts. Add or multiply after lifting to that common grid. Further splitting the common grid preserves the result. Complete independent registration of three inputs gives axes `(i,j,k)` in either association, with both results agreeing after relabelling.

Each entry in this table names a different **direction** of the resulting number.

| | Second number, selected axis | Second number, other axis |
|---|---|---|
| First number, selected axis | U | V |
| First number, other axis | W | Z |

Here the two selected first steps lift to `U+V` and `U+W`.

- Their **sum** is `2U+V+W`. Its coarsest groups are `{U},{V,W},{Z}`.
- Their **product** is `U²+UV+UW+VW`. Its coarsest groups are `{U},{V},{W},{Z}`.
- With **aligned** axes the corresponding product is `X²` in `X,Y`, which needs only two directions. Alignment is additional information about how the operands were supplied.

**Product theorem.** Let `c(F)` be the number of coarsest blocks. For nonzero forward numbers `F,G` with independent registration,

    c(F · G on the pair directions) = c(F) c(G).

More precisely, the coarsest blocks are exactly the Cartesian products of the operand blocks. Two independently registered copies of the selected two-direction step need four directions even though both have identical input digit patterns. Repeating the construction `n` times requires `2^n`. The claim excludes a zero factor, whose product has one block regardless of the other factor.

**Proof.** Write `r_i,c_j` for the row and column sums of the pair shifts. All but the last row sum and all but the last column sum are algebraically independent together. To see this, use these sums and the upper-left `(m-1)(n-1)` individual shifts as coordinates. Each missing last-column and last-row shift is recovered by subtraction, and the last corner is then determined by the total `b`. This gives integral polynomial coordinates, also when an operand has one direction.

For a transfer from pair `(k,l)` to pair `(i,j)`, the derivative on the product is

    (D_ik F)(r) G(c) + F(r) (D_jl G)(c).

A transfer with identical indices means zero. If `D_{jl}G ≠ 0`, the second term has the full total degree of `F` in the independent row variables. The first term is zero or has strictly smaller row degree. They cannot cancel. Therefore vanishing forces `D_{jl}G=0`, then `D_{ik}F=0` since the polynomial ring is a domain and `G ≠ 0`. The converse follows from the formula. This proves the block description and the count.

For addition the corresponding derivative is `D_{ik}F+D_{jl}G`. By independence of row and column variables these terms cancel precisely when they are opposite integer constants. The middle two directions in the three-block sum above illustrate that extra possibility.

This product theorem counts distinguishable *positional directions*. For example, the polynomial at the end of `n` independent two-direction steps still has a short description as a product of `n` row-like sums. Direction count and the length of a factored formula measure different things.

**Why registration belongs to arithmetic.** Ordinary ring arithmetic works within any one frame of directions. Making new independent copies at *every* operation loses distributivity. For the selected two-direction step `F=X`, the expression `F·(1+1)` uses two directions. Both factors `F·1` individually equal `F`. Independently registering the two terms in `(F·1)+(F·1)` produces the three-block sum above. Further splits preserve those different counts. Likewise the independently lifted difference `(U+V)−(U+W)=V−W` is nonzero. Distributivity and cancellation both hold when the repeated occurrence of `F` refers back to the same registered grid. Thus a theory that forgets all alignment and always pairs fresh copies cannot at the same time inherit ordinary ring laws.

## 4. Where backward shifts fail

Write `L(I)` for the ring of finite grids that permit negative coordinates. It is `A(I)` with every individual shift inverted. A split still embeds the fraction fields, by the faithful forward embedding. In the new fraction field a backward step `s^{-1}` becomes `1/(u+v)`. Is this the carry class of a **finite** fine grid?

**Finite refinement theorem.** Suppose there are at least two old directions. A coarse Laurent class has a finite fine-grid representative after splitting exactly when it can be written using forward coarse shifts and inverses of those coarse shifts that have exactly one child. In particular a backwards step along a genuinely split axis has no such representative. Apparent poles can cancel across digits, so the theorem applies after reducing the entire class.

**Proof.** In the coarse polynomial ring a reduced Laurent fraction has denominator a product of powers of distinct coarse shifts. Each shift defines a prime since killing it leaves a polynomial ring on the remaining directions with their sum equal to `b`. Their images in the fine ring are the block sums. The coordinate change from Section 2 identifies the fine polynomial ring with the coarse one extended by free nonpivot variables. Consequently each block sum remains prime and a reduced numerator remains indivisible by its denominator factors. A singleton block sum is an invertible shift in the fine Laurent ring. A proper block of at least two children is not associate to an individual shift. To check this last point, eliminate a shift outside the block. The block sum is homogeneous with at least two distinct terms, while the outside eliminated shift has nonzero constant term `b`, and each other individual shift is a single variable. The only units in the forward polynomial ring are ±1. Unique factorization now gives the stated criterion. The polynomial-ring factorization fact used here is standard. [Stacks Project, Lemma 10.120.10](https://stacks.math.columbia.edu/tag/0BC1)

For one coarse axis, `A=ℤ` with shift `b`, and `L=ℤ[1/b]`. On splitting it into at least two directions, exactly the integers still have finite representatives. An integer prime dividing `b` remains a nonunit prime in the fine forward ring and divides none of its individual shifts. Inverting these shifts therefore creates no inverses for those integer primes. An identity split leaves all of `L` available.

**Coarsening all finite Laurent grids.** Suppose the fine frame has at least two directions. The same pairwise derivative test gives a unique coarsest grouping for *every* finite Laurent grid on that frame, including grids with genuine backward steps. The resulting denominator involves only singleton groups. Consequently the sole numbers that use just one group in this sense are still the integers.

To prove this, write the number as a reduced fraction in the fine polynomial ring. Its denominator is a product of powers of individual shifts. If it contains `x_i^e` with `e>0`, write the class as `x_i^(−e) H`, with `H` regular and nonzero modulo the prime `x_i` after the other denominator factors are inverted. For a transfer involving `i`, differentiate and multiply by `x_i^(e+1)`. Modulo `x_i` the result is `±eH`, nonzero since the quotient has characteristic zero. Thus every pole axis is a singleton in the derivative partition. Its denominator is constant under all transfers *within* blocks of that partition. The numerator therefore passes the same within-block tests and descends by Section 2. Conversely a class built solely from block sums is unchanged by every within-block transfer in the fraction field. This proves minimality.

**Independent products cannot conceal poles.** If both frames have at least two directions and both input Laurent classes are nonzero, their independently registered product has a finite grid exactly when *both operands are forward classes*. Every row and column is genuinely split. A surviving denominator factor of a row operand is prime in the fine polynomial ring, by the finite refinement theorem. A column numerator is a nonzero polynomial in independent column coordinates and cannot be divisible by this row factor, by the coordinate change in Section 3. The same proof applies to column denominators. This rules out cancellation between the two operands and shows exactly where the forward product theorem applies inside the native finite grid arithmetic.

**A boundary you can see.** For children with sum `u+v`, choose `u` as the pivot and keep `N ≥ 1` terms. The putative backward step becomes the finite grid

    G_N = u⁻¹ − v u⁻² + ··· + (−v)^(N−1) u^(−N).
    (u+v) G_N = 1 − (−v/u)^N.

The second term is a signed digit at position `(-N,N)`. For three children replace `v` by `v+w`. The same boundary now has `N+1` cells with binomial coefficients, supported at `(-N,k,N-k)`. At `N=2` its three digits are `-1,-2,-1`. This equality follows by cancellation of adjacent layers as raw finite grids, even before reducing by carries. Increasing the cutoff moves the boundary. It gives no finite native inverse.

One possible enlargement would explicitly invert each **block sum** that a future split needs. That would change what is admitted as a number. The product and coarsening theorems above already hold for forward grids without this enlargement.

## 5. Reproduce and interpret

Run from the repository root with Python and SymPy. The backend comparison additionally uses the existing two-dimensional probe built as described in the [backend guide](../../tests/README.md).

```bash
python3 research/dimension_arithmetic/dimensions.py
python3 -m unittest discover -s research/dimension_arithmetic -p 'test_*.py' -v
python3 research/dimension_arithmetic/check_backend.py build/fraxis/fraxis_probe
```

Ten tests passed. One independently projects and re-expands integer cell dictionaries and eliminates a whole coordinate by unit carries. It checks all **740** candidate partitions across 40 seeded grids in dimensions 2 through 5, including nontrivial valid coarse partitions and carry-equivalent presentations. Other tests cover 36 independent products, a zero operand, aligned arithmetic, staged splits, reduced denominators, the effect of copying on distributivity, singleton poles, and exact three-child boundaries. The native probe matched all **30** complete two-dimensional grid classes from both fraxes, five cutoffs, and three sign conventions. There is no higher-dimensional C++ comparison in this study.

The change of polynomial coordinates, differentiation and factorization are classical tools. The claims established here relate those tools specifically to the one-to-each-neighbour carry, disjoint splitting of axes, the minimum dimension under splitting, and the far-end defect. No priority claim is made. The founding choice worth testing further is whether independent or partially aligned directions match a given application. A specific open question is how to classify **all** possible product dimensions when only a sparse registration of pairs is allowed.

# The shape of an observation

[The one-direction discrepancy](README.md) · [When a rotation has a half](rotations.md#halving)

Take three directions $X,Y,Z$, and a rotation with parameter $t=XYZ$. A single 1 sits inside the grid. Can a two-direction observer detect that the rotation has no half?

**Yes, if allowed to send one step to a two-step displacement. No, if each step must be sent to a signed sum of single steps.** The carry is preserved either way.

## A small example

The binary rules are $X+Y+Z=2$ and $U+V=2$. An observation replaces each input step by a forward grid with zero origin digit. Their sum must be $U+V$. This respects carrying and extends to any forward window tower because a term cannot move to an earlier layer. Negative coefficients are allowed.

The test for halving a principal point is $t\in 2\mathfrak m$. For an input beginning on layer 2 or later this is just divisibility by 2, since multiplication by 2 advances the first occupied layer exactly one. To test it, work modulo 2.

* At the source, $XYZ$ becomes $XY(X+Y)$, which is nonzero.
* Suppose each image is an integer combination of U and V. Modulo 2 we have $V=U$, so each image becomes either 0 or U. The three images sum to zero, hence at least one vanishes. Every such observation has a half.
* Now send $X\mapsto U,\ Y\mapsto U^2,\ Z\mapsto V-U^2$. Their sum is still $U+V$. Modulo 2 the product is $U^4+U^5$. The obstruction is visible again.

The failure of linear readings is about what their **individual halving answers** tell us. As a family they still determine the input if we retain the readings themselves.

## The first possible degree of a missed obstruction

With $d>r\ge2$ input and output directions respectively, restrict to signed linear readings, with total image the sum of the output steps. Let $k$ be the degree of the first nonzero homogeneous part of $t$ **modulo 2**, after eliminating one input step. If the full principal rotation has no half and every linear reading has one, then
$$ k\ \ge\ 2^r-1.$$
The bound is attained for every $d>r$. Thus the first possible degrees when observing with 2, 3 and 4 directions are 3, 7 and 15. This measures the first obstruction, which may occur later than the first occupied layer of $t$.

**Proof.** If $t$ vanishes modulo 2 but has no half, it is 2 times a unit and that obstruction persists in every reading. Otherwise eliminate the last step in both grids modulo 2. All linear substitutions from $D=d-1$ symbols to $q=r-1$ symbols over the two-element field occur. Choose the first $D$ images freely, with integer lifts, and set the last by subtraction from the total. Arbitrary homogeneous parts remain separate under linear substitution. Thus the initial nonzero form $F$ of degree $k$ must restrict to the zero **polynomial** on every $q$-dimensional linear subspace over this field. Testing just its values on binary tuples would be weaker.

First suppose $D=q+1=r$. The subspaces are hyperplanes. Vanishing on one forces its defining linear form to divide $F$, by choosing coordinates with that form first. There are $2^r-1$ distinct nonzero linear forms, pairwise coprime, and their product must divide $F$. For $D>r$, a form of smaller degree would vanish on every hyperplane by applying the previous dimension's result to the restriction. The same product argument forces the form itself to vanish. This proves necessity by induction.

For equality, take the product of **all nonempty subset sums** of $X_1,\ldots,X_r$ in the input. It is nonzero modulo 2 since these steps are independent after eliminating $X_d$. Under any permitted reading their $r$ images in $r-1$ independent directions are linearly dependent modulo 2. One factor vanishes. The product has order at least 3 so this suffices for halving the image. This product over the two-element field is the classical [Moore determinant](https://jtnb.centre-mersenne.org/item/10.5802/jtnb.551.pdf#page=15). For three input steps $XYZ$ has the same reduction as $XY(X+Y)$.

The case $r=1$ instead sends every step to zero modulo 2. Then $2\mathfrak m$ in the target requires divisibility by 4. The earlier [factorial estimates](rotations.md#how-wrong-can-every-separate-halving-test-be) address this distinction.

## Two output directions always suffice with nonlinear readings

For **any** finite number of input directions, a principal point has a half if and only if every forward polynomial reading into two directions has a half. In fact only a countable list of predetermined readings is needed.

One implication follows by applying the reading to the root. For the converse the case of 2 times a unit is immediate. Otherwise let the nonzero reduction of $t$ have initial degree $k\ge1$ in the $D=d-1$ free steps. For input dimension one the nonzero reduction case is impossible. For $D\ge1$ put
$$ w_i=(k+1)^{i-1},\qquad M=1+k\max_i w_i .$$
Send the free steps to $U^{M+w_i}$ and the remaining step to $U+V$ less the sum of those powers. Modulo 2 the degree-$k$ monomials produce different powers by uniqueness of base-$(k+1)$ digits. All are below $(k+1)M$, while every higher term begins at or above that cutoff. At least one term survives even with an arbitrary infinite tail. Hence that reading also lacks a half.

The list indexed by $k$ can be long to use if the first obstruction lies deep. No fixed finite list of polynomial two-direction readings suffices for all inputs of dimension at least three. After reduction each reading sends at least two independent symbols to polynomials in one variable. There is a nonzero polynomial relation between the images, since the number of monomials in two symbols through degree $m$ grows quadratically while their image degrees grow at most linearly. The relation has zero constant term because all images have zero constant term. Multiply one such relation per reading and, if needed, a further free step to reach order at least two. Lift its coefficients to binary digits. This parameter still survives modulo 2 at the source, but each reading kills it modulo 2 and hence admits a half.

**Open direction.** What is the cheapest finite collection of such readings to catch all obstructions through a fixed degree, if the cost counts both the number of readings and the deepest layer inspected? The large exponents above prove existence without optimizing that cost.

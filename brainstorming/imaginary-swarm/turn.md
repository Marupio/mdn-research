# One turn, all the layers

[Start with the two cancellations](README.md) · [Limits on locality](locality/README.md)

A shift one step along each axis is T = XY. Ask that turning after this shift give the same answer as shifting after the turn. This one choice lets us treat every diagonal copy of a calculation alike.

## A recipe on individual signed digits

In binary, remove as many common steps as possible from a cell, saving them as a factor Tᵏ. Put them back at the end. On the diagonal use J(1) = X−1. For an unmatched run of n ≥ 1 steps, the rule is

    J(Yⁿ) =  Xⁿ + XY² (Xⁿ⁻² + Xⁿ⁻³Y + … + Yⁿ⁻²)
    J(Xⁿ) = −Yⁿ − X²Y (Xⁿ⁻² + Xⁿ⁻³Y + … + Yⁿ⁻²).

The bracket is empty at n=1, and is the single unit at n=2. Multiply by the starting digit and add all answers. The correction is n−1 consecutive cells on the **next** layer. On Y⁵, for example, the complete answer is X⁵ + X⁴Y² + X³Y³ + X²Y⁴ + XY⁵. For n ≥ 1 every output display for Yⁿ needs a cell on the X axis. Eliminate X using the carry and inspect the constant coefficient in the resulting Y row. It is 2ⁿ and cannot come from terms containing Y. This exact lower bound concerns this particular J.

The same-layer contribution from any one raw layer is its transpose with signs. In the first occupied layer of a settled binary display the signs are immaterial modulo two, so **the first nonzero layer transposes**. Earlier zero digits contribute nothing. Later contributions can never move back into view.

## Why the recipe is a function of the number

Fix integer radix b ≥ 2. The finite forward grid ring is A = ℤ[X,Y]/(X+Y−b). Every display is uniquely

    P(T) + X Q(T),       T = XY,

for integer polynomials P,Q. Indeed eliminate Y via the carry and use X² = bX−T repeatedly. For uniqueness, after eliminating Y the highest degrees of nonzero P(T) and XQ(T) have opposite parity. No cancellation between those highest terms is possible. This is the [existing symmetric structure](../../research/symmetric_structure/README.md) restricted to forward grids.

In binary put s = X−1. The mirror exchanges X and Y, hence sends s to −s. Rewrite the grid as E(T)+sO(T), still uniquely, and define

    J(E+sO) = −O + sE.

This is the usual quarter-turn of a pair, applied to two symmetric parts of **one** grid. It is additive, respects all reversible carries, and squares to negation immediately. It commutes with multiplying by any polynomial in T. Check the displayed cell recipe at exponents zero and one. Each axis power at exponent n+2 is twice the previous power minus T times the power at n. The displayed rule obeys the same recurrence, using the same recurrence for the bracket sums, with n=2 for the first correction. Thus the two definitions agree.

A depth-d window settles signed counts to residues 0,…,b−1 below layer d, forwarding the quotient to both children. An exact finite computation retains the entire unswept boundary. In the window only, two grids agree if their difference is represented on layers ≥ d, the ideal Iᵈ for I=(X,Y). The cell recipe preserves that ideal. Consequently it acts on every window and on their compatible infinite towers. A signed display in this note can have a long tail when converted to standard digits. The window claim uses the [forward convention](../../research/forward_completion/README.md).

## Which products survive?

The ordinary product has s² = 1−T. A fixed multiplier taking 1 to s must take s to 1−T, whereas J takes s to −1. More generally write G = C+sD and let Fᵗ be the mirror of F. Expanding both products gives

    J(FG) − J(F)G = (T−2) Fᵗ D.

Thus exactly the symmetric factors G can be moved through J for every F. In fact one nonzero F suffices because after eliminating Y we are in ℤ[X], with no zero divisors. In that same ring no polynomial squares to −1, by degree and the integer constant case. Even the binary forward completion has no such multiplier. The one-direction face would require a square congruent to −1 modulo 4.

There is a precise price for turning J into multiplication. One may **change** the product to

    (E+sO) ⋆ (C+sD) = EC−OD + s(ED+OC) = FG + (T−2)OD.

This inherits associativity from ordinary complex pairs of integer polynomials. It gives X ⋆ Y = 2 in place of the cell XY. The shift geometry of convolution is lost. This optional product differs from adding a complex pair at every position. With ⋆ there is just one pair of polynomials along the diagonal.

## What is special to binary?

**Existence with cutoffs.** An additive J taking finite grids to finite grids, squaring to −Id and respecting every forward window exists exactly when some integer r satisfies r² ≡ −1 modulo b. The origin window is the cyclic group of residues modulo b. Every additive map there is scalar multiplication, proving necessity. Conversely prescribe the following and extend by addition and multiplication by T:

    J(1) = X−r,     J(X) = rX−(1+r²).

Two applications negate both basis elements. The constant in J(X) carries completely past the origin. Since J(Y)=bJ(1)−J(X), the same is true for J(Y). Now use the recurrence with b instead of 2. Multiplication by b advances one layer and T advances two. Induction and translation by T cover every cell. For decimal take r=3. This gives J(X)=2X−Y and J(Y)=5X−2Y. Radix three fails already at unity. In one direction every additive map on finite entries is multiplication by an integer, impossible at every radix. A one-direction *infinite* tower is a separate question.

**Mirror symmetry.** Require also that J commute with T shifts and reversing the axes reverse the turn, meaning mirror followed by J equals minus J followed by mirror. Write J(1)=p+rX with p,r polynomials in T. The mirror rule at 1 gives 2p=−br. Modulo the origin this forces b to divide 2p(0), and the origin square test makes p(0) coprime to b. Hence b divides 2. Only binary remains. There the mirror fixes E and negates sO. Anticommutation requires J(1)=sU and J(s)=V for integer polynomials U,V in T. Their product must be −1, so U and V are opposite signs of unity. Exactly the two orientations ±J survive. Necessity used only the origin window.

**Status.** Proposed proofs. The classical pair rotation and polynomial decomposition supply the algebra. Compatibility with every layer, the signed strip on the next layer and the radix restriction depend on the grid rule. [Checks and comparisons](review.md).

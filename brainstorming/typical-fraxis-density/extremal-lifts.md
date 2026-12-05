# Boundary coupling candidate for base three

This 17 November 2026 argument is a candidate for further review. The base is an integer b > 2. The display alphabet D consists of b consecutive integers, from ℓ to δ, and includes zero. The input uses the ordinary base-b symbols, the finite-prefix boundary has zero incoming carry, and a missing feeder below row zero contributes zero. We change the base and alphabet of the display experiment. We use David’s existing carry and equality.

## A finite-window estimate

The residual bound from the finite carry recurrence is I = [−δ/(b−2), −ℓ/(b−2)]. It contains zero and has length (b−1)/(b−2). Given the sum A of the feeding lifts and a phase x in the circle, take any real representative x₀. The selected lift and digit are

    e = x₀ + floor((A − b x₀ − ℓ)/b)
    g = A − b e.

The phase equation makes A − b x₀ integral. The floor makes g the unique digit in D with that residue, and (2I − D)/b is contained in I. This remains true with one missing feeder, since 0 belongs to I. The lift is monotone in A.

At the last column of a finite window, sweep backwards twice from the smallest and largest lifts in I with the given phases. These bound every other allowed boundary lift. Monotonicity propagates the enclosure. Each upper–lower lift gap is a nonnegative integer.

Under the finite-window Haar law, conditional on the deeper column, the current phase has b uniform roots. As the root varies, the digits in either sweep range once over D. Subtract the two recurrences and average over the roots. The expected new lift gap is the sum of its two feeding lift gaps divided by b. A missing feeder contributes zero in this calculation. At depth L the expected gap is therefore at most floor(length(I))·(2/b)^L. Because a nonzero gap is at least one, this also bounds the chance of a remaining lift ambiguity. To certify a digit, check its two feeding lifts.

For a concrete challenge, take b = 3, D = {0,1,2}, I = [−2,0], and both feeder phases 1/4. Take both lower lifts −7/4 and both upper lifts −3/4. The sums are −7/2 and −3/2, a gap of two. The three parent roots are 1/6, 1/2 and 5/6. The lower sweep selects lifts (−11/6, −3/2, −7/6) with digits (2,1,0). The upper sweep selects lifts (−5/6, −1/2, −7/6) with digits (1,0,2). Thus the mean lift gap is 2/3, even though the bulk interval has length two. This tests one step only.

## The separate finite-prefix question

Bulk frequencies control a spatial average. Existence of the original display requires convergence at each fixed cell as more input digits are supplied.

For a fixed row i, take the strip of rows 0 through i. Its phases at a given column determine all columns farther from unity by the triangular relation, starting with row zero. The phase dynamics towards larger s is an onto map of the (i+1)-torus. In the opposite direction the phases in the earlier column are independent uniform roots conditional on the next column. For a fixed i, the column frequencies in rows 0,…,i are b^s times rational polynomials in s of distinct degrees. A nontrivial integer character therefore gives a nonzero polynomial times b^s. Its first difference is also a polynomial times b^s and gives bounded value multiplicity. The L² Weyl argument should give full column Haar distribution for almost every input simultaneously for all i.

Choose L so the extremal estimate is strictly below one. There should be positive-density columns in every fixed strip where the extremal sweeps agree on the row-i lift L columns back. Such a certificate should persist in the truncated phases once the input prefix is long enough. The extremal boundary lifts can jump only when a boundary phase hits an endpoint of I modulo one. Away from these cuts, use local continuous real representatives. The recursion selects a digit by a locally constant integer relation, so the lift gap remains the same. Each boundary cut has Haar measure zero. On the full-measure set of streams following the strip law, there would thus be certifying columns arbitrarily far from unity. For a fixed cell in row i, start at any such column farther out and sweep towards it using the already settled feeder lifts in row i−1. At row zero there is no lower feeder. This is the step to attack. It uses actual finite-prefix phases and bounded residuals, so success would supply the missing existence result in base three.

The known comparison is the Haar/Bernoulli coding for the lopsided polynomial b−X−Y. The work specific to this question is the strip equidistribution and the persistence of a certificate under the MDN truncation. [Li and Liu, Corollary 1.2](https://arxiv.org/abs/2108.09907)

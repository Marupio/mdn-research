# Can a derivative on one grid respect a quarter-turn?

**Look for the first asymmetric layer of the settled slope.** That is exactly
where turning a unit perturbation before and after differentiation first gives
different answers. For the fifth power, *every* input passes the first four
layers. At the fifth layer some fail.

One input is one whole signed forward grid. A binary carry replaces two
copies of a cell by one copy at each forward neighbour, so X+Y=2. Use the
[one-grid turn](../../imaginary-swarm/turn.md), which sends 1 to X−1
and X to −Y. Products here are ordinary grid convolutions.

Try squaring at the input X. Add a formal perturbation εh and keep the
coefficient of ε. The response is 2Xh. With h=1 the two orders give

    turn the response          J(2X) = −2Y
    respond to the turn        2X(X−1) = 2X²−2X.

Their difference is 2XY−4 using the carry. The first term starts on layer
three after carrying. The second gives one digit each at X² and Y² on layer
two. Now just settle the slope 2X. Its two digits are X² and XY. Reflecting
across the diagonal replaces X² by Y². The mismatches are precisely those
same two cells.

## What is being tested?

Proposed proofs below, unreviewed. Work in A=ℤ[X,Y]/(X+Y−2), with a
polynomial f in a separate input z and coefficients in A. Keep the digital
shifts fixed. The linear response to h is L(h)=g h with g=f′(z), by binomial
expansion. Equivalently for a perturbation starting on layer r the nonlinear
remainder starts no earlier than layer 2r. This is a formal derivative of a
specified polynomial, not a derivative recovered from a finite table of
values. Depth d sees layers 0 through d−1, retaining the full outgoing
boundary separately.

The Cauchy–Riemann test is JL(h)=L(Jh) for every h. Put s=X−1, T=XY and
write g=C+sD uniquely with C,D integer polynomials in T. Reflection,
denoted by a bar, sends s to −s. Applying J(E+sO)=−O+sE gives

    JL(h) − L(Jh) = (T−2)D h̄.
    g − ḡ         = 2sD.
    (T−2)D − 2sD  = −X²D.

Write ord for the first occupied layer after settling, with ord(0)=∞.
Orders add on multiplication. Indeed the leading layers multiply as
homogeneous polynomials in two formal positions over the binary field,
since carries go strictly farther. Such polynomials have no zero divisors.
Every nonzero grid has a first layer by [window uniqueness and
separation](../../../research/forward_completion/README.md).

Consequently the first two expressions at h=1 start on layer 1+ord D
if D is nonzero, and the last starts one layer later. Subtraction on the
first differing layer just marks the differing cells. Reflection commutes
with settling. This proves the opening claim, and h=1 suffices for every
depth since no other h can bring the defect earlier. A perturbation starting
on layer r delays it by exactly r.

**Everywhere on finite grids.** The only polynomials passing exactly everywhere
are f(z)=c+az with arbitrary c and symmetric a. Indeed at all ordinary
integer multiples of unity the polynomial f′ must agree with its
coefficientwise reflection. Infinitely many roots in this domain force
symmetric coefficients. Testing at every integer multiple of X then forces
each coefficient of positive degree k in f′ to annihilate Xᵏ−Yᵏ. These
powers differ already in their leading cells, ruling out every positive k. Conversely symmetric slopes
commute with J. Composition obeys the usual chain rule. Products need
not pass, as the product of two identity maps already shows.

**At one point.** The cube passes exactly when z equals either its mirror
or its negative mirror, because 3(z²−z̄²)=3(z−z̄)(z+z̄). Its first failing
layer is the sum of the orders of those two factors. For the square it is
one plus the first asymmetric layer of z.

## How long can a power pass everywhere?

For f(z)=zⁿ, n≥2, the earliest failing layer over all inputs is

    n even       1 + ν₂(n)
    n odd        min(n−1, 2 + ν₂(n−1)),

where ν₂ counts factors of two. Thus z⁵ passes at depth four, although
its values there cannot come from an affine polynomial. The values at
0 and 1 would force the identity, and X⁵ and X already differ there.

Here is the pointwise calculation. Set m=n−1, v=ord z, a=ord(z−z̄),
b=ord(z+z̄). Omit zero input, which always passes. Take ν₂(n) plus the
following order of zᵐ−z̄ᵐ.

* If a=v the leading layers differ and the order is mv. Distinct nonzero
  binary homogeneous polynomials have distinct mth powers by unique
  factorization.
* If a>v and m is odd, the order is (m−1)v+a. After removing z−z̄ the
  leading layer sums m identical terms, an odd count.
* If a>v and m is even, the order is (m−2)v+a+b+ν₂(m)−1. First strip
  the odd exponent as above, then factor successive differences of
  squares. The first two factors give a+b. For each k≥1 the sum
  z^(2ᵏ)+z̄^(2ᵏ) has order 2ᵏv+1. Indeed the corresponding difference
  has order at least 2ᵏv+2 by the first squaring and induction, so adding
  twice the reflected power gives the stated order.

In particular the exact passing set for every even n is the symmetric
grids, and for every odd n≥3 it is the union of symmetric and
antisymmetric grids. Only an infinite a or b can give an infinite order.

For v≥1 the minimum mv at fixed v is attained by Xᵛ. For v=0 both
a and b are at least one. At layer one z−z̄ has either no digits or
both X and Y, and adding 2z̄ switches the two possibilities. Hence
a+b≥3. The input 1+X has a=1,b=2, attaining both unit bounds. Taking
the smaller bound gives the formula. These arguments use classical
polynomial algebra. The visible mismatch pattern and the extra layer
for unit inputs with even m rely on the two-child binary carry.

## Finite check

Run `python3 brainstorming/calculus-swarm/intrinsic/check.py` from the
repository root. For all 64 three-layer binary displays with zero higher
input and n=2 through 10, the direct signed turn and carry sweep agreed
with the predicted first defect and its pattern at depth nine. All 576
tests passed, checking each outgoing boundary by eliminating Y. The
observed minima in exponent order were 2, 2, 3, 4, 2, 3, 4, 5, 2.
The sweep uses the repository Python implementation. No native library
comparison or claim of novelty is made here.

# Two heaters each, on a common layer

**Prediction after the search.** No two against two, even across layers.
I can rule it out on **one common layer of any degree** (proof proposed
here, unreviewed), and across layers 0 through 9 (exact finite check).
The mixed-layer prediction remains open here.

A heater mark at 222 means a positive count of $X^2Y^2Z^2$ in the source
$Q=-LF$. Compare two such source displays by measuring their respective
*fields* on all three faces, including inward derivatives. For example,
on layer six the measurements can confuse 27 marks at 222 with two each
at 033, 303 and 330. To check this by hand, write
$E_{ijk}=X^iY^jZ^k/(i!j!k!)$. One derivative just lowers its index by one.
Apply the mixed derivatives minus the pure second derivatives to
$72(E_{233}+E_{323}+E_{332})$. The terms lowering two indices by different
amounts cancel, leaving exactly the stated source difference. Every field
term has at least two of each step, so the difference and its first
derivatives have empty face slices. This is a rational field calculation,
with common integer rescaling allowed. **All** four-cell ambiguities on
one layer split one against three in this way.

## Why the field search is finite

Use the [flux conventions](../../source-swarm/flux/README.md) on finite
signed integer grids, allowing rationals for linear algebra. An invisible
field difference is divisible by $(XYZ)^2$. Indeed, a blank X face gives
a factor X modulo $S-2$, where $S=X+Y+Z$. The inward derivative then
reads twice the remaining factor on that face. Repeat for Y and Z. These
three distinct linear factors are relatively prime in pairs in the
polynomial ring obtained by eliminating Z by a reverse carry.

If the source degree is at most $n$, this field has degree at most $n+2$
in the two remaining shifts. Otherwise its top part is harmonic and
divisible by $X^2$, impossible since its lowest X power produces a unique
lowest X power under $L=\partial_{XX}-\partial_{XY}+\partial_{YY}$.
The multiplier of $(XYZ)^2$ thus has degree at most $n-4$. Lift it to
layer $n-4$ by multiplying each term by enough copies of $S/2$. This keeps
all outgoing counts. A homogeneous display at a fixed layer is unique
since a nonzero multiple of $S-2$ has distinct lowest and highest layers.

A rational source on either side has a rational field. In two shifts
integrate its negative twice in X, then correct the residual recursively.
Every residual has lower Y degree. Add the invisible field difference to
one solution and clear denominators on both sides.

## Proof for a common source layer

Introduce separate bookkeeping variables $u,v,w$. Reverse the indices of
each divided power by recording $E_{ijk}$ as
$u^{N-i}v^{N-j}w^{N-k}$ for $N=n+2$. All field indices are at least two,
so each differentiation multiplies the record by its bookkeeping variable.
Thus the reversed source difference is divisible by
$$
 P=u^2+v^2+w^2-uv-vw-wu.
$$
Remove any common monomial, which cannot divide P except trivially.
The remaining real homogeneous polynomial has degree $D\ge2$ if nonzero.

Each variable must be absent in at least two terms. For example, setting
the bookkeeping variable $u$ to zero leaves a nonzero multiple of
$v^2-vw+w^2$, which cannot be one term. With at most four terms this
forces at least two pure powers, say $u^D,v^D$, by counting six absences.
Three terms would have to be three pure powers.

On the complex line $u+\omega v+\omega^2w=0$, with $\omega$ a primitive
cube root, P vanishes. At $w=0$ the two pure powers alone cannot cancel
to second order on that line. Hold $v=1$ and vary $w$ there. The first
power has nonzero derivative and the second is constant. This rules out
three pure terms alone.

* With just two pure powers the others must be $v^a w^{D-a}$ and
  $u^b w^{D-b}$ with $0<a,b<D$. At $u=0$, the ratio $w/v$ is a primitive
  sixth root. Real cancellation requires $3\mid D-a$, and likewise
  $3\mid D-b$. Both extra terms then vanish to second order at $w=0$,
  impossible.
* With three pure powers, the fourth term must have every exponent at
  most one by the same derivative test. Degree two would give $uv$ up to
  permutation, impossible at $u=0$ since a primitive sixth root squared
  is nonreal. Degree three gives $uvw$. The identity
  $(u+v+w)P=u^3+v^3+w^3-3uvw$ gives the only ratio, since cancelling
  one term between two relations would leave at most three.

Reversal and factorial scaling preserve signs. The three pure cubes
always oppose the fourth term. This also shows how to generate every
such relation by adding a common nonnegative index triple to the opening
example *in divided powers*. The polynomial factorization is classical.
The sign conclusion uses the finite field and face model. No novelty claim.

## Mixed layers and the strongest objection

Lifting mixed layers spreads one cell over many positions. The four-term
proof no longer applies. Run
`python3 -B brainstorming/two-swarm/search/scout.py 4 9` with SymPy.
The script lifts all source columns to the chosen layer, removes the span
of invisible field sources by exact left nullspace, then projects away
each pair of independent columns. Proportional residuals give every
four-column dependency. It also checks independence through triples.

At degree four the 35 cells yield 20 ordinary carry dependencies and the
known $4XYZ$ against $X^2Y^2+Y^2Z^2+Z^2X^2$ control. At degree nine
the 220 cells yield 165 carries and 22 further dependencies, all one
against three. The bound is on the input displays, with no truncation
of measurements and no bound on integer counts.

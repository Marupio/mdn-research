# Can two heater locations mimic two others?

**Proposed computer-assisted proof, [internally reviewed](../review/README.md).** With at most two positive
cells per source, all three exact field faces and inward derivatives determine
even the occupied addresses and counts before carrying. Assume finite signed
integer fields, nonnegative exponents, the full carry X+Y+Z=2 and Q=−LF
as in [flux](../../source-swarm/flux/README.md). Retain every outgoing carry.

A cell is a pile of copies of one monomial. Subtract two possible source
lists, collecting identical addresses. Look at the corner shared by the Y
and Z faces. For a cell at (i,j,k), count j+k steps from that corner.
The smallest count must occur at least twice. For example, in the known
control 24XYZ − 6(X²Y²+Y²Z²+Z²X²) the counts are 2,2,4,2.
Replace X by the formal carry expression 2−Y−Z. At degree two the
remaining terms are 48YZ−24Y²−24Z². Weight each coefficient by j!k!.
The resulting row is −48,48,−48. It passes the corner test below.
The control really is invisible since its difference field is 3(XYZ)².
It has three negative addresses, which matters in the proof.

## Two readings per layer

In the difference field the blank faces and fluxes imply divisibility
by Y²Z² after eliminating X. Indeed a zero Y slice kills its tangential
derivative, so the normal reading is twice the first Y coefficient.
Likewise for Z. In this representation L is ∂YY−∂YZ+∂ZZ.
Use a formal weight t satisfying t²=t−1, so every sum records two ordinary
coefficients in the basis 1,t. This assigns no value to a grid axis.
On every homogeneous degree of Q the sum of coefficients weighted by
j!k! t^j vanishes. Each field term contributes a multiple of
1−t+t², since all three derivatives exist. Repeat at each corner.

For one row set J=j+1, K=k+1, N=J+K. Its contribution at degree j+k
is W = (signed count) 2^i j!k! t^j. At the next two degrees the
contributions divided by W are

    −i(K+Jt)/2
    i(i−1)[K(K+1)+2JKt+J(J+1)t²]/8.

These follow by expanding the carry expression. The six powers of t are
the six directions of a regular hexagon. The sign shifts direction by
three. A leading group confined to a closed semicircle with a direction
in its interior cannot cancel. Neither can a single direction.

## Why there are only a few gaps to check

If exactly two rows tie at the minimum m, their W's are opposite, so
their j's differ by a multiple of three. With no third row at m+1,
the next reading forces equal iJ and iK. Adding gives equal i, then
identical cells unless both i vanish.

That exception is impossible. Let j₀,k₀ be the smaller j and smaller k
of the two rows. Then j₀+k₀≤m−3. For the other two corners we need
another row with i+j≤j₀ and another with i+k≤k₀. No row can do both.
Thus each other corner has exactly two minima, including one original
row whose omitted exponent is positive. Each needs a third within one.
The other original row is at least three away, and using the other new
row would give j+k≤j₀+k₀+1. This is impossible.

For each corner subtract its minimum from its column of distances.
Each sorted column therefore reads 0,0,l,h with l=0 or 1 and h≥l.
With fewer than four rows, two distinct rows cannot tie at all three
corners, and three rows would have at most a single 1 per column.
All row sums have the same parity because the original distance sum is
twice total degree. Three distinct rows then require three different
unit vectors. At each minimum their tied j's differ by one, impossible.

Write r for a row of three gaps. Its exponents, up to a common translation,
are floor(sum(r)/2)−r_axis. One more filter comes from the linear harmonic
readings in the [flux identity](../../source-swarm/flux/README.md).
The signed sum of vectors (i+1,j+1,k+1) with strictly positive weights
per unsigned cell is zero, absorbing the positive denominator into each
weight. Hence so is the signed sum of the three distances plus two each.
Choose the sign with smaller total weight. It must have a positive gap
in every nonconstant column (some row of that sign per column), since
the common component is strictly positive. The code skips constant columns.

## The test at a double minimum with just one row C at m+1

Name the tied cells B,A. The signed direction of C relative to B must be
that of the difference B−A of i(K+Jt), by the second reading above.
If that direction is ±(t−1), the coordinate sum forces equal i and the
sign fixes the order of the j's. Otherwise swap B and A to remove a minus
sign, and swap j and k if needed so the difference points along t.
(Swapping the two coefficients sends 1 to t.) Write

    A = (i, J, K)        B = (i+e, J+d, K−d)       C = (h, J+D, K+1−D)

in the shifted convention for J,K. Here h denotes C's omitted exponent.
The constant coefficient gives iK=(i+e)(K−d) and the coefficient sum
gives eN>0. Thus i>0 and d>0, hence d≥3 by the minimum tie.
In particular B has larger gap in the i+j column by e+d.

If the fourth gap exceeds two, the next layer involves just A,B,C.
Their leading weights relative to B are −1,1,eNt/2. Substituting in
the third reading for A,B and second for C gives

    2Nh(J+D) = (N+1)[2iJ+(e−1)N],
    2h = 2i+e−1−iK(1+d/e)/(N(N+1)).

For a check, the bracket in the third reading reduces to
(K−J)(N+1) + [N(N+1)−K(K+1)]t. The change B minus A of
i(i−1)K(K+1) is iK(e+d). Subtracting J times the second equation
times N from the first shows D>0. If e≥3 then h>i since i<eK/d
and the subtracted fraction is less than 1+e/d≤e−1.

## Exhausting the unbounded cases

Run `python3 -B brainstorming/two-swarm/uniqueness/check.py`.
For each column keep 0,1,2 exact and represent a larger gap by 3 through
14 modulo twelve. Only one entry per column can grow. Adding twelve
changes exponent differences by multiples of six, preserving phases.
Distinct rows remain distinct because a repeated large entry in a column
is impossible. Sort columns by their reduced multisets, then sort rows
and choose first sign positive. This leaves three sign choices.

The main objection to a residue search is that a large lift can reverse
an exponent comparison. In [the checker](check.py) growth allows any
comparison that could become true by adding twelve repeatedly. A difference
can grow if a different column of its first row grows, or that column of
its second row grows. For e≥3 we apply the test only if the positive
residue excludes 1 and 2 or its representative is at least three and
cannot decrease. These relaxations may retain impossible cases.

Only the following reduced rows survive, with H=10 modulo twelve.

    + 0 0 2
    − 0 1 1
    + 0 2 0
    − H 0 0

At the first corner the leading three have consecutive j's and identical
i. That i is positive since the fourth cell has 1 + H/2 fewer X steps.
Their weights must be proportional in increasing j order to 1,−t,t².
The next layer thus requires the weighted sum of j to vanish since
K+Jt=N+J(t−1) and the fourth cell is absent. But −t+2t²=t−2 is nonzero.

The earlier [control checker](../../source-swarm/flux/check.py) passed,
as did the residue enumeration. The latter checks the control's leading
tests too. The proof depends on the algebra and the completeness of the
enumeration, pending external review. The factorial recurrence is
elementary. The gap restrictions concern these specific carry and
observation rules. No novelty claim.

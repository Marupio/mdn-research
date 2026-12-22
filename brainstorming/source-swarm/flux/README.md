# Can one face detect a heater?

**Yes, given exact field values on all three faces and a source writable
with nonnegative counts.** One weighted reading of the normal derivative
on any one face suffices to distinguish heating from zero. Even all three
derivative grids can confuse one heater cell with three. At a finite cutoff,
heating can escape detection for arbitrarily many extra layers.

One cell of the field $F$ at $(i,j,k)$ means $X^iY^jZ^k$. The source is a
second grid $Q=-LF$, with the [symmetric Laplacian](../../calculus-swarm/boundary/README.md).
Take one field mark $F=XYZ$. No face sees it. Each mixed derivative
removes two different steps, so $Q=X+Y+Z=2$ by one reverse carry.
Now look inward from the X face. Count twice the marks one X step inside,
then subtract the Y and Z derivatives of the zero-X slice of that same
display. Form this combination before reducing by face carries, since
the derivative sum alone depends on the display. Here the raw slice
is empty, so the instrument sees $2YZ$, or $Y^2Z+YZ^2$ after carrying.
That reveals the hidden source.

## Why it works for every nonnegative source

*Proof proposed here, unreviewed.* All grids are finite signed integer
polynomials in forward shifts, equal up to reversible carries. Write
$S=X+Y+Z=2$. A face $T_X$ retains the zero-X slice with its two-direction
carry. Use the inward flux
$N_X=T_X(2\partial_X-\partial_Y-\partial_Z)$ and cyclic permutations.
This scaling keeps counts integral. The derivative kills the carry relation.

Use the following rational **readings** on cell counts, extended by addition.
For $n=i+j+k$ put
$$
 J(X^iY^jZ^k)=\frac{2^{n+2}i!j!k!}{(n+2)!},\qquad
 G_X(Y^jZ^k)=\frac{2^{j+k+1}j!k!}{(j+k+1)!}.
$$
Each cell's weight doubles when summed over its forward neighbours,
so the readings respect carries. They are linear measurements of the grid.
They assign no scalar values to the shifts.

For any test grid $H$, direct cancellation gives
$$
 2J(HQ+F LH)=\sum_a G_a((T_aH)N_aF-(T_aF)N_aH).
$$
Indeed $J((\partial_a-\partial_b)P)=G_b(T_bP)-G_a(T_aP)$ on each
monomial by the factorials. Apply this to
$P=H(\partial_a-\partial_b)F-F(\partial_a-\partial_b)H$
and sum over unordered pairs, using $2L=\sum_{a<b}(\partial_a-\partial_b)^2$.

Choose $H=YZ(Y+Z)$. Its two pure second derivatives sum to $2(Y+Z)$,
cancelled by the mixed term. Its Y and Z faces vanish. Thus the three
known faces and just $G_X((T_XH)N_XF)$ supply $2J(HQ)$. In the opening
example this is $64/15$. Every nonempty nonnegative source contributes
strictly positively. The same argument compares two fields if the
**difference** of their sources has such a representative.

## Locating a single mark using all faces and fluxes

*Proof proposed here, unreviewed.* Suppose $Q=cX^iY^jZ^k$ for an unknown
nonzero signed integer $c$. The identity supplies $J(HQ)$ for any harmonic
test. Take $H=1$ to get $w=J(Q)$, then use the three linear tests to get
$p_a=J(aQ)/(2w)$. The factorials give
$(p_X,p_Y,p_Z)=(i+1,j+1,k+1)/d$ where $d=i+j+k+3$.

If two proportions differ, order the shifts as $a,b,e$ with $p_a\ne p_e$.
The harmonic test $H=(a-b)^2-(b-e)^2$ gives
$$
 \frac{J(HQ)}{4w}=(p_a-p_e)\left(1-3p_b\frac{d}{d+1}\right).
$$
This determines $d$ because $p_b>0$. If all three agree, use
$H=\prod_a(3a-S)$ instead. It equals $27XYZ-9S(XY+YZ+ZX)+2S^3$,
hence is harmonic, and gives $J(HQ)/(8w)=4/((d+1)(d+2))$.
Both formulas follow by inserting the factorials. Now $dp_a-1$ gives
each exponent and division by the cell reading gives $c$. This assumes a
compatible field exists.

## Two limits

**Exact ambiguity.** Let $r=XYZ$, $q=XY+YZ+ZX$ and
$B=X^2Y^2+Y^2Z^2+Z^2X^2$. Differentiation gives
$-L(qr)=12r$ and $-L(r^2)=8r-2B$. Thus $2qr$ and $2qr-3r^2$ produce
$24r$ and $6B$ respectively. Both fields have blank faces and identical
fluxes since their difference contains two of every step. The sources
differ, as their X faces already show. This also supplies a signed source
invisible to every face and flux by taking the difference.

**Finite delay.** Compare settled digits on layers below depth $h$, keeping
outgoing carries for later and taking zero incoming carries. For $m\ge5$
use $F=r^2+2^m r$. Every face is blank. Its X flux $2^{m+1}YZ$ first
appears on layer $m+3$, likewise cyclically. Yet
$$
 Q=8r-2B+2^{m-3}S^4
$$
has a nonnegative expansion. Its first layer is 5 because $-2B$ carries
to $-SB$ with odd counts there, and the other terms start at 6 or later.
Thus even seeing a fixed number of extra flux layers beyond the source
window cannot guarantee detection. The input field needs one extra layer
for reliable flux and two for the source.

Green's identity and harmonic tests are classical. These formulas concern
the stated binary carry, integer fields and observations. No novelty claim.
Run `python3 -B brainstorming/source-swarm/flux/check.py` with SymPy.
The [checker](check.py) checks the identities on examples, 165 individual
cells through layer 8 and ten delays. The general claims rely on the proofs.

# How far can three blank faces pin down the interior?

A harmonic field is usually determined by its boundary. Here one mark at
$(i,j,k)$ means the cell $X^iY^jZ^k$. Each face keeps the cells with one
exponent zero and uses the two remaining carry directions. The question
is whether two harmonic grids with identical face readings must match.
Subtract them and look for a grid with three blank faces.

**Yes for exact finite polynomials. In binary the first ambiguity is at
depth 6 for a visible derivative test, but at depth 13 if the grids must
actually be harmonic.** Depth $n$ sees settled layers $i+j+k<n$.
Carry two copies to one at each forward neighbour. Retain the outgoing
residual for any deeper comparison. No incoming digits from negative indices.

Try the single interior mark $X^2Y^2Z$ at depth 6. Each second derivative
counts ordered pairs of steps to remove. Removing two X steps gives two
copies of $Y^2Z$, removing one X and one Y gives four copies of $XYZ$
with a minus sign in the Laplacian. Every term is even, so carrying moves
everything from layer 3 past the last trustworthy output layer 3. The
faces and the visible Laplacian agree with zero. One layer later the
unchanged example fails.

## Proposed proofs, unreviewed

Work in $\mathbb Z[X,Y,Z]/(X+Y+Z-b)$, $b\ge2$. Faces are quotients by
the corresponding shift ideal. With $U=\partial_X-\partial_Z$ and
$V=\partial_Y-\partial_Z$, set $L=U^2-UV+V^2$. Eliminating Z by the
carry makes U and V ordinary formal partial derivatives in X and Y.

**Exact uniqueness.** Introduce a coefficient symbol $\omega$ satisfying
$\omega^2+\omega+1=0$, with conjugate $\omega^2$. Write $w=X-\omega Y$.
In characteristic zero over the extended coefficient field, $L$ is
$3\partial_w\partial_{\bar w}$ by the chain rule. Thus only pure powers
of w and its conjugate occur in a harmonic polynomial. A blank Y face
forces the form $Q(w)-Q(\bar w)$, taking Q without constant term.
A blank X face forces all powers in Q to be multiples of three.
On the Z face, $Y=b-X$, so the arguments are
$-\omega^2(X+\omega^2 b)$ and $-\omega(X+\omega b)$.
Absorb the rotations into Q, replacing Q by $Q(-T)$ in both terms.
The two translates cannot agree. For highest degree d the coefficient
of degree $d-1$ in their difference is the leading coefficient times
$d(\omega^2-\omega)b$, nonzero. Thus Q must vanish. This proves
uniqueness for compatible data, without an existence claim.

**Visible test in binary.** Put $I=(X,Y,Z)=(2,X,Y)$. Compare inputs
modulo $I^n$ and outputs modulo $I^{n-2}$ for $n\ge2$. A first occupied
layer of degree r is an ordinary homogeneous polynomial over the binary
field in three independent shifts, since carries move strictly forward.
Equivalently use independent X,Y,S with $S=X+Y+Z$ marking the leading
layer of 2. Blank faces require every leading monomial to contain XYZ.
On this layer L reduces to the sum of the three mixed partials modulo 2.
At degree 3 it sends XYZ to S. At degree 4 it sends $X^2YZ$ to $X^2$
and likewise cyclically. These are injective. Degree 5 admits the opening
example. Multiplication by 2 shifts the example one layer later at a time.

**Genuine harmonic inputs in binary.** For a first nonzero layer r of an
exact harmonic polynomial the same pure-power decomposition survives
reduction, now over the four-element field. Indeed the coordinate change
has determinant $\omega-\omega^2$ of norm 3, invertible modulo every
power of 2. One may allow odd denominators throughout. In coordinates
$w,\bar w$ a degree j coefficient contributes first on layer j plus
its exponent of 2. Every factor 2 contributes one S. Thus the leading
layer is a sum of pure powers with coefficients in $\mathbb F_4[S]$,
including a possible constant in the shifts w and its conjugate.
This argument uses exact harmonicity before reduction.

The first two blank faces again force $Q(w)-Q(\bar w)$ with only positive
powers divisible by three, now with S-dependent coefficients. The third
requires $Q(T+S)=Q(T)$ by the same face computation in characteristic
two, with S replacing b. Invariance under $T\mapsto\omega T$ gives
invariance under translation by every $aS$ for $a\in\mathbb F_4$.
Each of these four distinct roots has the same multiplicity as zero,
at least three. Hence $r\ge\deg_T Q\ge12$.

Equality occurs. Take the coefficient of $\omega$ in
$(w^4+8w)^3$ in the basis $1,\omega$. This is an integer harmonic
polynomial. Its leading expression uses $Q(T)=(T^4+S^3T)^3$, invariant
under both operations above. The coefficient of $\omega$ amounts to
subtracting the conjugate and dividing by $\omega-\omega^2$, a unit
modulo 2. The leading difference is nonzero by independence of the two
coordinates. Multiplying by powers of 2 gives ambiguity at every depth
from 13 onward.

The harmonic change of coordinates and finite-field symmetries are
classical tools. The two cutoffs concern this specific carry and these
face observations. No priority claim.

## Direct check

Run `python3 brainstorming/calculus-swarm/boundary/check.py` with SymPy.
The [checker](check.py) differentiates in three shifts and sweeps signed
counts. It finds 18 interior marks on layer 12 and the first Z-face
marks at $(4,9),(5,8),(10,3),(11,2)$ on layer 13. The lower bounds
come from the proofs.

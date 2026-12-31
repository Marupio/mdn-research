# What is a step forward?

[Try the three routes and the spiral comparison](time.html) · [Where the rates come from](velocity.md) · [Independent checks](time_check.py)

[A simple prediction from the difference in X and Y step counts](balance.md)

Imagine three copies of the same point at (1, 0). All three use the 110
rotation per unit of time. One clock advances by X, a second by Y, a third
by 1. After one step they disagree. Give the first clock Y, the second X
and the third another 1. They agree exactly, in every layer.

The reason is a single carry. Two ones at unity become one at X and one
at Y. The three routes have reached the **same time**.

| Time T | Time edge readings | First five layers of B |
|:---|:---:|:---|
| 0 | 0, 0 | 0 00 000 0000 00000 |
| X | 2, 0 | 0 00 000 1100 00000 |
| Y | 0, 2 | 0 00 000 0110 00000 |
| 1 | 1, 1 | 0 00 110 0000 00000 |
| X + Y = 2 | 2, 2 | 0 00 000 1010 01100 |
| XY | 0, 0 | 0 00 000 0000 01100 |

**Try +XY from zero.** Both edge readings still show zero. The point has
moved. The first two directions are only the beginning of MDN time.

## How the point knows the time

Keep the binary forward rule $2=X+Y$. Time T is a third MDN alongside
the two coordinates A and B. Time begins at zero. Fix the compass and
the [half-angle per unit time](velocity.md) $\Omega$. Our model is

$$
H(T)=T\Omega,\qquad P(T)=(\cos(2H(T)),\sin(2H(T))).
$$

The functions here are the formal grid series. This extension uses
ordinary MDN multiplication in both directions. Its motivation is the
[addition law](rotations.md#addition-of-angles). Adding any two time
increments composes the corresponding turns, exactly as for ordinary
integer ticks. The entire walk depends on the sequence. The endpoint
depends only on its sum. With T and the rate both adjustable, the point
by itself determines only their product in half-angle coordinates.

We chose a forward step to **add** any one cell $X^iY^j$ to T. Multiplying
time by X would shift the existing time grid and leave a zero clock stuck
at zero. Real seconds, a preferred order of all MDNs and an ordering
of X versus Y have not been assumed.

## A clock inside the time grid

*Proof for finite sequences of these one-cell additions. Independent
review is open.*

**After k steps from zero, the complete settled time grid has exactly k
ones.** Each addition supplies one. Each carry takes two and sends one to
each forward neighbour. We still have to rule out an endless stream
disappearing across the boundary.

Beyond the last layer of the raw input, the number of incoming copies
cannot increase. Each settled 1 decreases the number carried onward by
one. If the stream lasted forever, this nonnegative integer count would
eventually stabilise at a positive value. All incoming counts at each
cell would then be even. The first occupied cell from the X end would
send half its copies to the first occupied cell on the next layer.
Repeated exact halving of a positive integer cannot continue forever.
So the carry ends and we have accounted for every copy.

For this choice of forward motion, height in the drawing can therefore
be recovered from the complete finite T. It is an ordinary reading of
the grid, independent of the route. A nonempty forward path never returns
to its exact starting time. Two times at the same height can be different,
so this gives a partial order by reachability. The argument does not
extend the finite count to arbitrary completed grids. For instance a
single occupied cell moving farther and farther out approaches zero in
every fixed window while its count remains one.

For steps restricted to 1, X and Y there is a second way to recover the
height. Read each entire edge of T as a binary stream, unity first. One
copy of a carry stays on the edge and the other leaves forever. After
$c$ ordinary steps, $a$ X steps and $b$ Y steps the readings are
$(c+2a,c+2b)$. Their average is $a+b+c$. The interior XY step shows where
that shortcut breaks. The full count still works.

## How many times can a point distinguish?

Let the first nonzero layer of $\Omega$ be $r$. If two times first
differ on layer $d$, their half-angles first differ on layer $d+r$.
The leading patterns multiply as nonzero polynomials over the binary
field, with carries going strictly outward. The relative rotation first
differs from home on layer $d+r+1$, by the [doubling law](rotations.md#addition-of-angles).
Composing both points with the same inverse preserves agreement at every
cutoff. Thus a nonzero fixed rate distinguishes all distinct full times.

At $n$ visible point layers the point distinguishes **exactly** the first
$m=\max(0,n-r-1)$ time layers. For both examples $r=1$. When $m\ge1$,

| Allowed increments | Distinct visible points | At five layers | At eight layers |
|:---|---:|---:|---:|
| Only 1 | $2^m$ | 8 | 64 |
| Only X and Y, in any order | $2^{2(m-1)}$ | 16 | 1,024 |
| Any single cell | $2^{m(m+1)/2}$ | 64 | 2,097,152 |

Each row counts the union over all walks using those steps. X and Y alone
cannot change the unity digit, so the first two sets need not be nested.
Doubling moves the leading layer out exactly once. That gives the unit
clock period, and each directional step has period $2^{m-1}$. Their two
independent boundary readings distinguish every pair of residues. Finally
the first $m$ diagonals have $m(m+1)/2$ freely writable bits. We can
reach a desired pattern by adding each occupied cell once.

For 110 the rate is X times a unit. Its reachable half-angles are
exactly the grids with zero Y edge. Additional time directions by
themselves do not make this one turn cover the entire circle.

## The phasor connection

At five layers for 110, there are two hands in the drawing. The first
records the 110 count modulo eight. The second records the 0110 count
modulo four. For one step of X-time the counts advance by $(2,-1)$.
For Y-time they advance by $(0,1)$. The total is $(2,0)$, exactly two
ordinary ticks. On the second hand we see counter-rotation and cancellation.

For each row clock of size $M_j$ and count $c_j(T)$ we draw

$$
z_j(T)=\exp(2\pi i c_j(T)/M_j).
$$

Every hand obeys $z_j(X)z_j(Y)=z_j(1)^2$, because the counts add when
times add. Over ordinary ticks the hand turns at a constant phase
increment. In engineering the [phasor](https://isl.stanford.edu/~abbas/ee101_lectures.pdf#page=200)
is the fixed complex amplitude after a common frequency is factored
out. Our projection sums rotating complex vectors that may have different
frequencies. It is a finite Fourier sum on an ordinary tick walk. The
complex **sum** need not obey the multiplication law of a single hand.

The view retains the same hands for all three routes, choosing the ones
that respond to 1, X or Y. Their lengths are proportional to $0.72^j$
and normalised to sum to one. More general time cells can move other
clocks. B and A are computed independently of this drawing. Projected
overlap and distances have no role in deciding equality.

The comparison below the experiment uses three real parameters.

* A constant-amplitude complex exponential traces a helix with height.
* For negative real $x$ and the [upper value of the logarithm](https://dlmf.nist.gov/4.2#E7),
  $x^x=|x|^x e^{i\pi x}$. This is a constant phase rate with a changing
  length. Other choices of logarithm change the phase. Real rational-root
  conventions can give a different picture.
* In the [convergent zeta series](https://dlmf.nist.gov/25.2#E1) for
  $\sigma>1$, the $n$th term is $n^{-\sigma}e^{-it\log n}$. Each length
  is fixed and the angular rates vary. We show terms 2 through 13 at
  $\sigma=1.5$. We omit the stationary 1 and all later terms. On the
  critical line the ordinary Dirichlet series is inapplicable.

There is a sharp difference to test. Every finite MDN row clock comes
back after a common power-of-two number of ordinary ticks. Zeta's second
and third arrows cannot simultaneously complete whole turns at any
positive real time. That would make $\log 2/\log 3$ rational and force
a positive power of 2 to equal a positive power of 3. The spiral resemblance
has a precise explanation in phase superposition. No zeta identity is implied.

## Checks

Run from the checkout root with Python and Node. The second command adds
the optional [native probe](README.md#reproduce).

~~~sh
python3 research/binary_circle/time_check.py
python3 research/binary_circle/time_check.py build/binary-circle/native
~~~

The [clock model](time.js) settles finite nonnegative times to the end.
The [angle arithmetic](velocity.js) keeps the finite outgoing terms of
each sweep separate and passes only settled prefixes forward. The checker
independently uses signed grid arithmetic, completion of A from B, inverse
angle recovery by arctangent and composition of turns. The checks covered
2,192 time grids at point depths 4 through 6 across two rates, 654 path
positions at depth 8 and 32 native squared chords. The eight-layer counts
in the table follow by proof. We did not enumerate two million points.
The [three comparison traces](waves.js) were also checked against 501
complex evaluations each in Python.

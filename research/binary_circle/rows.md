# Where does a turn live?

[Try the experiment](rows.html) · [The two coordinates](orbit.md) · [Exact checks](rows.py)

A point on our unit circle is a pair of whole binary MDN grids with
$A^2+B^2=1$. Start at (1, 0). Press **110** once. It changes the bottom
row of B. Press **011** and it changes the left column. Now press **0110**.
The point moves, yet neither edge changes. At four layers that last button
accounts for the half of the starting group the two edges miss.

Each new interior row supplies a further independent choice of turn.
There is an exact way to read the entire circle one row at a time.

## The smallest example

The words below read B from the X end of each diagonal. Unity is the
bottom left cell. The first pair of digits after unity lies on layer 1.

| Buttons pressed from home | First four layers of B | Bottom → | Left ↑ |
|:---|:---|:---|:---|
| None | `0 00 000 0000` | 0000 | 0000 |
| 110 | `0 00 110 0000` | 0010 | 0000 |
| 011 | `0 00 011 0000` | 0000 | 0010 |
| 110 then 011 | `0 00 101 0110` | 0010 | 0010 |
| 110 then 011 then 0110 | `0 00 101 0000` | 0010 | 0010 |

Where did that interior pair appear from? On layer 2, adding 110 to 011
puts two copies at XY. They carry to X²Y and XY². That is 0110 on layer 3.
We can add B words this far because both A coordinates first differ from
1 on layer 3. The correction terms in the rotation law cannot yet reach
our camera. The last button doubles the interior pair, sending carries on
to layer 4.

Here are two ways to interpret the idea of putting the coordinates on
the axes. They have different outcomes.

* **Constrain the digits.** Insist that A has digits only on X and B
  only on Y in the same frame. If A has origin 1, each diagonal of B
  must have even parity, and there is at most one place to put a 1.
  Hence B vanishes. A must be ±1, and −1 already has both forward
  neighbours occupied. Swapping roles gives exactly (1, 0) and (0, 1).
  This assumes the [settled binary forward digits](windows.md), including
  all their continuations.
* **Read the axes.** Let the arithmetic use the complete grids. On the
  110 walk the entire Y edge is stationary in *both* coordinates.
  Reading only A along X and B along Y misses the distinction between
  a turn and its inverse. The X edge of **B**, however, distinguishes
  every dot on this walk at every fixed depth. The 011 walk reverses
  these roles.

## The row rule

*Proof for the two-direction binary forward completion. Independent review
is open.* At depth $n$ the camera sees layers $0$ through $n-1$.
Separate the compass position by looking at the first two layers and undo
that many quarter-turns. On this branch $A$ starts with 1 and B starts
no earlier than layer 2. The [continuation rule](windows.md#write-one-coordinate-freely)
says B may have any even word on every subsequent layer, with a unique A.

**The two edges.** On either boundary the product only uses the
corresponding boundary inputs. A carry there sends one copy along the edge,
and the other leaves it forever. So the edge by itself is ordinary binary
arithmetic with a cutoff. The 110 button has B equal to $2X$ with no other
digits and A the solution near 1. Its Y edge acts as the identity.
The very first change on its X edge is at position 2. Each doubling
advances that change by exactly one place, since the new B is $2AB$
and A begins with 1. Odd multiples retain the leading bit. Two distinct
powers have different B edges until their difference is a multiple of
$2^{n-2}$, since B on this edge determines A on the chosen branch too.

Consequently every possible pattern of the remaining $n-2$ X-edge bits
occurs exactly once per cycle. The 011 button independently does the
same on the Y edge. The bits give a bijection with press counts. They
need not spell out the count in ordinary binary. For example, at seven
layers the X edge after two presses reads `0001001`, including a late 1.

**What the edges miss.** A button is specified by B, with A uniquely
completed near 1. For each row $j\ge1$ choose the button with
$$
B_j=2XY^j=X^2Y^j+XY^{j+1}.
$$
The first two are 0110 and 00110, with the rest of B zero. Their two
edge readings are both identically zero. Their A edges are both 1.

Let $[G]_j$ denote the *named binary reading* of row $j$, starting at
X exponent zero, with $n-j$ bits. Apply this button to any point in
the branch. Then every row below $j$ is unchanged and
$$
[B_{\rm new}]_j=[B]_j+4[A]_0 \pmod{2^{n-j}}.
$$
Indeed the button's first coordinate $C_j$ satisfies
$(C_j-1)(C_j+1)=-4X^2Y^{2j}$. Since $C_j+1$ is twice a unit,
$C_j-1$ is supported from row $2j$ onward. In $B_{\rm new}=AB_j+BC_j$
only $AB_j$ can therefore change row $j$. On this row only the X²
end of the pair contributes, giving the shift by two X positions.
No incoming carry changes from earlier rows. The bottom row of A remains
fixed during repetitions and is odd.

This increments the available part of row $j$ through all $2^{n-j-2}$
possibilities. The first two positions are already fixed. Position zero
is on the left edge. Position one is forced by even parity on layer $j+1$
using the left edge and the earlier rows. Later buttons never change rows
already solved. The button first differs from home on layer $j+2$,
so the [doubling law](motion.md#why-no-cleverer-choice-works) gives
exactly that same period for the whole dot.

**Completeness.** Match the compass, the two edges, then each row
$j=1,\ldots,n-3$. For $n\ge3$ this gives a unique address with counts
taken modulo their periods. For example,

| Layers | Compass | X edge | Y edge | Row 1 | Row 2 | Dots |
|---:|---:|---:|---:|---:|---:|---:|
| 4 | 4 | 4 | 4 | 2 | 1 | 128 |
| 5 | 4 | 8 | 8 | 4 | 2 | 2,048 |

This choice of buttons differs from [the earlier list](motion.md).
It singles out horizontal rows, a convention we can transpose. The row
digits themselves can depend on earlier choices. The independent quantities
are the press counts. At infinite resolution their compatible residues
are binary integers in the 2-adic sense. An arbitrary infinite address need
not be reachable by finitely many presses.

The shared unity cell need not lose a compass label. For a reversible
single-grid *record*, store the principal B and write two compass bits on
its otherwise empty first diagonal after unity. Clear those two bits to
decode B, recover A, then restore the compass. This convention is an
encoding, with no claim that ordinary multiplication of the records turns
the points.

## Is the angle an MDN?

The working angle has two parts. A compass count is added modulo four.
The remaining half-angle H is an ordinary zero-origin MDN that adds
with the ordinary carry. A pure quarter-turn cannot have a nonzero additive
representative in the plain grid alone. Four copies would have to sum to
zero, whereas doubling twice moves the leading layer out twice.

For a principal point write $B=2T$, $A=1+2U$. The
[linear angle construction](rotations.md#addition-of-angles) gives
$H=\arctan(T/(1+U))$ as a formal series, which adds when turns compose.
Equivalently
$$
H=\tfrac12\arcsin(2T)=T+\tfrac23 T^3+\tfrac65 T^5+
\tfrac{20}7T^7+\cdots .
$$
The formal identity follows from the sine double-angle identity with
the root near 1, or by differentiating in T and matching the zero constant.
The coefficient of $T^{2j+1}$ is $\binom{2j}j/(2j+1)$, with an odd
denominator. Thus every term has a meaning in the binary grids including
the formal half on the left after expansion. No free division by 2 or
real magnitude has been assigned to a grid.

For 110 take $T=X$. Its H starts `0 10 000 0000 11000 101000`.
The correction to X first appears on layer 4, from the factor of 2 in
$2X^3/3$. The first two layers of H for 110 and 011 are X and Y.
Together they produce the leading pair X + Y, just as two units would.
The higher digits still matter. An additive half-angle coordinate also
does not imply that the turn admits a square root.

## A circle of squared distances

Use the two [squared chords](chords.md) as coordinates. In the unit
normalisation $D_1=2-2A$, $D_2=2-2B$. The start maps from (1, 0) to (0, 2).
Consequently
$$
(D_1-2)^2+(D_2-2)^2=4=(X+Y)^2=X^2+2XY+Y^2.
$$
Both axes have reversed and the centre has moved to (2, 2). The original
rotation acts on the displacement from this new centre by the very same
matrix. A pair of points has its original squared chord multiplied by 4.
The [leading-layer rule](windows.md#set-up-and-two-uses-of-parity) gives
a one-layer shift of point differences and a two-layer shift of squared
chord differences.

**The image is the whole translated radius-two circle** in this forward
ring. Write $u=D_1-2$, $v=D_2-2$ and suppose $u^2+v^2=4$. Modulo 2 in
the whole ring, $(u+v)^2=0$ forces $u=v$ since the quotient is the domain
$\mathbb F_2[[X]]$. Substitute $u=v+2w$ and cancel 2. Then
$v^2+2vw+2w^2=2$, so $v$ and hence $u$ are both divisible by 2.
Cancel the common factor of 4 in the equation to recover the unique unit
pair. This proof concerns exact grids. Merely passing a short window
would not establish divisibility of the entire grid.

X and Y denote positions. The displayed identity by itself has no
physical unit. With a physical scale $s$ metres the original coordinates
scale by $s$, squared-distance coordinates by $s^2$, and the equation in
distance space by $s^4$. In particular a radius of one metre gives a
distance-space radius of two square metres. A common scale preserves
the two directional labels of this construction.

## A vertical spiral and a test for it

A depth $n$ observer can read the 110 count $k$ modulo $M=2^{n-2}$ from
the bottom B edge in the compass frame. Send that count to the ordinary
clock phase $\exp(2\pi i w k/M)$, and use the logged number of presses
as height. For any odd integer $w$ this retains every stop and respects
addition of counts. Both $w=1$ and $w=3$ are shown. They give different
windings with the same underlying MDNs. Smooth curves between ticks
would be an additional interpolation.

There is a limit to extracting a real phase from the entire circle.
Suppose the phase respects products and is continuous in digit agreement.
Then for some finite depth all turns looking like home map inside a
short arc about 1, say less than a quarter-turn in either direction.
Those turns form a subgroup. No nonidentity ordinary phase stays in that
arc under all powers, since successive doublings eventually leave it.
Thus this entire subgroup maps to 1. The phase factors through a finite
camera and has a power-of-two period. This argument applies to continuous
group readings, not arbitrary drawings of the set of points.

For comparison, choosing argument π for a negative real x gives
$x^x=|x|^x e^{i\pi x}$ using the [complex logarithm](https://dlmf.nist.gov/4.2).
A single term of the [zeta series](https://dlmf.nist.gov/25.2#i) has
$n^{-\sigma-it}=n^{-\sigma}e^{-it\log n}$ for fixed positive integer n.
The ordinary series converges for $\sigma>1$. A winding term and the
sum are different objects. Here the ordinary phase is a chosen reading
of a finite cycle. No zeta identity follows from the clustering.

## What was checked

The arguments above are for the two-direction binary forward model and
await independent review. From the checkout root run

~~~sh
python3 research/binary_circle/rows.py
python3 research/binary_circle/rows.py build/binary-circle/native
~~~

The optional [native probe](README.md#reproduce) checks both squared
chords on the 110 walks. The checker obtains the circle independently by
enumerating allowed B words, checks every address and row increment
through five layers, and compares 24 mixed half-angle additions by
arctangent. It also exhausts the two 128-step edge cycles at nine layers.
All sweeps keep outgoing finite terms separate. The display uses the
settled digits only.

The offline experiment uses the first terms of
$A=1-2T^2-2T^4-4T^6-\cdots$ and the displayed H series. Terms omitted
from the six-layer calculation start no earlier than layer 6. Browser
checks matched the Python coordinate and distance grids at all 128 and
2,048 addresses, and five six-layer angle examples. The projection of
the time axis and the order of slots in the plane are display choices.

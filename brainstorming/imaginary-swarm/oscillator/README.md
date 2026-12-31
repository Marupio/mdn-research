# A four-tick return can hide a failed half-turn

An ordinary quarter-turn takes any point to its negative after two steps
and home after four. Can we imitate that with a second-order oscillator?
Keep the two consecutive displacements as a pair of whole binary grids.
A tick with feedback A sends

    (u,v) → (v, Av−u).

Here 1 is a single origin digit. X and Y shift a grid one cell in their
respective directions. Products convolve. Finite signed grids in the
forward quadrant admit the carry 2 = X+Y at every cell. At depth d keep
layers j+k < d. Settle each signed count by floor division by two, leaving
its remainder and sending the quotient to both neighbours. No carry
enters from outside or comes back from a hidden layer.

## A test by hand

Try changing the feedback every tick. Apply X, Y, −X, −Y, in that order.
Starting with (1,0), the two grids read

    (1,0) → (0,−1) → (−1,−Y) → (−Y,1+XY) → (1+XY,−XY²).

The four-tick return looks perfect through layer 1. **Expose layer 2
and exactly one extra digit appears, at XY in the first grid.** The
half-turn was already wrong on layer 1 because of −Y.

Replace the second and fourth feedback grids with zero. Every pair now
returns exactly after four ticks. Yet (0,1) goes to (1,X) then (X,−1).
The extra X breaks the half-turn. This is a time-dependent drive, so
a cycle need not consist of four applications of the same operation.

## Predictions and proofs proposed here, awaiting review

**Which schedules work?** At any depth, four arbitrary feedback grids
A,B,C,D bring *every* starting pair home precisely when

    C = −A,    D = −B,    AB = 0

in that window. Track the first starting pair (1,0). After four ticks
it is (1−CB, B+D(1−CB)), forcing CB = 0 and D = −B.
The other starting pair (0,1) finishes at (w, Dw+1−AB), with
w = C(AB−1)−A. Hence AB = 0 and C = −A. These conditions suffice by
substitution and linearity. Negation halfway for both starting pairs
already forces A = B = 0 in view.

For nonempty grids the first occupied layers of A and B add under
multiplication. On those layers convolution at the outermost X end has
one contributing pair of digits, so that digit survives. Thus AB vanishes
in view exactly when the two layer indices sum to at least d, including
an invisible factor counted at d. At full precision one of the factors
must vanish. A nonzero finite grid class cannot be invisible at every
depth by the [forward window criterion](../../../research/forward_completion/README.md).

**What if feedback stays X?** Starting at (1,0) the first return is
exactly 2^d ticks. No positive time returns the complete pair. The
origin digit alone sees a swap, period two. Two ticks give (−1,−X),
so the half-turn fails wherever X is visible.

Write T for one tick and I for doing nothing. Direct multiplication
gives T² = XT−I and T⁴−I = X²T²−2XT. Every entry of the latter begins
at layer 2 or later. Applied to (1,0), the first component begins with
X². Thus depth two has period four. Whenever T^m = I+E with all errors
starting at layer r ≥ 2 and the first component error on this start
beginning exactly there, doubling time gives error 2E+E². The square is
too late to alter layer r+1. The double moves its first pattern one
layer via X+Y and its outermost X digit survives. Each finer depth
therefore loses the old period and accepts its double. Any finer return
is a multiple of the old period by division with remainder.

Matrix identities are ordinary linear algebra. The two-direction carry
determines which products disappear and which digits reveal a missed
return. The doubling argument also occurs in the [ring](../../swarm/ring.md).
The four-feedback test probes a different failure. No priority claim.

## Exact checks

Run `python3 brainstorming/imaginary-swarm/oscillator/check.py` from
the repository root. Direct signed sweeps found the predicted first
periods at depths 1–10. Testing both starting pairs, 3 of 16 schedules
returned at depth one, 24 of 4096 at depth two. At depth three, testing
only schedules A,B,−A,−B gave 512 returns out of 4096. All agreed with
the criterion, including the one-digit miss above. No native comparison.

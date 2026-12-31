# One point, several rates

[Watch the point climb](velocity.html) · [How the row turns work](rows.md) · [Reproduce the checks](velocity.py)

On an ordinary circle, turning three times clockwise and once anticlockwise
has the effect of two clockwise turns. Here we have several different
turns to combine. We keep the centre at (0, 0), start at (1, 0) and
apply the same recipe each tick. A single point still consists of two
whole MDNs, A and B, satisfying $A^2+B^2=1$.

**An MDN can set the rate of a turn. It can also move the effect of that
turn into other rows.** With that freedom, two edge controls can drive
every motion by a fixed turn on the branch containing (1, 0).

## What to try

At five layers, take one tick with the four rates shown below. Negative
means undo. Each turn takes its name from the first nonzero diagonal
of its B grid when pressed once from home.

| Turn | Rate | Clock length | Equivalent forward presses per tick |
|:---|---:|---:|---:|
| 110 | 1 | 8 | 1 |
| 011 | −2 | 8 | 6 |
| 0110 | 3 | 4 | 3 |
| 00110 | −1 | 2 | 1 |

After four ticks the last three clocks are back at zero. The first is
halfway around. The visible point has A equal to 1 and B reading
~~~text
0 00 000 0000 11110
~~~
After eight ticks all four look home. Raise the layer count to six,
keeping tick eight selected. The newly visible B word is **100010**.
The old return was agreement through a cutoff.

Switch between **Four different rates** and **Same walk with two rates**.
The last two inputs fall to zero, yet the clocks and the whole path
stay the same through all eight available layers. Their information moved
into the multiplier on 110.

For a closer look, select **Y × 110 − 0110**. At six layers this looks
motionless. At seven, B alternates between zero and **0101000** on the
new diagonal. At eight there are four distinct stops. This example
separates shifting a turn's angle from shifting its B coordinate.

## What is moving?

We use the two-direction binary forward grids with $2=X+Y$. The compass
count stays fixed. We assign rates to the [independent turns](rows.md#the-row-rule).
The digits of a literal row of A or B can depend on several controls.
An integer rate $v$ means $v$ presses each tick. Undo a press by negating
the second coordinate of the turn. The operation on points is

$$
(A,B)(C,D)=(AC-BD,AD+BC).
$$

This is commutative and preserves the unit equation. Constant rates
therefore give **one fixed combined turn** repeated at every tick.
Changing an input in the experiment recomputes the entire walk from home.

The [additive half-angle](rotations.md#addition-of-angles) makes a second
interpretation of rate possible. For the turn whose B is $2T$, write

$$
H(T)=\tfrac12\arcsin(2T)=T+\tfrac23T^3+\tfrac65T^5+\tfrac{20}7T^7+\cdots .
$$

The inputs $T$ are $X,Y,XY,XY^2,\ldots$. A multiplier $v_i$ can now be
any forward MDN. Use grid convolution, signed carries and ordinary
addition of angles. Define the half-angle per tick and the angle after
$k$ ticks by

$$
\Omega=\sum_i v_iH(T_i),\qquad H_k=k\Omega .
$$

The corresponding **full** formal angular velocity is $2\Omega$ per
tick. The formal coordinate pair is $(\cos(2H_k),\sin(2H_k))$.
The earlier angle bijection ensures this is a principal circle point.
The construction agrees with repeated presses for integer rates.
For example, $X+Y$ as multiplier has exactly the effect of two presses.
For $Y$ alone the whole half-angle grid moves up one row.
Even if all rows have rates, each visible layer uses only finitely
many of them, since $H(XY^j)$ begins on layer $j+1$.

This extends the meaning of a rate. It does not supply a real speed in
degrees per second. Our time is an integer count. In fact a continuous
walk parametrised by a real interval would have to be constant if we
measure closeness by agreement of digits. At each cutoff a continuous
image of the interval in the finite discrete picture must be a single
dot. This holds for every cutoff, fixing every digit.

## Why two cells appear

The turns 110 and 0110 have $B=2X$ and $B=2XY$ respectively. Shifting
the first B up by one row reproduces the second exactly. A rate acts
on the angle. The half-angle left over after undoing 0110 is

$$
YH(X)-H(XY)
=\tfrac23 X^3Y(1-Y^2)+\tfrac65 X^5Y(1-Y^4)+\cdots .
$$

The leading $XY$ terms cancelled. The first surviving term is on layer 5.
The factor 2 sends $X^3Y$ to its two forward neighbours, and 3 is odd.
The leading part of B has one more factor of 2. Its layer 6 pattern is

$$
X^3Y(X+Y)^2\equiv X^5Y+X^3Y^3\pmod 2.
$$

Read from the X end to get **0101000**. Layer zero is unity, so this
pattern requires seven visible layers.

More generally let $r$ be the first occupied layer of a nonzero
$\Omega$. The first change of B is on layer $r+1$. Doubling advances
it one layer and multiplication by an odd integer preserves it. Thus
the visible period at depth $n$ is $2^{\max(0,n-r-1)}$.
Zero gives period one. A nonzero rate has no exact positive integer
return in the whole grid. See the [leading-layer proof](rotations.md#addition-of-angles).

## Two edge rates suffice

*Proof for the binary forward model with the rate convention above.
Independent review remains open.*

Factor $H(T)=T U(T)$, where $U(T)=1+\tfrac23 T^2+\cdots$ has origin
digit 1. Its reciprocal exists by the ordinary forward carry rule.
The exact multiplier on 110 that recreates 0110 is

$$
v=Y\,U(XY)\,U(X)^{-1}.
$$

This explains why $Y$ came so close. Try replacing the first rate of the
cancellation example with **Y+2X^2Y**. Now all eight visible layers stay
at home. This polynomial is only a finite approximation to the exact rate.

For the four-rate experiment the exact two rates are

$$
v_X=1+(3Y U(XY)-Y^2 U(XY^2))U(X)^{-1},\qquad v_Y=-2 .
$$

Through layer 5 of $v_X$ these give the polynomial
$1+3Y-Y^2+6X^2Y-2X^2Y^2$. In the correction to $Y$ one can replace
$-2/3$ by $2$ because their difference is a multiple of 8, adding three
layers to $X^2Y$. The omitted terms begin on layer 6 or later in the
multiplier, hence layer 7 or later in the half-angle and layer 8 or later
in B. This is why the two displayed recipes agree at every available depth.

For any desired principal turn the half-angle grid $W$ has origin digit
zero. Put every occupied cell with positive X exponent in one pile and
the remaining cells on the positive Y axis in another. Shift the first
pile left once and the second down once to get $P,Q$. Then

$$
W=XP+YQ=(P U(X)^{-1}) H(X)+(Q U(Y)^{-1}) H(Y).
$$

Those two multipliers do the job. One fixed principal turn cannot suffice
for all targets. On layer 1 an arbitrary multiplier can only retain or
erase the chosen turn's leading pattern, and we need both X and Y.

There is no conflict with the [fixed-button count](motion.md).
Each MDN input now has its own grid of adjustable digits. At every finite
depth its effect can be decoded into ordinary row press counts. The
extension changes how we specify a turn and makes the controls redundant.
The separate compass quarter-turn still has to be supplied to leave this
branch.

## Reading the drawing

The height is the tick number. Each tilted slice is one time. Connecting
segments show order only. The clock view adds the active clock hands,
with lengths proportional to $0.72^i$ in control order and normalised
to sum to one. Each clock gives its reduced press count over its period.
That projection can hide distinctions. In **A, B slots**, sort the distinct
visible A words of the current orbit lexicographically and do the same
for B. Give each word an equally spaced slot on its own axis. The slot
pair distinguishes all visible stops of this walk. Slot spacing and hand
lengths are choices. Neither computes the [MDN squared chord](chords.md).

## Checks and finite boundaries

From the repository root with Python and Node available, run

~~~sh
python3 research/binary_circle/velocity.py
python3 research/binary_circle/velocity.py build/binary-circle/native
~~~

The second command adds the [native probe](README.md#reproduce).
The [display arithmetic](velocity.js) settles signed grids and separates
the outgoing terms of the finite inputs at every sweep. No outgoing term
can carry back. Only the settled digits feed later operations. The
truncated series for A and B omit terms beginning at layer 8 or beyond
for a half-angle with zero origin. The first omitted term of H begins
at layer 9 or beyond. The resulting windows do not specify the far tails.

The checker computes each input angle independently by arctangent, checks
the first A by circle completion, composes actual rotations for 64 ticks
in each of 11 cases and rebuilds each walk from two edge multipliers.
All 704 points, 55 finite period and rate decompositions and 44 native
squared chord comparisons agreed. Browser checks also compared the two
recipes through eight layers and reproduced the seventh-layer change.

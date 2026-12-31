# What does the squared distance tell us?

[Watch the distance coordinates and the edge turns](rows.html) · [Angles and the row rule](rows.md)

[Try both starts](orbit.html) · [The four-stop model](orbit.md) · [Checks](chords.py)

Press **Show turn 3**. Compare how far one press and three presses take
us from (1, 0). The four-layer model gives the same length to both.
Now square the changes in A and B and add them, keeping the result
as an entire grid. The first difference appears on the eighth diagonal.

| Layer, counting unity as 0 | One press | Three presses |
|---:|:---:|:---:|
| 0–3 | all zero | all zero |
| 4 | `10100` | `10100` |
| 5 | `011000` | `011000` |
| 6 | `1010000` | `1010000` |
| 7 | **`01100000`** | **`10101100`** |
| 8 | `000000000` | `010010000` |

The two results are different. Neither this test nor the carry rule tells
us which grid should count as a greater real length. The
[first-differing-layer ruler](shape.md#further-geometry-for-the-curious)
keeps where a difference begins and chooses a factor of ½ per layer.
The full squared chord preserves more information than that.

## Why are so many dots grey?

One dot in the four-layer chart represents all points whose two grids
agree through layer 3. Turn 0 uses A = 1, B = 0. At this resolution the
110 button cycles through [four dots](orbit.md#a-column-is-an-a-a-row-is-a-b).
Press four brings the first change out to layer 4, where B reads `11110`.
Repeating the button from the same visible dot gives the same next dot,
because nothing outside the window can carry back into it.

There are two restrictions. First, the button looks like the identity
through two layers. It cannot leave the starting compass group. Second,
even in that group's 32 dots, only four are on this route. For example
the third diagonal of B from (1, 0) can only toggle between `000` and
`110`. The legal word `011` is impossible this way.

At any starting point P the walk is P times the walk from (1, 0).
Multiplying by P is reversible by negating its second coordinate.
So all cycles at a fixed depth have equal length and either coincide
or are disjoint. [Doubling](motion.md#why-no-cleverer-choice-works)
gives period $2^{n-2}$ at depth $n\ge2$.

| Layers | Dots | Dots per cycle | Separate cycles |
|---:|---:|---:|---:|
| 2 | 4 | 1 | 4 |
| 3 | 16 | 2 | 8 |
| 4 | 128 | 4 | 32 |
| 5 | 2,048 | 8 | 256 |

Switch the start from (1, 0) to (0, 1). Each point $(A,B)$ becomes
$(-B,A)$. Already on the first press we can see the minus sign.

| Start | A after one press | B after one press |
|---|---|---|
| (1, 0) | `1 00 000 1100` | `0 00 110 0000` |
| (0, 1) | `0 00 110 1010` | `1 00 000 1100` |

Why the extra `1010`? In binary, a coefficient of −1 settles as 1 with
a carry of −1 to both forward neighbours. Negating the pair `110`
sends −1, −2, −1, 0 to the next diagonal. Those coefficients settle
as `1010`, with further carries still to come. The exact squared chord
is unchanged by the simultaneous quarter-turn of both endpoints,
since the two squared terms just exchange places.

## A dot has many possible distances

The third forward turn and one backward turn land on the same dot at
four layers. One backward turn has precisely the same squared distance
from home as one forward turn, because the two B grids are negatives
of one another. Three forward turns give the different answer in the table.
Thus even with one endpoint fixed exactly, the other endpoint's dot alone
cannot supply the complete squared distance. The experiment measures
the particular points reached by the requested number of presses.

In fact all nonnegative press counts have different exact squared distances
from the start. Rotate the start to (1, 0). There, the squared chord to
$(A,B)$ simplifies to $2-2A$. Equality forces the same A and hence the same
B or its negative, since the [forward ring](../forward_completion/README.md)
has no zero divisors. The two points must be equal or mutual inverses.
The exact button has infinite order, as its visible periods are unbounded.
So the two counts are equal or opposites, which for nonnegative counts
requires equality.

## Recover the point from two distances

This time keep **the same target** $(A,B)$ and measure from two fixed
reference points. Expanding the squares and using $A^2+B^2=1$ gives

$$
D_E=(A-1)^2+B^2=2-2A,\qquad
D_N=A^2+(B-1)^2=2-2B.
$$

These two grids determine the entire target. There is no need to introduce
a grid for ½. Subtract each result from 2. Multiplying a nonzero grid
by 2 advances its first nonzero layer by exactly one, so we can cancel
that factor on its image. At finite resolution, knowing both squared
chords through $n+1$ layers recovers exactly the $n$-layer point.
For example, a first difference on the fourth diagonal becomes one on the
fifth. The [checker](chords.py) recovers successive digits by undoing
the two-neighbour carry, keeping all earlier carries accounted for.

## Which symmetries survive?

In a fixed frame, swap X and Y throughout both coordinates. This preserves
the circle and every first-disagreement distance. It fixes both compass
references above. Yet the one-press B word `110` becomes `011`, and the
leading squared chord from (1, 0) changes from `10100` to `00101`. This
symmetry of the ruler transforms the measured grid along with the points.
It does not preserve the squared chord cell by cell.

In fact every map of the exact circle preserving all squared chords
cell by cell is a rotation, possibly combined with reflection. Rotate
its image of (1, 0) back to (1, 0). The image of (0, 1) must now have
squared distance 2 from (1, 0), hence A = 0 and B = ±1. Reflect B if
necessary to fix (0, 1). With both references fixed, the two-distance
calculation fixes every point. Conversely each stated map preserves
the squared chord by expanding the squares. This is the familiar
two-reference argument with cancellation justified in this particular ring.

## What was verified

These arguments apply to binary forward windows and await independent
review. From the checkout root run

~~~sh
python3 research/binary_circle/chords.py
python3 research/binary_circle/chords.py build/binary-circle/native
~~~

The second command adds the [optional C++ probe](README.md#reproduce).
The checker enumerates all cycles at depths 2–5, recovers the four-layer
coordinates on all 2,048 five-layer extensions, and compares 18 squared
chords with native multiplication through nine layers. The grid sweep
separates visible digits from all outgoing terms. The probe squares
settled finite differences. Only the requested windows are compared.
No finite comparison establishes an infinite equality.

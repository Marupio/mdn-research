# The checkerboard carry

[**Try one move offline**](checkerboard.html) · [The surprise about 12 in three dimensions](planes.md) · [All checks](checks.md)

[**Move eight counters and compare the errors**](one-row.html) · [Calculation](one-row.md) · [Prescribe the nearby cells and the order](extension.md)

**A new carry can preserve the spread of a heat pulse more accurately than ordinary binary carrying. The simplest one to draw fits on a checkerboard.**

Put eight counters in the bottom left corner of a 4 × 4 grid. Now send one counter to each square of the opposite colour. That's the entire carry. The ring is the old position, and each dot is one counter in its new cell. Right and up both advance a layer.

~~~text
    ↑
  3     ●   ·   ●   ·
  2     ·   ●   ·   ●
  1     ●   ·   ●   ·
  0     ○   ●   ·   ●
        0   1   2   3   →
~~~

Here **●** is occupied, **·** is empty and **○** is now empty too. The whole grid is one MDN. At any cell holding eight or more, do this once per group of eight. Leave the remainder, a digit from 0 to 7, in place.

Notice the four little 2 × 2 blocks. Each contains the familiar binary split, one right and one up from its own lower left corner. They all receive their counters in one move.

## Why that pattern?

As a spot of heat spreads, we can measure its width. We can also make a second measurement that gives extra weight to the outside of the spot. Can the counters preserve both measurements whenever we move them?

That question picked out the checkerboard. **Of all 2,220,075 ways to send eight counters to cells on the first five diagonals, only this one worked.** The search allowed stacking counters, leaving gaps and favouring one side. [What was tested](front.md).

[Try moving one counter](checkerboard.html). The two measurements still work at the origin. Now do the same altered move one cell to the right. They both fail. A carry has to work wherever the arithmetic needs it.

## And after many carries?

Here is the connection to mesh refinement. Start a fresh grid with eight times as many counters. The typical width scale doubles, and the depth scale quadruples. So halve the sideways spacing on your graph paper and quarter the spacing between diagonals. You can now compare the **finished digits** at the two resolutions.

I used the same three heat measurements for three different rules. On the last refinement, from 262,144 to 2,097,152 starting counters, the worst measurement error fell by these factors.

| Carry | Error reduction |
|---|---:|
| Ordinary binary pair | 4.00× |
| Checkerboard of eight | 15.89× |
| New group of 24 | 63.69× |

Those look like second, fourth and sixth order. There is a [proof argument](accuracy.md) for those orders for this measurement. The grid arithmetic itself stays exact. This comparison says how well the final counters preserve a particular family of heat-flow averages. It doesn't say the digits are a temperature field.

Does the improvement come from changing the base? [Try three carries in the same base](one-row.html). The first five diagonals stay identical. Rearranging just seven cells on the sixth is enough to get all three orders. [The hand calculation](one-row.md) shows why.

**That's the main story.** I would read [the short note about 12](planes.md) next. Counting the pairs carried on one sheet appears to answer an open question in the travelling-front project.

## Go deeper only if you want to

* [How small can the carry be?](front.md) Seven counters can land even closer. Four suffice if we let them travel farther.
* [Add up the distances](budget.md). A hand calculation explains why the total must be a multiple of twelve.
* [Is this really a new arithmetic?](arithmetic.md) A single cell can require infinitely many digits under a change of coordinates that works at every finite precision.
* [Why the grid grows this way](size.md) and [which inner cells must fire](inside.md). The argument also identifies exactly when a conservative positive rule always settles.
* [How the error is measured](accuracy.md) and [the proof about three-dimensional retreat](retreat.md).
* [What happens if we stack the checkerboard?](stack.md) A general argument for the coefficient when a sheet feeds extra directions.
* [Checks, code and sources](checks.md) · [Research handoff](queue.md) · [The original experiment](../README.md).

**Status.** New mathematical arguments for review, with exact finite calculations. No independent proof review or priority claim. All results here concern the stated forward grids and positive conservative planar rules unless a note specifies a different model.

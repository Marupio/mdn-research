# How much room does i need?

A single binary cell can hold 0, 1, −1, i or −i. Can carries always move a real and an imaginary contribution apart? **No. Adding any two distinct digits from the four choices ±1±i suffices, and adding just one cannot suffice.** This concerns finite forward displays, with no negative positions.

Try putting 1 and i together at the origin. Sending one carry east and north takes two units of the same kind away from the origin. Both counts therefore stay odd, so neither can vanish. The sum 1+i has no single-phase display.

A less obvious failure is multiplication. Both factors below have a single phase at each occupied cell.

    (1+iX)(1+X+iY) = 1 + X − XY + i(X+Y+X²)

Here X and Y mark the east and north neighbours of the origin. Multiply by adding positions, using ordinary complex arithmetic on the digits. Read the product through layer one.

| Place | Real | Imaginary |
|---|---:|---:|
| Origin | 1 | 0 |
| East | 1 | 1 |
| North | 0 | 1 |

The real origin stays odd, forcing the imaginary origin to remain exactly zero. So the net imaginary carry from there is zero. Both neighbours must keep odd imaginary digits. Their real digits would then both have to vanish. But an origin carry changes both real digits equally, and their own carries change them by even amounts. Their difference stays odd. No changes farther out can fix this.

## Scope and proof (new argument, unreviewed)

Use positions X^j Y^k for nonnegative j,k. Equality allows finite combinations of translated carries in either channel, replacing b copies at a cell by one at each forward neighbour, or reversing this. Both failures above work for any integer b ≥ 2 by replacing odd with nonzero modulo b. They persist for arbitrarily large single-phase digits. Complex pairs and their multiplication are classical. The equal changes at the two neighbours come from this particular carry rule.

**Binary lower bound.** Even if one extra digit m has arbitrary integer components, both must be odd to handle 1+i. Now try −m. At the origin the only permitted output of equal parity is m, sending (−m−m)/2 = −m to each child. Along the east boundary each cell has only one parent. The same demand repeats forever. A finite grid cannot satisfy it.

**Binary construction.** Add two distinct corners from ±1±i. They differ in at least one component. Call that component the first channel. For instance, with 1+i and −1+i choose real first. Visit increasing layers j+k. Let v be the pair at the cell plus both incoming carries, taking absent parents as zero. Choose an output digit d matching both parities. Use zero for two even components, and the signed unit agreeing with the odd component for one odd component. For two odd components choose the corner agreeing with the first channel's sign. Send (v−d)/2 to each child.

The first channel always rounds its carry toward zero. Past the last input layer take the maximum absolute first-channel carry M in a layer. It cannot increase, since two parents contribute at most 2M. For M positive, another carry of size M requires two parents of size M. The interval of indices j containing such maxima therefore shrinks by at least one position each layer until M drops. Repeating gives a finite end. By then the second channel has only finitely many cells to deal with and can likewise round toward zero forever after. This proves finite termination without bounding the final layer in advance. Two stacked signed binary slots per cell are an alternative if symmetry under i is desired. The smaller seven-symbol alphabet may need fresh carries after rotation.

## Finite checks

Run `python3 brainstorming/imaginary-swarm/phases/check.py`. At the triangular cutoff j+k ≤ 1, discard destinations outside it. Reduce each origin component to 0 or 1 and pass the quotient to both children, then reduce each child component modulo two. These six bits classify the truncated grid because the reduction uses permitted carries and is unchanged by any one carry. Only 37 of 64 classes appear among all 125 single-phase assignments. This cutoff can certify failure, while success there need not extend to a given whole grid.

The script also checks the four one-corner traps and local transitions for the six two-corner choices. The finite termination argument above handles unbounded layers.

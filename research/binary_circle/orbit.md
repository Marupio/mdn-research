# Two ways to draw the 110 turn

[Two starting points, the grey dots and the full squared distance](chords.md)

[Watch the point move](orbit.html) · [What a layer is](shape.md) · [Which turns reach which dots?](motion.md)

Keep $A^2+B^2=1$ and give A and B a binary MDN grid each. At four
visible diagonals, **one press takes us farther from home than two** if
we measure closeness by how many initial diagonals agree. We can draw
those four stops with every such distance correct in three dimensions.
It takes seven dimensions to do the same for the eight stops at the next
resolution.

## A column is an A, a row is a B

Start at $(1,0)$. The button has B equal to $X^2+XY$ with no other
ones. Its A is the unique solution near 1. Each press multiplies the
current pair by that same point. There is no compass turn in this walk.

Open [the experiment](orbit.html), choose **110 only** and keep **4 layers**.
Read each word from the X end of its diagonal. The first four positions
are as follows.

| Presses | A | B |
|---:|:---|:---|
| 0 | `1 00 000 0000` | `0 00 000 0000` |
| 1 | `1 00 000 1100` | `0 00 110 0000` |
| 2 | `1 00 000 0000` | `0 00 000 1010` |
| 3 | `1 00 000 1100` | `0 00 110 1010` |

Press four returns to the first row *in this picture*. Choose **5 layers**
at turn four and B reveals `11110`. The first difference advances by one
diagonal with every doubling because each pair carries to both neighbours.
See the [two-press calculation](motion.md#try-two-presses).

The full A, B chart puts one dot at each pair of grid prefixes admitting an
infinite continuation. It preserves coincidence of coordinates. Slots are
ordered for display. Rearranging the slots can change the shape on screen
without changing a single occupied pair.

At four layers there are four possible third diagonals of B near $(1,0)$.
They force four different fourth diagonals of A. The fourth diagonal of B
still allows eight choices for each. That gives the four stacks of eight.
Quarter-turns give the other 96 dots. The 110 button alone always stays
in the starting branch because both its first two layers agree with home.

## What can we preserve in ordinary space?

Compare turns 0 and 1. Their first difference is on the third diagonal.
Turns 0 and 2 first differ on the fourth. Pick a real ruler which halves
the distance for every additional initial diagonal in common, and choose
one press as the unit. Consecutive stops in the four-cycle are then one
unit apart. The two other pairs are half a unit apart.

A concrete model puts the four vertices in press order at

$$
(a,0,h),\quad (0,a,-h),\quad (-a,0,h),\quad (0,-a,-h),
\qquad a=1/4,\quad h=\sqrt{7/32}.
$$

The short edges have length $2a=1/2$. The long edges have squared length
$2a^2+4h^2=1$. Looking straight down we see a square. From the side we
see two alternating heights. In this model the step acts by
$(x,y,z)\mapsto(-y,x,-z)$, a quarter-turn combined with a reflection.
This describes the four visible stops. It supplies no intervening path
and makes no claim about a physical rotation.

The [MDN squared chord](shape.md#further-geometry-for-the-curious) is
itself a grid. For these representatives each one-press edge first gives
`10100` on layer 4, counting from zero. Each two-press edge first gives
`1000100` on layer 6. The chosen ruler keeps when a difference begins.
It drops later information. In particular the edge from turn 3 to turn 0
has the same length as 0 to 1 on this ruler, but their full squared chords
already differ on layer 7. The exact next point after 3 is 4.

## Why the dimensions grow so quickly

*Argument for the stated ruler, pending independent review.* For a camera
with $n$ layers, give each distinct dot its own identity. If two dots first
differ on layer $r$ counted from zero, take $d_r=2^{-r}$. Set $d_n=0$
to handle the camera cutoff. The picture above scales all lengths by four.

Here is a construction that preserves every pairwise distance at once.
For each depth $j=1,\ldots,n$ reserve one ordinary coordinate axis per
distinct $j$-layer prefix. A point marks exactly one axis at each depth,
putting the following amount there and zero on the others.

$$
w_j=\sqrt{(d_{j-1}^2-d_j^2)/2}.
$$

Two points whose first difference is on layer $r$ agree on all marked
axes through depth $r$. From depth $r+1$ onward they mark disjoint axes.
Their squared distance is $2\sum_{j=r+1}^n w_j^2=d_r^2$. A rotation simply
permutes the axes at each depth, since it carries coincident prefixes to
coincident prefixes and has an inverse.

If there are $N$ dots, the last block of axes contains a private, nonzero
entry for each dot. Subtract any one point from every other point.
The $N-1$ differences are linearly independent, as their private entries
show. Their span gives a realisation in $N-1$ dimensions. Every other
realisation of the same distances has the same dot products of differences,
by $2u\cdot v=|u|^2+|v|^2-|u-v|^2$. Hence it needs at least that many
dimensions too.

So four stops require 3 dimensions, eight require 7, and **all 128 dots
at four layers require 127**. This minimum concerns exact Euclidean
distances for this particular ruler. Two axes suffice for the original
coordinate chart because we ask that chart to remember different information.

Without a cutoff use $d_j=2^{-j}$ at every depth. The sum of the squared
entries converges to $1/2$. This gives an infinite-dimensional picture
with the same distance and rotation properties, in which each point is
a sequence with finite sum of squares. The construction is general to
nested partitions. The two-neighbour carries determine the actual branches
and the particular permutation realised here.

## Checks

The standalone page enumerates the [allowed windows](windows.md) by
choosing the zero-origin T in $B=2T$. It multiplies the 110 rotation
using the two whole grids. Each finite sweep returns digits and the
remaining signed terms. Only the digits enter the plot. The browser
function `snapshot(n)` returns all plotted addresses and the first eight
turns as strings with diagonals concatenated, A and B separated by a slash.

The browser results matched the sets built from free even B words by
[`all_dots`](motion.py) at depths 2, 3, 4 and 5 (4, 16, 128 and 2,048
dots). The first eight positions matched [direct pair products](motion.py)
at every depth. The [native squared-radius probe](native.cpp) matched
the six squared chords through eight layers using the finite coordinate
differences. The dimension argument concerns exact distances and is
independent of those finite checks.

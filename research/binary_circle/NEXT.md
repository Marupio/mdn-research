# Continue the MDN circle

## Prompt for a fresh chat

Please pick up our exploration of what an MDN circle looks like. Read the
project AGENTS.md. Give me the big picture and a small example before the
algebra. My gentle breeze is motion. Imagine standing at (1, 0) with a button
that applies the same turn every time. Can I visit every dot my camera sees?
What changes if I get a second button, or a sharper camera? Follow another
lead if something more interesting appears.

## What the picture means

An ordinary point like (0.6, 0.8) passes the test 0.6² + 0.8² = 1. Here **each
coordinate is an entire grid**. We still ask for A² + B² = 1. A dot groups
points whose visible digits coincide in both grids. The first layer is the
origin, the next is its two forward neighbours, then three cells, and so on.
The camera sees 2, 4, 16, then 128 dots as it gains layers. Only patterns
that can continue forever count.

Open [the picture](shape.html) or [the illustrated explanation](shape.md).
Choose 110. Near (1, 0), the three newly visible digits of B can be 000,
110, 101 or 011. Plotting those digits gives a tetrahedron. Its edges look
equal, yet the MDN squared distances distinguish the three edges from any
corner. No three distinct points on this circle have equal squared distances.

## Start small

Try the quarter-turn (A, B) → (−B, A) at two layers, then at three.
Distinguish returning to the same visible dot from returning to the exact
point. Before generalizing, try a different turn. The
[rotation law and period result](rotations.md#addition-of-angles) give a
head start. The question about multiple buttons is a suggestion for the next
walk, not a result we established.

We chose **binary forward windows**. Two units carry to one on each forward
neighbour. Keep all finite remainders and use [the continuation rule](windows.md)
when deciding which visible points are possible. Other conventions for
infinite digits need separate justification.

The study and its checks are in commit `dd43668`. From the checkout root,
run `python3 research/binary_circle/shape.py` for the picture checks.
[Reproduction notes](README.md#reproduce) cover the other experiments
and optional C++ probe. The proofs await independent review. Historical
priority remains open. Check the current Git status before editing and
preserve unrelated work.

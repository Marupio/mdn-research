# Continue the MDN circle

## The XY step

Start with [one interior step](interior.md). At a fixed rate, hold out
the point at time XY. Predict it from the turns at X and X² using
$X^2+XY=2X$. Then check the prediction from Y and Y². With 110,
the squared distance from the one-tick point first changes on layer 7
from `01100000` to `00011000` when time moves from zero to XY.

The [checks and cutoffs](interior_checks.md) separate the measured
digits from the proposed general results. For a new question, the
[numbered prompts](../../brainstorming/prompts.md) cover both open
exploration and testing a specific prediction.

## Where the motion walk landed

[Start with two presses and one extra layer](motion.md). Any minimum set
of fixed turns covering $n$ layers, for $n\ge3$, misses exactly half of
every old dot's children at the next layer. One new button suffices.
The fixed-turn question below is now answered for binary forward windows.

## A possible next walk

Keep the same plain buttons Q, L, R, then one adjacent pair per new layer.
Start at home. Take one forward button press per step, choosing freely.
Can a single walk visit every dot **once before repeating**, simultaneously
for every camera? The first four positions would have to exhaust the compass,
the first sixteen the three-layer picture, and the first 128 the next one.
Count the start as the first position. First ask about those initial blocks.
Requiring the same of every consecutive block would be a stronger question.

## Previous prompt, now answered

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
head start. For the fixed-button counts see [motion](motion.md).
For controls driven by symmetric time grids see [the XY button](interior_buttons.md).

We chose **binary forward windows**. Two units carry to one on each forward
neighbour. Keep all finite remainders and use [the continuation rule](windows.md)
when deciding which visible points are possible. Other conventions for
infinite digits need separate justification.

See [the original circle study](README.md) for the earlier results and
the XY section above for the later work. From the checkout root,
run `python3 research/binary_circle/shape.py` for the picture checks.
[Reproduction notes](README.md#reproduce) cover the other experiments
and optional C++ probe. The proofs await external review. Historical
priority remains open. Check the current Git status before editing and
preserve unrelated work.

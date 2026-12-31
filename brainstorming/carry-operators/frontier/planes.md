# Twelve counters and a question about the third direction

[Start with the checkerboard](README.md) · [Proof for review](retreat.md) · [The original question](../../../research/carry_geometry/face_retreat.md)

Your familiar three-direction binary carry spends two and sends three. One goes right, one goes up, one goes into the next plane. Starting from 12, the front explodes. Meanwhile the bottom planes go quiet, one after another.

**How long does a plane manage to stay involved?** Track the smallest height that still receives a counter as we advance through the layers of the whole grid. We count arrivals before they split. A cell can receive two, send them on and leave a zero behind.

## A way to see it without running the whole explosion

Imagine a stack of transparent sheets. Watch the bottom sheet alone. Six pairs of the original twelve split. Six counters go right and six go up. A further six go onto the second sheet.

Every move you see on the first sheet is an ordinary two-direction binary carry. Every time one pair moves, the second sheet gets **one** more counter. Six is only the first delivery. Process the bottom sheet to the end and the second sheet will have received 28.

| Sheet, starting at zero | Counters it receives in all | Last global layer it reaches | Counters sent to next sheet |
|---:|---:|---:|---:|
| 0 | 12 | 7 | 28 |
| 1 | 28 | 14 | 84 |
| 2 | 84 | 29 | 405 |
| 3 | 405 | 84 | 6,453 |
| 4 | 6,453 | 505 | 736,826 |
| 5 | 736,826 | 11,472 | 2,085,864,292 |
| 6 | 2,085,864,292 | **2,276,487** | 1,197,872,431,915,739 |

Two exact programs agreed on this table. The last arrival on sheet 6 is over two million layers out. For sheet 7 there is a [calculated interval](retreat.md#e-what-can-be-certified-about-the-next-slab) of **9.75 to 18.38 billion** global layers. I did not simulate that sheet.

## Where five thirds comes from

Take a sheet with eight times as many starting counters. On the [planar growth scale](size.md), they spread twice as wide and travel four times as far forward. Eight times the counters travelling four times as far means **32 times as many pair moves**. That's also 32 times as many deliveries upstairs.

Eight is two cubed. Thirty-two is two to the fifth. The exponent taking one to the other is five thirds.

There is a catch. The next sheet receives a whole pattern spread out across space and time. Can we treat it like a big pile? The [new proof argument](retreat.md) bounds how far that starting pattern extends. After a certain point, the number of counters delivered grows so much faster than the size of the region they start in that the same exponent keeps working.

## What that predicts about the slow retreat

Take the layer number, take its logarithm twice and watch the smallest occupied height. The [previous result](../../../research/carry_geometry/face_retreat.md) put the coefficient between 1 and 2 when the outside log is base two. The proposed answer is **about 1.357**. In symbols,

$$
h(n)=\log_{5/3}(\log n)+O(1).
$$

The bounded term matters. Each sheet stays involved for an enormous time, then the minimum height jumps by one. The staircase never smooths out completely. This is a proof candidate with finite checks, awaiting review.

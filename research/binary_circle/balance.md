# What does an extra X step predict?

Start two copies of a point at (1, 0). Give them the same 110 turn per
unit of time. The reference takes ordinary ticks. The other copy may
choose X, Y or 1 at each step. After the same number of steps, measure
the [squared chord](chords.md) between the two points by squaring the
differences in their A and B grids and adding.

**One more X than Y gives exactly the same offset from the reference
at any step count.** One more Y than X gives the inverse turn, with
the identical squared chord. The measurement uses no screen positions.

## One prediction and a control

An X step followed by Y is two ordinary ticks. So if the first walk
takes X, X, Y, cancel an X and a Y and ask what is left over relative
to three ticks. Exactly the same turn as X relative to one tick.
X, Y, Y leaves the opposite turn. X, X, X leaves three copies of it.

Here are digits of the squared chord measured with the native library.
Layers 0 through 3 are zero. Each subsequent word starts at the X end.

| Chosen steps | Ordinary ticks | Layer 4 | Layer 5 | Layer 6 | Layer 7 |
|:---|---:|:---|:---|:---|:---|
| X | 1 | 10100 | 011000 | 1111000 | **00101000** |
| X, X, Y | 3 | 10100 | 011000 | 1111000 | **00101000** |
| X, Y, Y | 3 | 10100 | 011000 | 1111000 | **00101000** |
| X, X, X | 3 | 10100 | 011000 | 1111000 | **11100100** |

The first three rows agree exactly by the argument below. The last
row looks identical through seven layers. The eighth exposes it.

## Why it works

*Proof for constant nonzero half-angle rate in the binary forward
model. Independent review is open.*

Take the quantity $J=X-1$ from [Fable's mirror calculation](../mirror_circle/README.md#circle-or-hyperbola).
The binary carry $X+Y=2$ gives $X=1+J$ and $Y=1-J$. If there are $a$
X steps, $b$ Y steps and $c$ ordinary ticks, the total time is

$$
T=k+dJ,\qquad k=a+b+c,\qquad d=a-b.
$$

Thus X and Y move the *offset* in opposite directions. Both advance
the step count. For these three choices, the time edge readings are
$k+d$ and $k-d$.

Let $P(T)$ be the [turn at MDN time T](time.md) and write $P(T)=(A(T),B(T))$.
Undo the reference rotation. The relative turn is $P(T)P(k)^{-1}=P(dJ)$,
because time adds. All turns preserve the squared chord. Hence

$$
D(P(T),P(k))=D(P(dJ),P(0))=2-2A(dJ).
$$

Changing $d$ to $-d$ keeps A and negates B. Conversely, equality of two
complete squared chords forces equal A and then B equal up to sign,
by cancellation in the [binary forward ring](../forward_completion/README.md).
The time map at fixed nonzero rate is injective. Therefore the complete
chord distinguishes precisely the absolute differences in step counts.
This is equality of grid values, with no assumption of a real length.

## Where the rule stops

One step of XY leaves both edge readings at zero. Its offset from one
ordinary tick is $XY-1$, which is nonzero. Edge imbalance alone fails
once we admit arbitrary cells.

A more revealing control is the mirrored pair $X^2,Y^2$. Each is one
cell. Their squared chords to the one-tick reference disagree on layer
7, reading 10010000 and 01011100. What changed?

$$
X^2=(2-XY)+2J,\qquad Y^2=(2-XY)-2J.
$$

They are still opposite offsets, now around time $2-XY$. This is an
algebraic reference time, outside the one-cell forward choices at step
one. Using it restores equal squared chords. Equivalently, take a further
XY step on both routes. They become $2X$ and $2Y$ around two ordinary
ticks. This version uses forward steps only.

There are two different operations here. Swapping X and Y reverses
the offset in the first experiment. Reversing the whole time sends
$P(T)$ to $P(-T)=(A(T),-B(T))$. The rotation law is reversible. Our
choice to add only positive cells gives the experiment its forward
direction. These calculations supply no physical time asymmetry.

## Checks

From the checkout root run the [checker](balance.py) with Python and
Node, optionally adding the [native probe](README.md#reproduce).

~~~sh
python3 research/binary_circle/balance.py
python3 research/binary_circle/balance.py build/binary-circle/native
~~~

The checker reads A and B from the existing time experiment. It measures
one offset, predicts the rest with ordinary turn composition and separately
squares the two coordinate differences. All 84 count triples through six
steps passed for each of the 110 and mixed rates at eight layers. The
checks also covered 12 inverse turns and 22 native squared chords.

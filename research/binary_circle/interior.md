# What does a step to XY do?

Start at $(1,0)$ with the [110 turn](time.md) per unit of time. We can
press **+X** or **+Y**. Relative to one ordinary tick, those give equal
and opposite turns. Now give both walks **+XY**. Will their distances to
the ordinary clock still agree?

**No. The two walks stay balanced around each other, but the middle
moves.** We can predict the new middle, the first distance digits that
will disagree, and even a forward route that puts the middle back.

Here, +XY adds **one** cell of the time grid. Pressing +X then +Y adds
**two** cells. The binary carry makes the second choice exactly two
ordinary ticks. Each point $P(T)$ on the circle still consists of two
whole coordinate grids A and B. Time T is a third grid.

## One calculation by hand

Write $J=X-1$. Our carry $X+Y=2$ then says $Y=1-J$. The first two walks
are at $1+J$ and $1-J$. On the second press both add

$$XY=(1+J)(1-J)=1-J^2.$$

| Two presses | Time | Offset from the ordinary clock at 2 |
|---|---|---|
| X, then XY | $2-J^2+J$ | $-J^2+J$ |
| Y, then XY | $2-J^2-J$ | $-J^2-J$ |

Swapping X and Y changes the sign of $J$ and leaves $J^2$ alone.
The two offsets are still $+J$ and $-J$ **from $2-J^2$**, the time
reached by pressing **+1, +XY**. From the ordinary reference both
have gained the same extra turn $P(-J^2)$. The
[old rule](balance.md) had nowhere to record it.

A quick way to check this is to give both walks three more cells
$X^2,XY,Y^2$. These add up to $4-XY=3+J^2$. The walks now read $5+J$
and $5-J$. Compare them to five ordinary ticks. The distances agree
again, exactly. [Why three is the minimum](interior_repair.md)

## Hide the XY point and predict it

Measure just the two points reached by **one cell X** and **one cell
X²**. Take the turn from $P(X)$ to $P(X^2)$ and apply its inverse at
$P(X)$. That gives $P(XY)$. The Y side makes the same prediction.

$$
P(XY)=P(X)^2P(X^2)^{-1}=P(Y)^2P(Y^2)^{-1}.
$$

You can check without invoking an angle. $X^2+XY=2X$ is the carry
at X. Adding times composes turns. For points $(a,b),(c,d)$ this
product is $(ac-bd,ad+bc)$, and the inverse is $(a,-b)$. Every operation
uses grid arithmetic. The square on a point means composing its turn
twice. The square in the **time** $X^2$ names one cell two steps out.

In fact, for **every** parent cell M,

$$P(MX)P(MY)=P(M)^2.$$

Knowing the points at $1,X,X^2,\ldots,X^n$ lets us reconstruct
the triangle through layer $n$. Work down one Y row at a time. The
product calculation uses both coordinates. On the starting compass
branch [B alone determines A](windows.md#write-one-coordinate-freely),
so we can measure just B at each of these times. Reading only the
outer digits of the **time** grid would miss XY entirely.

## Watch the digits move

Measure the squared distance to the point after one ordinary tick.
Call that measurement $F(T)$. To get it, subtract the two A grids and
square, do the same for B, then add. The result is itself an MDN.
Number the unity layer 0 and read each layer from X towards Y.

Here is what the native arithmetic gives on layer 7. All the earlier
layers agree in this comparison.

| Single time cell | Layer 7 of $F$ | Positions changed from the start |
|---|:---:|:---:|
| Start at time 0 | 01100000 | 00000000 |
| $X^2$ | 10010000 | **1111**0000 |
| $XY$ | 00011000 | 0**1111**000 |
| $Y^2$ | 01011100 | 00**1111**00 |

The first change for **any** single cell $X^iY^j$ on layer $n=i+j\ge2$
occurs on layer $n+5$. Skip $j$ positions, flip four consecutive digits,
leave the rest alone. This even works after an earlier walk whose time
grid has an empty unity cell. Compare to the reading just before adding
the new cell. The four flips are the first change only. Carries matter
on later layers.

Where do four flips come from? On the first changed layer, each doubling
sends the pattern to its two children. Three doublings send a single
digit into the Pascal row $1,3,3,1$. Each is odd. All four positions
change. [Why the measurement supplies three doublings](interior_reading.md)

## What happens to the two walks?

Return to X then XY versus Y then XY, with **two** ordinary ticks as
reference. Here is the first disagreement for 110.

| Walk | Layer 6 of the squared distance |
|---|:---:|
| X, then XY | 0010100 |
| Y, then XY | 1010000 |
| Changed positions | **1**000**1**00 |

Repeat each two-press sequence $m$ times, always comparing to $2m$
ordinary ticks. The first disagreement follows a simple rhythm.

| Repetitions | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| First different layer | 6 | 8 | 6 | 10 | 6 | 8 | 6 | 12 |

Every doubling of the repetition count pushes the first disagreement
out by two layers. The eight-layer display ends at layer 7, so the two
readings appear to coincide every other time. **The full readings
never coincide for positive $m$.** [Proof and cutoff test](interior_reading.md)

## How far does the J² rule go?

Along the time grid the coefficients give two useful readings.

| Cell | Coefficient of $J$ | Coefficient of $J^2$ |
|---|---:|---:|
| 1 | 0 | 0 |
| X | 1 | 0 |
| Y | −1 | 0 |
| X² | 2 | 1 |
| XY | 0 | −1 |
| Y² | −2 | 1 |

For any walk on these six cells, add the two columns. If the totals
are $s,q$ and we took $k$ steps, the exact time is $k+sJ+qJ^2$.
One application of the binary carry preserves every coefficient
because it replaces $2M$ with $M(1+J)+M(1-J)$.

There is a stronger result for **one cell anywhere**. On layer $n=i+j$,
the coefficient of $J$ is $s=i-j$. The quadratic coefficient is

$$q=\binom{i}{2}+\binom{j}{2}-ij=\frac{s^2-n}{2}.$$

Each inward move from $X^iY^j$ to $X^{i+1}Y^{j+1}$ keeps $s$ and
subtracts one from $q$. Given $s$ and $q$ we can find the cell by
$n=s^2-2q$, then $i=(n+s)/2$ and $j=(n-s)/2$. For example $s=1,q=-1$
gives layer 3 and cell $X^2Y$. These are integer readings of finite
grid entries. They give no numerical weights to the axes.

The limitation matters. Compare two **two-step** walks.

$$
X+XY=2+J-J^2,\qquad 1+X^2Y=2+J-J^2-J^3.
$$

Same two readings, different endpoints. Their distances to two
ordinary ticks already disagree on layer 4. Higher powers of J can
show up early because J has a nonzero unity digit. Only finite
polynomials are being expanded here.

### A connection to ordinary mathematics

When two copies of a cell split to the neighbouring positions, the
sum of the two squared sideways displacements changes by
$(s+1)^2+(s-1)^2-2s^2=2$. The sum of the layer numbers also increases
by 2. Their difference stays fixed. Half that difference is exactly
the total $J^2$ coefficient. This connects the reading to the second
moment used in the [directed chip-firing calculation of Inagaki,
Khovanova and Luo, Proposition 3.1](https://arxiv.org/pdf/2601.09125v2#page=6).

The full list of coefficients of $(1+J)^{n-j}(1-J)^j$ occurs in
classical mathematics as the symmetric Krawtchouk coefficients.
[Feinsilver and Kocik](https://arxiv.org/pdf/quant-ph/0702073#page=17)
explain the connection with a walk choosing between two directions.
Here we use those coefficients to track a deterministic carry and to
predict turns on this particular binary circle. No claim of novelty or
of a physical asymmetry of time follows. Interchanging the two grid
axes and reversing an entire rotation are different operations.

## Where to go next

* [Turn with three symmetric clocks](interior_buttons.md). The XY button fills the missing direction.
* [Match Fable’s mirror circle to symmetric turns](interior_mirror.md). The two constructions can share a clock.
* [Read a hidden time from a single squared distance](interior_reading.md).
  Swapping the 110 reference for the 011 point makes a measurable difference.
* [Find the shortest shared forward correction](interior_repair.md).
  A connection with the ordinary carry front.
* [Checks, reviewer findings and reproduction commands](interior_checks.md).
  The arguments here are drafts. External mathematical review is open.

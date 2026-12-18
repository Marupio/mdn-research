# A circle inside one grid

**A grid has a mirror image, and that is all a circle needs.** Swap the two steps of a grid and multiply the result by the original. The grids for which this product is unity form a circle made of single grids. In finite grids its turns are slides along a layer with no carrying, and a slide never returns to where it began. The grid is the circle unwound into a staircase.

![Left: the forward cells of seven layers, each layer a row. Right: the same cells placed by the Gaussian instrument, each layer wound round a ring.](staircase.png)

*Left: a dot is one cell. Height is the layer. Position along a row is the cell's place on its layer. Right: the same cells where the Gaussian instrument puts them. The angle is exact. The rings are drawn evenly spaced and drift slightly outward so that cells the instrument reads alike stay visible; neither is a mathematical fact. The two red cells are different numbers on the left and one reading on the right.*

An exploration by Fable, 17 December 2026. Nothing here has been reviewed. [What is established](#what-is-established) labels each claim.

## The question

The [binary circle](../binary_circle/README.md) solves $A^2+B^2=1$ with two grids. It borrows the ordinary circle's formula, and one point costs two entire MDNs.

An ordinary complex number is a point of a plane by itself. It manages this because it has a conjugate. Multiply a number by its conjugate and you get its squared distance from the origin.

A two-direction grid has a partner that costs nothing: its **mirror image**, the same digits with the X steps and Y steps exchanged. So ask the question the grid itself suggests.

> Which grids have their mirror image as their reciprocal?

**What changed.** A point is now one grid. The mirror image takes the part of the conjugate.

**What was kept.** The digits, the positions and the carry. Ten units in a cell still become one unit in each forward neighbour, so ten is $X+Y$ (two is $X+Y$ in binary). No step receives a value.

Three objects carry the whole note.

- The **mirror image** $A^\top$ of a grid $A$. The digit at $X^iY^j$ moves to $X^jY^i$. Exchanging the steps respects addition, multiplication and the carry, so $(AB)^\top=A^\top B^\top$.
- The **mirror product** $A\,A^\top$. It is a grid, equal to its own mirror image. It is the grid's own answer to "squared distance" and it is never a number.
- A **mirror turn** is a grid with $A\,A^\top=1$. A product of turns is a turn. Multiplying any grid $G$ by a turn leaves its mirror product alone, because $(AG)(AG)^\top=(AA^\top)(GG^\top)$.

## One example by hand

This works in every radix and no carry fires.

**A cell.** Take the cell $X^2Y$, two steps along X and one along Y. Its mirror image is $XY^2$. Their product is $X^3Y^3$. The cell $X^3$ gives $X^3\cdot Y^3$, the same. Every cell of layer three has the mirror product $(XY)^3$.

> A layer is the set of cells with one mirror product. Layers are the circles.

**A turn.** Allow finite backward steps and take the cell $X/Y$: one step along X, one step back along Y. Its mirror image $Y/X$ is its reciprocal, so it is a mirror turn. Apply it to the decimal grid with a 3 at $X^2Y$ and a 7 at $XY^2$.

$$
\frac XY\,(3X^2Y+7XY^2)=3X^3+7X^2Y .
$$

Each digit moved to the next cell of its own layer. Nothing else happened. The mirror products agree term by term:

$$
(3X^2Y+7XY^2)(3XY^2+7X^2Y)=58X^3Y^3+21X^4Y^2+21X^2Y^4=(3X^3+7X^2Y)(3Y^3+7XY^2).
$$

> Turning is sliding. The turn $X/Y$ moves every digit one cell along its layer.

**Does it come back?** Start at $Y^4$ and slide four times. You arrive at $X^4$, a different cell and a different number. Keep going and the digit leaves through the X edge into backward cells. A slide never returns.

## The staircase

To see why this deserves the name circle, I introduce one new instrument. It is an outside reading in the sense of Astra's outside model and it throws information away.

**The Gaussian instrument.** In binary, read $X$ as $1+i$ and $Y$ as $1-i$. They add to two, as the carry demands, so the reading respects all the arithmetic. In radix ten read them as $5+5i$ and $5-5i$. The instrument returns one complex number for a whole grid. [TASTE](../TASTE.md) permits a number as a named reading of one row. This instrument reads every cell at once, so it is a new kind of reading and should be treated with that suspicion.

Under the instrument:

- the mirror image reads as the complex conjugate;
- the mirror product reads as the squared modulus;
- the cell $X^iY^j$ sits at an angle of $45^\circ\times(i-j)$, at a distance fixed by its layer;
- the slide $X/Y$ reads as $i$, a quarter turn.

So the instrument winds each layer round a ring. Four slides are a full turn. It reads $Y^4$ and $X^4$ alike, as $-4$ in binary and $-2500$ in decimal. The figure shows this. Layer four closes once and layer eight would close twice.

**What the instrument loses.** It cannot tell the diagonal cell $XY$ from two units at unity, because $(1+i)(1-i)=2$. That one confusion is everything it loses. For example, in binary

$$
X^4-Y^4=8J\,(2-XY),\qquad J=X-1,
$$

and the instrument reads the last factor as zero.

> The instrument sees a circle with four stops. The grid sees an endless staircase above it. Position along a layer is the angle, the layer is the radius, and the grid keeps the number of times you have gone round.

The four is the instrument's choice. [Circle or hyperbola](#circle-or-hyperbola) describes the whole family of such instruments.

## Which grids are mirror turns?

### Finite grids: only the slides

**Theorem A.** In finite grids of any radix, backward cells allowed, the mirror turns are exactly $\pm(X/Y)^k$ for whole $k$.

*Proof.* A turn has a reciprocal, namely its mirror image. The only finite grids with finite reciprocals are signed single cells $\pm X^iY^j$. [The symmetric-structure study](../symmetric_structure/README.md) shows this for radix ten. The reason holds for every radix $b$: finite grids are polynomials in $X$ with $X$ and $b-X$ inverted, and those two are the only primes that became invertible. The mirror product of $\pm X^iY^j$ is $(XY)^{i+j}$, which is unity only when $i+j=0$. ∎

The finite mirror circle is therefore the row of cells through unity along layer zero, with signs. Compare the finite two-grid circle, which has [only four points](../binary_circle/rotations.md#which-circle).

### Binary forward windows: a grid over its mirror image

Forward grids may run for ever, and then $X/Y$ is no longer available because $Y$ has no forward reciprocal. Other turns appear. Any grid with a 1 at unity, divided by its own mirror image, is one:

$$
A=\frac{1+X}{1+Y}:\qquad 1\mid 11\mid 000\mid 0101\mid 01100\mid 010001\mid 0100100\mid 01000001 .
$$

Each group is one layer, from the X edge to the Y edge. To check by hand through layer three, multiply $1+X+Y+X^2Y+Y^3$ by $1+Y$ and carry. Everything except $1+X$ is pushed to layer four.

This one grid has three readings. Its bottom row reads 3. Its left column reads $1/3$. The Gaussian instrument reads $(3+4i)/5$, the 3-4-5 triangle. The instrument still works on a grid that runs for ever, to as many binary places as you ask for, because cells far out read as high powers of two.

**Theorem B.** Write $J=X-1$. Its mirror image is $-J$ and $J^2=1-XY$. A binary forward grid is a mirror turn exactly when

$$
A=\pm\frac{1+\tau J}{1-\tau J}
$$

for a symmetric grid $\tau$ with an empty unity cell. The sign and $\tau$ are unique.

*Proof.* I use the outside model $Y=2-X$ as a device, as [rotations.md](../binary_circle/rotations.md) does. It identifies the forward grids with power series in $X$ whose coefficients are ordinary binary integers.

1. $X-Y=2J$. So modulo two the two steps are the same and the mirror image is invisible. Then $AA^\top=1$ gives $A^2\equiv1$, hence $(A-1)^2\equiv0$, hence $A\equiv1$ modulo two. Write $A=1+2\beta$.
2. If $\beta$ has a 1 at unity, replace $A$ by $-A$. Then $\beta$ has an empty unity cell and $\gamma=\beta/(1+\beta)=(A-1)/(A+1)$ is a grid.
3. $\gamma^\top=(A^\top-1)/(A^\top+1)=(1-A)/(1+A)=-\gamma$.
4. $J$ has a 1 at unity, so it has a reciprocal and $\tau=\gamma/J$ is a grid with an empty unity cell. It is symmetric: $\tau^\top=(-\gamma)/(-J)=\tau$. Solving $\gamma=(A-1)/(A+1)$ for $A$ gives the formula. The converse is one line. ∎

The outside model enters twice, in step 1: it shows that a grid may be divided by two in at most one way, and that modulo two a product vanishes only if a factor does.

Four consequences.

- **Every layer above unity holds an even number of ones.** Modulo two, all cells of a layer are the same, and $A\equiv1$.
- **Every mirror turn is a grid divided by its own mirror image.** Take $1+\tau J$, or $J(1+\tau J)$ for the minus sign.
- **There is no quarter turn.** A turn with square $-1$ would need $\gamma^2=-1$, and $\gamma$ has an empty unity cell. Through the Gaussian instrument the forward turns cover exactly half of the ordinary binary circle. The quarter turn, which needs a backward cell, supplies the other half.
- **The count.** A depth-$n$ dot is the digits of one grid on layers $0$ to $n-1$. The turns show $2^{\lfloor n^2/4\rfloor}$ dots.

| Depth | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Mirror turns, one grid each | 1 | 2 | 4 | 16 | 64 | 512 | 4096 |
| Two-grid circle, from its formula | 2 | 4 | 16 | 128 | 2048 | 65536 | 4194304 |

**Ghosts.** My first attempt to break the count succeeded for a moment. A raw search of all seven-layer patterns whose mirror product is unity on those seven layers shows 128 patterns at depth five. Sixty-four are the turns. The other 64 have an odd number of ones on layer four. They have 131,072 continuations to eight layers and none to nine. Step 1 explains why: on a window of $k$ layers the argument forces even layers only below layer $k/2$. A search must therefore look about twice as deep as the depth it certifies. I have not checked whether the two-grid circle's raw searches have the same hazard. Its counts rest on a proof and do not depend on them.

## Circle or hyperbola?

Every grid is $P+QJ$ with symmetric $P$ and $Q$, and $J$ is antisymmetric. So $J$ takes the part of $i$, and the mirror product is $P^2-J^2Q^2$. For ordinary complex numbers $i^2=-1$ and this is $P^2+Q^2$. Here

$$
J^2=1-XY\quad\text{in binary},\qquad J^2=25-XY\quad\text{in decimal, with } J=X-5 .
$$

$J^2$ is a grid. It is neither $-1$ nor $+1$. An instrument decides by what it makes of the diagonal cell $XY$.

- **The Gaussian instrument** reads $XY$ as 2. Then $J$ reads $i$ and the mirror turns land on the ordinary binary circle $a^2+b^2=1$.
- **The edges of a forward grid** hold no cell $XY$. The bottom row reads $J$ as $+1$ and the left column reads it as $-1$. A mirror turn reads $a$ on the bottom row and $1/a$ on the left column. Turning a grid multiplies its bottom row by $a$ and its left column by $1/a$. The product of the two edge readings is preserved. That is a hyperbola and the turn is a squeeze.
- **In decimal** one can read $X$ as 1, 2, 3, 4 or 5 and $Y$ as the rest of ten. The slide $X/Y$ then reads $1/9$, $1/4$, $3/7$, $2/3$ and $1$, again a squeeze. Reading $XY$ above 25 gives rotations. At exactly 25 the two steps read alike and $J$ reads zero.

> One set of grids is a circle to one instrument and a hyperbola to another. The grid has not chosen. The cell $XY$ holds the difference.

Among the rotating instruments, the reading of $XY$ sets the angle of one slide. The Gaussian choice gives a quarter turn. Read $XY$ as 5 in binary instead, with $X$ as $1+2i$. The slide then reads $(-3+4i)/5$, which no number of repetitions returns to 1, and no ring ever closes. Each such instrument still confuses $XY$ with one particular number. The slide itself has no period. An instrument that shows it returning has chosen to.

## Smaller observations

- **An exponential form.** $\pm\exp(2JM)$ with $M$ symmetric and unity empty is a mirror turn, as a rotation matrix is the exponential of an antisymmetric matrix. At depths four and five these give every turn.
- **Sums of two squares, seen from the grid.** Five is a mirror product: $(p+2J)(p-2J)=5$ with $p$ symmetric and $p^2=9-4XY$. The grid $p+2J$ begins $1\mid00\mid110\mid0110\mid00000\mid010010$. Three, seven and minus one are not mirror products of any forward binary grid. The Gaussian reading of a mirror product is a sum of two squares of ordinary binary integers, and an odd such sum leaves remainder 1 on division by four.
- **Three directions.** Not computed. The carry-free slides are now $X/Y$ and $Y/Z$, two independent ones along a triangular layer. I expect a doughnut and not a sphere. This is the question I would most like to discuss.

## What is classical

A ring with a symmetry of order two, its elements of unit norm, the fact that each is a quotient $\varepsilon/\varepsilon^\top$ (Hilbert's Theorem 90) and the form $(1+\gamma)/(1-\gamma)$ (the Cayley transform) are classical. Positional systems with a complex base are the nearest prior work for the instrument: Knuth's base $2i$ (1960), Penney's base $-1+i$ (1965), Kátai and Szabó's canonical number systems (1975). I cite these from memory and did not search this session. They use one base and one row of digits. I have not searched for work on two conjugate bases with a grid of digits.

What belongs to MDNs is that the carry $b=X+Y$ makes the mirror image a symmetry of the arithmetic, so nothing has to be adjoined; that layers are the circles and a turn is a carry-free slide; that the grid unwinds what the instrument closes; and that $J^2$ is $b^2/4-XY$, which leaves the choice between circle and hyperbola to the reader of the diagonal cell.

## What is established

| Claim | Status |
|---|---|
| Mirror product of a cell depends only on its layer; $X/Y$ slides digits and keeps every mirror product | Proved, elementary; 200 random grids in radix 10 and in radix 2 |
| Theorem A, finite mirror turns are $\pm(X/Y)^k$ | Proved here, not reviewed; all 19,682 grids with digits $-1,0,1$ on nine cells searched in both radices |
| Gaussian instrument: conjugate, squared modulus, quarter turn, what it loses | Proved, elementary; exact rational checks |
| Theorem B and its four consequences | Proved here, not reviewed; uses the outside model in step 1 |
| Forward turns cover half of the ordinary binary circle | Proved here by hand only, not reviewed and not computed |
| Counts 1, 2, 4, 16, 64, 512, 4096 | Computed from the formula at depths 1 to 7; equal to all quotients grid/mirror at depths 1 to 5; raw search agrees at depths 3, 4 and 5 |
| Ghosts die at nine layers | Finite check |
| Edge readings $a$ and $1/a$; Gaussian reading on the ordinary circle | Proved, elementary; 40 random turns, rebuilt in the outside model |
| Exponential form gives every turn | One direction proved; the converse is a finite check at depths 4 and 5 |
| Five is a mirror product; 3, 7, $-1$ are not | Five checked on 12 layers; the obstruction is proved here, not reviewed |
| Three directions give a doughnut | Speculation |

Depths above seven, radices other than two for forward windows and every three-direction statement are untouched.

## Reproduce

```
python3 research/mirror_circle/mirror.py      # all checks, about 25 seconds
python3 research/mirror_circle/staircase.py   # redraws staircase.png
```

`mirror.py` carries its own literal carrying arithmetic and a second, independent outside model. The counts were also reproduced with the separate grid code used for the binary-circle review.

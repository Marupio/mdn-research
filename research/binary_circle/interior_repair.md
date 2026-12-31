# How soon can the two walks balance again?

Use the same fixed, nonzero principal half-angle rate for both walks
and the reference, for example 110. We ask for equality of the
**complete squared chords**. A finite display can show an earlier tie.

Take X then XY on the first clock, and Y then XY on the second.
Compare both points to two ordinary ticks. Their squared distances
differ. Now give both clocks **the same extra steps**, advancing the
ordinary clock by one for each step. Can we get equal distances again
without stepping backwards?

Yes. Add $X^2,XY,Y^2$ to each clock. The new times are $5+J$ and
$5-J$. The ordinary clock has advanced to 5. The two turns about
that reference are inverses, so their squared distances agree.

**Those three steps are the shortest possible correction.** The clocks
had a common offset $XY-1$, so a correction using $\ell$ additional
steps must have time $\ell+1-XY$. With zero, one or two extra steps,
the ordinary number $\ell+1$ has all its ones on layers 0 and 1.
Subtracting XY cannot touch any of them. We would already have more
ones than the number of steps. At three steps, $4-XY=X^2+XY+Y^2$
works. This uses the [finite forward count](time.md#a-clock-inside-the-time-grid)
and the [exact criterion for equal readings](interior_reading.md).

## A general rule for a single cell

Imagine giving one clock $M=X^iY^j$ and the other $M^\top=X^jY^i$,
where $i>j$. For example, take $X^3Y$ and $XY^3$. To find when they
can first balance, run a third clock that adds ordinary ticks only.
Before settling each cell, watch for any **incoming** copies at
$X^{i-1}Y^j$. That cell is $X^2Y$ in the example.

Four ticks first send a copy to $X^2Y$. Here are the incoming
counts on successive layers before each local carry.

~~~text
             4
           2   2
         1   2   1
       0   1   1   0
~~~

Four is the earliest possible common finish. Since each walk already
took one step we need three more. One solution is $X^2,Y^2,X^2Y^2$.

**Rule.** Delete one power of the more frequent letter. The first
ordinary tick sending a copy to that cell gives the earliest finish.
If the original cell lies on the centre line $i=j$, the two readings
already agree. To remove its common offset as part of a longer walk,
watch the original cell itself.

### Proof by following the incoming row

Let H be the common centre of the two times, so $2H=M+M^\top$.
It is an integral grid. Put $n=i+j$ and name the cells in row d by
$C_{d,k}=X^{d-k}Y^k$. Then

$$H=\sum_{k=j}^{i-1}C_{n-1,k}-\sum_{k=j+1}^{i-1}C_{n,k}.$$

Double the first sum. The two outside children occur once and
each shared child twice. Doubling the second sum cancels the latter.
This proves the identity without dividing an arbitrary MDN by 2.

At ordinary finish time N we need to add $N-H$. The rows of incoming
copies from N alone are symmetric and increase weakly towards the
middle. Halving each count with the floor rule preserves this shape,
as does adding neighbouring halves for the next row.

If position j in row $n-1$ is occupied, the entire first interval in
the formula is occupied. Take one from each position of this interval
and add one at each shared child. Everything is nonnegative. We have
a forward correction of $N-1$ steps. If position j is empty, all
positions further towards the X end are empty too. Removing that copy
puts $-1$ there. The deficit continues forever along the same Y
exponent. The added children all have larger Y exponents and can
never reach it. No finite nonnegative grid can settle that way.
For the central cell $H=M$ and the same argument works on row n.
This proves both the minimum and the construction.

## Correcting a longer walk

For any finite walk of k steps let $E$ be its common [drift](interior_reading.md#what-a-mirror-does)
from k, written as a polynomial in $L=XY$. If the two original points
are different, a common correction U of $\ell$ steps works exactly when

$$U=\ell-E.$$

The opposite component of the two times stays fixed and nonzero.
Since a complete squared chord can identify only a turn and its inverse,
the remaining common offset must vanish. If the two original points
are identical, this formula removes their common drift too, but no
correction is needed just for agreement.

The [search](interior_repair.py) uses the following exact tests.

* A finite correction always exists. For each positive coefficient
  $c_i$ of E we may pay $c_i 4^i$ ticks. In the expansion of
  $(X+Y)^{2i}$ the coefficient of $L^i$ is at least one. The remaining
  terms and all contributions from negative coefficients are positive
  or zero. The ordinary sum of the coefficients of E is zero, so the
  resulting count is precisely the ticks paid.
* For a proposed $\ell$, sweep the signed grid $\ell-E$ one layer at
  a time. If more than $\ell$ ones settle, no representation exists.
  Once all original terms have been included, a nonnegative outgoing
  frontier gives an exact finite solution, keeping every copy of that
  frontier. A negative outermost edge count beyond the inputs cannot
  recover. These tests terminate. Otherwise the number of settled
  ones would eventually stop increasing, leaving only even rows.
  The first occupied site from one end would have to halve a nonzero
  integer exactly forever, which is impossible.
* One more ordinary tick extends a feasible correction. This makes
  binary search valid. The time of a shortest correction is unique,
  although several sequences of cells can represent it.

## How bad can it get?

Consider every binary time grid supported on layers 0 through $d-1$.
Each occupied cell contributes one step. For $d\ge4$ the largest
minimum correction is

$$\boxed{2^d-2d\ \text{additional common steps}.}$$

Exactly four words require this many steps. Take both outer cells on
every layer from 2 onwards, take one of X and Y, then choose whether
to include unity. For six time layers the bound is 52.

### Proof of the worst case

Costs add as an upper bound because we can concatenate corrections.
Layers 0 and 1 contribute no drift. The combined drift of layers 2
and 3 is $a(1-L)$ with $-3\le a\le8$. A layer-2 outer cell contributes
1 to a and its interior cell contributes $-1$. A layer-3 outer cell
contributes 3 and either interior cell contributes $-1$. When
$a\ge0$ use a copies of XY. When $a=-1$ use the three-step correction
above. When $a=-2$ use $X^2+Y^2=4-2L$. Combining those last two
corrections handles $-3$ in five steps. Reaching a cost of 8 therefore
requires both outer cells alone on both layers.

On each subsequent layer $n\ge4$, let k cells be selected. Their
centre H is half the sum of these cells and their mirrors. If no
cells are selected the cost is zero. The following constructions
bound the other cases.

* For at least three selected cells we can finish by $2^n$ ticks,
  at cost $2^n-k<2^n-2$. Start with twice the Pascal row
  $2(X+Y)^n$, remove the selected cells and their mirrors, and
  halve the remainder as described below.
* For one or two cells, unless both outer cells are selected, finish
  by $2^{n-1}$ ticks. Start with the single Pascal row $(X+Y)^n$
  and remove the selected cells and their mirrors before halving.
  The ends lose at most one each, and every interior position starts
  at 4 or more and loses at most two.
* For the two outer cells use the doubled row construction, at cost
  $2^n-2$.

In each construction all remaining counts are nonnegative, each
interior count is at least two, and the total is even. To halve the
row, pair consecutive odd positions in order. Along the interval
joining each pair take one copy from each endpoint of every
neighbouring edge. The end positions lose one each, internal
positions lose two each. Every such neighbouring pair equals two
copies of its parent by the carry rule. Keep one parent for each
pair and halve all remaining even counts. This gives a positive
representation of the prescribed finish time minus H.

The upper bounds sum to $\sum_{n=2}^{d-1}(2^n-2)=2^d-2d$. Attaining
them requires exactly the outer cells from layer 2 on. For that
choice the constant coefficient of E in L is the same sum.
Consequently $\ell-E$ has a negative outer edge reading for every
smaller $\ell$. All finite forward additions have nonnegative edge
readings. Taking exactly one of X and Y makes the points distinct.
The optional unity step has no effect. This proves sharpness and
counts the four extremal words.

[Reproduction and checks](interior_checks.md) · [Back to XY](interior.md)

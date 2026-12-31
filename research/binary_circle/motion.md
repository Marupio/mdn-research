# Can I visit every dot with the same turn?

[Watch the 110 turn](orbit.html) · [Coordinates and the geometry of the four stops](orbit.md)

[What one dot hides](shape.md) · [Exact checks](motion.py) · [How the circle works](windows.md)

On an ordinary circle a quarter-turn takes you round four compass points.
Keep the rule for turning and the test $A^2+B^2=1$. Give A and B a whole
binary MDN grid each. Together they make **one point**. A camera looking at
the first few diagonals of both grids groups points with identical visible
digits into one dot. Count only dots that extend to actual solutions.

Start at $(1,0)$. Each button always applies the same turn. You can press
any of them as often as you like, in any order. How many different buttons
do you need to visit every dot?

**One suffices for the first two layers. Three are needed at three layers.
From then on, every extra layer costs exactly one new button.** Starting at
three layers, even a minimum set chosen with the next layer in mind reaches
exactly half the children of *each* old dot when the camera sharpens.

## Try two presses

The quarter-turn Q sends $(A,B)$ to $(-B,A)$. With two layers visible, the
four compass points are all there is. With three, each splits into four.
Undo the compass turn to look at the part near $(1,0)$. Here A still looks
like 1. Read the three new cells of B from the X end. The
[continuation rule](windows.md#write-one-coordinate-freely) allows exactly
the words with an even number of ones.

Add two buttons L and R. From home they give **110** and **011** respectively.
To fix the exact turns, leave every other digit of B zero and take the unique
A on the branch near 1. At three layers, pressing both flips the middle bit
twice, leaving **101**. With neither pressed you have **000**. Q carries these
four choices to all four compass positions.

Now press L twice from home. It looks like a return. Open one more layer.

~~~text
B layer 2     1 1 0  +  1 1 0   →   0 0 0   and two carries

B layer 3     1 1 0 0    from the first pair
            + 0 1 1 0    from the second pair
            ---------
              1 0 1 0    with a carry to layer 4
~~~

Why can we add those digits when the operation is a turn? A turn applied
twice has second coordinate $2AB$. Here A agrees with 1 through layer 2.
So the first new digits come entirely from doubling B. The middle collision
sends its carry beyond this camera. **The old dot is home. The point isn't.**

## The missing half

Return to the three-layer home dot with any sequence of Q, L and R. The
compass must have gone round a whole number of times and L and R must each
have been pressed an even number of times. Here are all eight ways home
can split. The last row needs a new button N whose B starts with **1100**
on layer 3 and has zeros elsewhere.

| New B digits | Neither double | L twice | R twice | Both twice |
|:--|:--:|:--:|:--:|:--:|
| Old buttons alone | 0000 | 1010 | 0101 | 1111 |
| Also press N once | 1100 | 0110 | 1001 | 0011 |

Read alternate places. In the top row, places 1 and 3 have an even number
of ones, as do places 2 and 4. In the bottom row **both counts are odd**.
The circle allows either. The old buttons can only give the first.

This division persists with **any** minimum set of turns that covered the
old view, even turns with arbitrarily complicated hidden digits. Away from
home, undo the compass turn first. Which half you reach can depend on the
buttons and the old dot.

## Why no cleverer choice works

*Proof for the two-direction binary forward windows. Not independently reviewed.*

A depth $n$ camera keeps layers $0,\ldots,n-1$. The product of turns is
$(A,B)(C,D)=(AC-BD,AD+BC)$. Turns commute and $(A,-B)$ undoes $(A,B)$.
Carries travel strictly forward, so agreement in a window survives turning.
In that window the dots form a finite group. Every turn has period a power
of two, as the next calculation shows. A reverse press can therefore be
replaced by enough forward presses.

**What doubling does.** Remove the compass part. If B first appears on
layer $r\ge2$ with word $b$, then $2AB$ starts exactly one layer later.
Its first word is the bitwise exclusive-or of $b0$ and $0b$. Each pair in
the carry sends one copy to each neighbour. The operation is injective
because the first output bit gives the first input bit, then successive bits
recover the rest. A stays in the branch near 1 and its first change follows
B by the [coordinate rule](windows.md#write-one-coordinate-freely).
Thus doubling repeatedly moves the first change out of any fixed window.
The compass part dies after at most two doublings.

**Base case.** At depth three the dot records a compass position modulo
four and two independent bit flips. After removing the compass part,
turns add the three B bits modulo two because A starts with 1 and B
starts no earlier than layer 2. Taking just the parity of the compass
count leaves three independent bits. Two buttons have only four combinations
of press parities. They cannot cover the eight bit triples. Q, L and R work.

**Induction.** Suppose $n\ge3$ buttons are necessary and sufficient for
depth $n$. Take *any* such set. In every return to the depth $n$ home dot,
**each press count is even**. Otherwise an odd power of one button could be
made with the others. An odd count is invertible modulo its power-of-two
period, so the button itself could be made with the others. That contradicts
minimality.

Halve all the counts. The original return is this shorter turn doubled.
Its compass part before doubling was either home or opposite, so we can
negate both coordinates if necessary without changing the double. For a
nonzero change on layer $n$, the shorter turn's B must start on layer $n-1$.
Every 1 there contributes once to an odd place and once to an even place
on layer $n$. The input has even parity, so **both output parities are even**.

Conversely every allowed input word on layer $n-1$ is available, because
the old buttons cover the old camera. Their doubles give $2^{n-1}$ different
outputs by injectivity, exactly the number of words of length $n+1$ with
both parities even. Of the $2^n$ legal children of home, half are reached.

Take any route to another old dot. Following it after each home return
transports that half to distinct children there. Any two routes to this
dot differ by a home return, so that accounts for all of them. After
undoing the compass orientation, multiplication by a home return simply
flips its new B bits there, since A has origin 1. A new turn with B zero
except for two adjacent ones on layer $n$ switches both parities and gives
the other half everywhere. This proves necessity and sufficiency at $n+1$.

## How far can one or two buttons take me?

Here are maxima, allowing any fixed turns at each setting. The starting
dot counts. The last column gives the fewest buttons that visit **all** dots.

| Layers | One button | Two buttons | All dots | Buttons needed |
|---:|---:|---:|---:|---:|
| 1 | 2 | 2 | 2 | 1 |
| 2 | 4 | 4 | 4 | 1 |
| 3 | 4 | 8 | 16 | 3 |
| 4 | 4 | 16 | 128 | 4 |
| 5 | 8 | 64 | 2,048 | 5 |
| 6 | 16 | 256 | 65,536 | 6 |

For depth $n\ge3$, use Q, L, R, followed by one new adjacent pair on
each layer $3,\ldots,n-1$. Their individual visible periods are

$$4,\quad 2^{n-2},\quad 2^{n-2},\quad 2^{n-3},\ldots,2,$$

where the trailing list is empty at depth three. This follows from the
one-layer advance under doubling. The product is the
[entire dot count](windows.md#counting-points). Since the buttons suffice,
there is exactly one address per dot if each press count is reduced modulo
its period. Think of independent counters that wrap at these numbers.

**With $k$ buttons, multiply the $k$ largest periods**, stopping when all
are used. This maximum is attained by choosing those counters. To see the
upper bound, write the sorted periods as $2^{e_1}\ge\dots\ge 2^{e_n}$.
Take $r=e_k$. The low $r$ bits of the $k$ press counts give at most $2^{kr}$
choices. The rest move every counter by multiples of $2^r$, giving at most
$2^{\sum_i\max(e_i-r,0)}$ choices. Multiplying gives exactly the claimed
bound, even for buttons that change many counters at once.

**One ordered list works for every camera and every budget.** Attach a
quarter-turn to *each* non-compass button, in the order L, R, then the
successive pairs. Each resulting button is a single fixed rotation. For
the first $k$ buttons, let $p_1\ge\cdots\ge p_k$ be their original
non-compass periods, counting invisible ones as 1. All $\prod p_i$ choices
of those counters occur. Keeping them fixed lets the compass count change
by multiples of $p_k$ modulo four, giving $4/\gcd(4,p_k)$ choices.
The product replaces $p_k$ by 4 exactly when that improves it, hence attains
the bound. At depth one all these turns swap the two dots. For example,
at depth six Q alone visits four dots, while the combined turn QL visits
sixteen. The list QL, QR, QN reaches 2,048 dots there, twice as many as
Q, L, R.

This is a statement about visiting finite windows. No fixed finite set
covers every resolution. Even using the whole countable list, finite walks
reach only countably many exact points. The circle has uncountably many
because each successive layer permits at least two independent choices.
Every exact point can nevertheless be approached window by window.

The general counter argument is elementary finite group arithmetic. The
MDN ingredient is the two-neighbour carry, which determines the periods
and exposes the missing alternating parity in the actual digits. No
historical priority claim is intended.

## Reproduce

From the checkout root, run

~~~sh
python3 research/binary_circle/motion.py
python3 research/binary_circle/motion.py build/binary-circle/native
~~~

The second command adds the optional [C++ probe](README.md#reproduce).
The [checker](motion.py) computes turns using finite coordinate products.
Each product sweep returns visible digits and the entire remaining signed grid.
Only visible digits enter orbit keys. The native comparison forms $A^2-B^2$
and $(A+B)^2-A^2-B^2$ from full finite squares and checks both outputs,
including the remainders, by eliminating X with the carry relation.

[Recorded checks](motion-checks.txt) cover the two explicit button lists
through depth five and their first three buttons at depth six.
At depths three and four the checker builds the whole
multiplication table from legal coordinate pairs, then adjoins every possible
button up to one short of the minimum. Identical reachable sets need only
be extended once. It also doubles every permitted last word for the next
layers 3 through 8, including the all-zero word. Larger counts and
the arbitrary-depth statements use the argument above.

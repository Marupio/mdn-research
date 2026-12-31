# Two swaps on a line

[**Try the eight links offline**](line.html) · [Proofs and physical assumptions](proof.md) · [The last layer a false solution can pass](deadline.md) · [A puzzle about expanding brackets](brackets.md) · [Sources and checks](checks.md)

Hold the ends of a line at 0 and 8, with seven equally spaced sites in between. In the simplest steady heat calculation, each site is the average of its two neighbours. The answer is 0, 1, 2, …, 8. Can the line still balance when each site holds **one whole MDN grid**?

If we keep the equation exactly as it is, the same ramp still works. Here is the extra choice that makes things interesting. In the equation

$$
2\,\text{centre}=1\,\text{left}+1\,\text{right},
$$

replace the weights 1 and 1 by the two neighbouring cells X and Y of a binary grid. Their sum is still 2 by a single carry. A **+** switch puts X on the left, Y on the right. A **−** switch exchanges them. Each switch is at a site. Each link between sites holds the difference of the grids on its ends, right minus left.

**With five + switches and two − switches, one swap takes a finite solution away. A second swap brings balance back, but the very first site now needs infinitely many digits.**

## One operation to check

Use the shorter line with ends 0 and 2 and one + site between. Put **Y** at the middle site. Twice Y carries to $XY+Y^2$. The weighted neighbours give $X\cdot0+Y\cdot2=XY+Y^2$. So it balances. The two link differences are Y and $2-Y=X$. Crossing the + site trades one Y for one X.

That trade works with extra letters attached. For example the two differences $Y^3$ and $XY^2$ balance because shifting the first by X and the second by Y gives $XY^3$ both ways. A − site trades back.

## Eight links you can add yourself

Read the following four labels from bottom to top in the [experiment](line.html). A digit here tells you **which label to use on a link**, counting how many of its three letters are X. It is not a digit of the site value.

| Label number | 0 | 1 | 2 | 3 |
|---|---|---|---|---|
| Basic link difference | $Y^3$ | $XY^2$ | $X^2Y$ | $X^3$ |

The first site starts after link 1. Take the walk one link at a time, up for + and down for −. A whole solution may multiply all eight labels by the same grid Q. [The local equations force this](proof.md), so testing their sum is enough.

| Switches | Walk | Visits to 0, 1, 2, 3 | Sum of labels before multiplying |
|---|---|---|---|
| ++−+−++ | 01212123 | 1, 3, 3, 1 | $8$ |
| ++−++−+ | 01212323 | 1, 2, 3, 2 | $8+4X(X-1)$ |
| +++−+−+ | 01232323 | 1, 1, 3, 3 | $8+8X(X-1)$ |

**Start.** The first row is the expansion of $(X+Y)^3=8$. Use Q equal to 1 and add the labels from left to right. Site 1 is $Y^3$, site 2 is $Y^3+XY^2$ and so on. The last site is exactly 8.

**Swap switches 5 and 6.** Just one link changes from $XY^2$ to $X^3$. On layer 3 the target 8 has raw counts 1,3,3,1. Pairs carry onward, leaving **1111**. The changed list leaves **1010**. Multiplying by a grid with origin 1 keeps those four bits. Origin 0 wipes out all four. Neither gives 1111, so **no solution exists**, even allowing infinitely many later layers.

**Now swap 3 and 4.** Another link makes the identical change. The two changes carry past layer 3. This time the sum factors as $8(1-X+X^2)$. The factor in parentheses starts with 1, so we can divide it out one layer at a time. No finite polynomial can undo it. With 28 layers visible, look at site 1. The single cell $Y^3$ has become a row of alternating digits, another row with groups of three, and a vertical line continuing forever. [The exact digits](proof.md#the-two-swaps-and-the-entire-infinite-display) explain why.

## One site can tell you the entire arrangement

[**Try the seven-digit measurement**](echo.html). Start cold instead of assuming balance and add the local imbalance at each tick. Flip the leftmost switch. At tick 15 the seventh marked cell at the far end changes. All 128 switch arrangements give distinct readings in the same seven cells. At the same cutoff, even combining every [signed one-direction reading](echo.md#what-is-lost-along-one-direction) at every tick reveals only the five nearest switches. [The clock and proof](echo.md) also explain why this particular update never settles, even when an equilibrium exists.

## How far this goes

* For gap equal to the number of links, eight is the shortest line needing an infinite solution. For arbitrary integer gaps, six alternating links already give a third when the gap is 2. At gap 8 with eight links, the 128 arrangements give **32 finite, 20 infinite-only and 76 impossible**.
* [A false balance can hide surprisingly long](deadline.md). For a gap of 256, some arrangement first fails on layer 21. Every one-direction reading in the stated family accepts that arrangement. The argument gives a sharp general deadline.
* [Remembering which bracket supplied each letter](brackets.md) turns the walk into a Gray code question. With four brackets, 592 of 600 balanced walks can be realized by changing one letter at a time and using every labelled choice once. The other eight reduce to one hand-checkable counterexample.
* [A shortcut with Fibonacci numbers](strip.md) counts the visits to the two outside heights. For these presets the counts on odd and even links must both be odd.
* [What if a coin sets each switch?](chance.md) Among the 64-link arrangements that balance with gap 64, only 9.33% have finite solutions. The proposed limiting law ties the height histogram to the square of a sine wave.

The main equation describes directed steady balance. It makes no claim about physical temperature, time evolution or relaxation. [Using one conductance per link](proof.md#changing-the-physical-assumption) explains exactly when the order effect disappears. All infinities here mean agreement on every fixed forward layer, with the full outgoing remainder retained in finite calculations.

These are local research notes. The proof arguments await independent review. [The checks and nearby literature](checks.md) distinguish this experiment from earlier work on graph equations, one-dimensional walks and Gray codes. No priority claim.


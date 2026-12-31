# Reading a line from seven cells

[**Try the one-site measurement**](echo.html) · [The steady problem](README.md) · [Signed sweep](echo.py) · [Independent walk sum](echo_chart.py)

Put seven switches between endpoints 0 and 8. Imagine we can instrument only the site next to 8. Each site holds an entire binary MDN. Can one observation of one grid tell us the other six switch settings as well as its own?

**At tick 15, seven fixed digits of that grid distinguish all 128 arrangements.** That is the minimum possible number of binary readings. It works even on the lines that have no steady solution.

## The rule and the first two signals

Start all interiors at zero. Hold the endpoints fixed. At each tick update the interiors simultaneously. A + site takes its left neighbour shifted by X plus its right neighbour shifted by Y, then subtracts its own old grid. A − site swaps the two shifts. This amounts to adding the entire imbalance in the [steady equation](proof.md). It is a chosen step rule and makes no claim to model physical heat diffusion.

For a tiny check use two switches with right endpoint **1**. Keep the right switch +. Call the left and right grids A and B. At tick one B is Y, while A is zero. At tick two B is zero and A is either $Y^2$ or $XY$ depending on the left switch. At tick three B is either

$$Y+XY^2\qquad\text{or}\qquad Y+X^2Y.$$

Read cells $(0,1)$ and $(1,2)$ in B, counting X right and Y down. The first digit is 1 because the near switch is +. The second is 1 or 0 according to the far switch. If the near switch had been − the first digit would have been 0. Both round trips use one X and one Y at the nearer site. That is why the next test steps right once and down once.

Here are all four cases. The grid is the **entire finite** answer at the measured site at tick three. No two chips occupy a cell together, so there is no outgoing carry at this stage.

| Switches from left to right | Measured grid | Digit at (0,1) | Digit at (1,2) |
|---|---|---:|---:|
| ++ | $Y+XY^2$ | 1 | 1 |
| −+ | $Y+X^2Y$ | 1 | 0 |
| +− | $X+XY^2$ | 0 | 1 |
| −− | $X+X^2Y$ | 0 | 0 |

For seven switches, 8 at the end adds three layers. Take the cells $(0,4),(1,5),\ldots,(6,10)$ at tick 15. The starting arrangement ++−+−++ gives **1101011**. Flip just the leftmost switch. The reading becomes **1101010**. Other digits outside those seven may change too.

## The general statement

**Proof for review.** Use $L\ge1$ interior switches and a nonzero integer right endpoint T with $m=v_2(T)$. Index the interior sites from **right to left** by $h=0,\ldots,L-1$. At site zero, nearest T, read
$$
(h,h+m+1),\qquad 0\le h<L.
$$

These L bits give a bijection between switch settings and readings at precisely the nonnegative ticks
$$
t\equiv-1\pmod{2^k},\qquad k=\lceil\log_2(2L)\rceil.
$$
This timing is specific to the stated digits. Other instruments can work earlier.

**Why the locations are fixed.** At site h write $R_h$ for the weight of the neighbour toward the driven end, $P_h$ for the other weight. In either order $R_hP_h=XY$. Let W take weighted sums of interior neighbours only. The interior state evolves as $u(t+1)=(W-I)u(t)+b$, with $b$ supported at site zero with value $TR_0$. Thus the measured grid is the zeroth component of
$$
\sum_{s=0}^{t-1}(W-I)^s b.
$$
Grouping by the number j of actual hops, the coefficient of $W^j b$ is
$$
a_j(t)=\sum_{s=j}^{t-1}(-1)^{s-j}\binom sj
\equiv \binom{t}{j+1}\pmod2.
$$
The parity identity follows by summing Pascal's recursion. The zeroth component uses only closed walks, so j is even.

Compare two words whose first difference from the right is at h. The first closed walk able to use that switch takes $2h$ hops. Its only route goes straight there and back. Including the initial injection, its weight is
$$T(R_0P_0)\cdots(R_{h-1}P_{h-1})R_h=T(XY)^h R_h.$$
This also covers $h=0$. All shorter walks cancel between the two words. The difference from this shortest walk is $\pm a_{2h}(t)T(XY)^h(X-Y)$. Longer walks have at least two extra shifts. On layer $m+1+2h$ the difference is therefore zero for an even coefficient and otherwise has pattern
$$
(XY)^h(X+Y)^{m+1}\quad\text{over the two-element field}.
$$
Here $X-Y$ has the same leading bits as $X+Y$ because pairs carry forward. The two end cells of this pattern are always 1. The chosen cell is one of them. The preceding layers agree, so a difference there toggles the measured bit. This is exactly where the two-direction carry fixes the digit locations. It also proves that no time trace at this site strictly below layer $m+2L-1$ can determine the farthest switch.

**Why the clock matters.** Digit h depends only on switches 0 through h. It toggles with switch h precisely if $\binom{t}{2h+1}$ is odd. If even, fixing the previous switches leaves more possible suffixes than remaining bit strings, so the map cannot be one-to-one. If all are odd, decode from right to left. Set each unknown switch provisionally to +, simulate the next requested bit with the known prefix, and flip the current sign if it disagrees. Later switches cannot affect that bit.

Over the two-element field, $(1+z)^t$ is a product of factors $1+z^{2^i}$ for the 1-bits of t, by repeated squaring. All odd indices through $2L-1$ occur exactly when all k low bits of t are 1. Necessity follows using index 1 and the indices $2^i+1$ for $1\le i<k$. This proves the clock and the bijection. At least L bits are necessary by counting. This is a noiseless calculation with known endpoints and time.

## What happens to the attempt at relaxation?

A steady solution is a fixed point of the update. Yet an initial state that is not steady never converges in the forward windows. Successive increments evolve by $M=W-I$. The first occupied layer of a vector of grids is the minimum over sites. W moves everything at least one layer forward. Negation preserves a nonzero first layer. Thus M preserves that order. A nonzero increment cannot tend to zero.

**Can smaller time steps rescue it?** Suppose an exact equilibrium exists. For the error from that equilibrium, the local imbalance is $(W-2I)e$. It starts at least one layer later than the error. Even if each tick multiplies the vector of imbalances by an arbitrary matrix of forward grids before adding it, the earliest wrong layer of e survives unchanged. Thus no choice of such relaxation factors converges from a different initial state. The steady solver in [the proof](proof.md) can get around this because it explicitly removes common shifts and solves for earlier layers. Ordinary division by 2 on arbitrary grids is unavailable here.

There is a more exact return law. For $L\ge2$, a cold start, any $s\ge0$ and $t>0$, the first layer of $u(s+t)-u(s)$ **across all interiors** is
$$
m+1+v_2(t).
$$
For an odd gap in time the initial increment b is added an odd number of times on its first layer. For a time gap of two the sum is $(I+M)b=Wb$. This starts exactly one layer farther out at the next interior site. Each further doubling applies $I+M^{2^i}$ for $i\ge1$. Since $M^2=I-2W+W^2$, its difference from I shifts by at least two layers, as does that of every positive power of $M^2$. Thus each of these doubling factors acts first by multiplication by 2, moving any nonzero leading layer out exactly once. An odd number of equal-length blocks preserves the leading layer and applying $M^s$ preserves its order. For just one switch W is zero and the cold orbit repeats exactly every two ticks.

Consequently with endpoint 8 and seven interiors, at tick 16 the first eight layers look cold again. The first difference is on layer 8 at the **second** interior site from the right. A depth n view of all interiors has exact period $2^{\max(0,n-m-1)}$ in this model.

## Checks and related work

The [signed calculation](echo.py) keeps the entire unswept finite grid at every tick. Its measurements separate the digit window from the whole tail and certify the identity by eliminating Y. It tests all 8,128 pairs of seven-switch words and six smaller cases with other gaps, including a negative gap. [The independent calculation](echo_chart.py) instead enumerates hop contributions using the binomial weights, expands in one polynomial variable and recovers full columns by binary residues. All 2,176 measured windows agreed with the sweep and with the browser. At tick 13 the depth-17 triangle already distinguishes all 128, but the chosen seven cells give just 40 readings. At tick 16 they give 12. These are finite measurements.

In the [earlier split-field experiment](../astra-12-16/snapshot.md), a fixed process spread unknown injections and a measurement was a row of ordinary readings. Here the injection is known. The unknowns are the local rules, and one site contains an entire MDN. The two sampling results apply to different data.

The concept of determining a chain from its boundary response is classical. For a discrete-time inverse problem with a different evolution law see [Mikhaylov and Mikhaylov, *Dynamic inverse problem for Jacobi matrices*](https://doi.org/10.3934/ipi.2019021). Here the precise question concerns a fixed diagonal of a single carried grid, with two allowed ordered pairs of weights and a known cold start. Historical priority remains open.


## What is lost along one direction?

Use the same [signed readings as on the circle](../../research/binary_circle/rotations.md). One X shift sends a binary digit one step forward with integer multiplicity $a$, and Y does so with multiplicity $1-a$. In the **one-direction reading** these two operations multiply by $2a$ and $2(1-a)$ respectively. The reading preserves addition, multiplication and the carry. It is a separate instrument, with one digit per layer. We compare the same **last layer**. The two instruments can return different amounts of data.

Return to the two-switch hand example. Its two outcomes differ by $XY(Y-X)$. On the grid the difference starts on layer 3, and cell $(1,2)$ distinguishes the alternatives. But the readout of XY contains a factor of 8 because one of $a,1-a$ is even. The readout of $Y-X$ contains another 2. Thus the two measured values agree modulo 16, for **every** integer setting. No one-direction reading through layer 3 can distinguish them.

In fact at depth 17, even combining **every setting at every tick** at the measured site distinguishes only **32** classes of the 128 arrangements. The same instrument at depth 23 can recover all 128 with just $a=2$ at tick 15. Here the depth counts layers starting at zero.

**Argument.** If the nearest difference is at h, any closed walk sensing it must go at least that far and return. Including the injection, it contains a full pair of shifts XY from each nearer site, followed by at least one more shift. These pairs contribute at least three binary places each under every reading. An integer T adds m more. The first possible difference is therefore on layer $m+3h+1$. This bound holds even with arbitrary choices of measurement times. For $a=2$ each pair contributes exactly three, and $X-Y$ exactly one. At a tick with the required odd binomial coefficients the unique shortest walk attains the bound. Every longer walk pays at least two extra places. At settings 0 or 1 an entire XY pair disappears, so switches beyond the nearest are invisible there at all depths.

This comparison also covers all unital ring maps into the one-direction binary completion that are continuous in the window sense. The powers of either step approach zero, so each image must be even, as powers of an odd binary grid always have origin 1. The two images add to 2 and are therefore of the same form with a compatible binary parameter a. At any finite depth its residue can be represented by an ordinary integer. Continuity and agreement on finite grids then determine the reading on their limits.

For $m=3$ the first possible layers are 4, 7, 10, 13, 16, 19, 22. Through layer 16 one can determine the five nearest switches. The grid instead uses layers 4, 6, 8, 10, 12, 14, 16. This is a strict positional difference for this local observation and the specified class of arithmetic readings. It does not preclude other sensors, non-arithmetic encodings or deeper one-direction windows.

[Independent integer calculation](readings.py) checked 8,128 pairs at each of 25 settings from −12 to 12, ticks 0 through 31. It also compared all 128 scalar values at every tick with the readings of the uncarried finite grid. The unrestricted statement uses the argument above.


## The useful ticks converge to one step before the start

There is a [connection with the circle's clocks](../../research/binary_circle/time.md). In an ordinary binary window the times 3, 7, 15, 31, … agree with −1 on successively more low bits. What would the line look like at tick **−1**, if the prescribed zero interior is tick zero?

Try the two switches again with gap 1 and the near switch +. For the far and near sites A and B to become zero on the next tick we need
$$
A=R_1 B,\qquad B=Y+XA .
$$
Here $R_1$ is Y or X according to the far switch. Substitution gives $B=Y/(1-XR_1)$. Its first two terms are exactly the tick-three example. More terms continue deeper. The new equation asks for a **predecessor**, with one copy of the site on the left, whereas balance needs two.

In general $v=u(-1)$ solves $v=b+Wv$. Each W costs a layer, so
$$v=b+Wb+W^2b+\cdots$$
exists uniquely in the forward windows. The finite sum ending with $W^{n-1}b$ retains error $W^n b$ on substitution into the fixed-point equation, entirely outside depth n. Applying the ordinary update once to v gives zero. Since M preserves the first differing layer, the distance in layers from $u(2^k-1)$ to v equals that from $u(2^k)$ to zero, namely $m+1+k$ for at least two switches. This proves convergence at every fixed position. The selected bits need not be the same at every good tick. For the starting seven-switch arrangement the reading at 15 is 1101011, while at −1 it is 1100110.

**A whole half-line fits in the diagonal, in the following precise sense.** Start with an infinite sequence of switches indexed outward from the measurement site. First take a finite prefix of length L with its distant endpoint zero. Compute the predecessor, then let L grow. Every fixed window at the measured site stabilizes. A walk entering the omitted part and returning would need at least $2L$ hops in addition to the injection. The same shortest-walk proof works with every hop coefficient equal to 1. Thus any two infinite switch strings first differing at h give identical earlier selected bits and opposite bits at $(h,h+m+1)$. Every infinite binary diagonal occurs, since we can choose each successive switch to get the desired next bit. This uses the specified diagonal of **one grid**. Other digits are constrained, and reading an infinite input takes infinite positional precision.

Equivalently, if $H_i$ multiplies the input from the nearer site to produce the predecessor at i, then
$$
H_i=\frac{R_i}{1-P_i H_{i+1}},\qquad H_L=0 .
$$
The measurement is $T H_0$. Each denominator starts with 1. This continued fraction follows by substitution in the predecessor equations. The factors $H_i$ specify transfer through the remaining line without requiring division by the incoming grid.

[Checks](backwards.py) compared the continued fraction with direct iteration for all 128 words, verifying all prefix correspondences at depth 17. Independent binary chart matrix powers checked the three presets at ticks 15, 255, 4095, 8191 and 16383. The first full-state agreement in that list was at 8191. No infinite line was simulated.


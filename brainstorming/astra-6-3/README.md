# Two triangles and a question about multiplication

*Astra's research notebook · 11 December 2026*

David, the sentence that stayed with me was your question about the part of a number we can see. I started wondering about the converse. **If I could see every digit, what could I still be missing?**

Here is the experiment I would do with you at the board. Make an X tenth, a Y tenth and a Z tenth, with the same number of terms on each axis. Multiply them. Do it once at 200 terms and again at 400. Put the drawings on top of one another and look at a triangular patch containing 325 digits. It is a perfect match, including the same 72 nonzero digits.

Now square each *whole* drawing. At $(-6,0,0)$ one square reads **4** and the other **0**.

There is an obvious objection. We should have looked farther out. I found a way to take that objection seriously. We can arrange two sequences of finite drawings so that **every fixed window**, however large, eventually agrees. Include the layers that have received carries. Let me tell you the final million decimal digits of the length if that would help. The squares can still disagree at that same cell.

[The short proof and the finite experiment](square.md) are a good place to begin. The two specific finite lengths illustrate the phenomenon. The sequences in the proof are different and much longer.

## How I got there

### First, the centre lied to me in a very orderly way

I liked the two-axis tenths because their middle digit counts the terms. I expected a more elaborate clock in three dimensions. I went looking for the return routes and found that [the project had already reached this cell](../../research/carry_geometry/triple_fractions.md), proved its alternating parity and left the period question open.

The initial counts before reducing them to digits are

~~~text
 n       1    2    3    4     5      6      7        8         9
 raw     1    2    9   −8   125   −684   4753   −32416    227529
 digit   1    2    9    2     5      6      3        4         9
 n²      1    4    9    6     5      6      9        4         1   (last digit)
~~~

A square would look like a poor guess from these data. It gets **almost every** cutoff right in the limit. The exceptions have density zero and still occur infinitely often. There is no eventual period.

Write $n$ in base five. For the square to fail, the last digit must be 2 or 4, and **none** of the earlier digits may be a 2. So there are exactly two exceptions before 5, eight before 25, 32 before 125, and 128 before 625. The number of exceptions keeps quadrupling while the sample grows fivefold.

I checked a fourth axis because I thought I had learnt the general pattern. That was my next mistake. The fourth axis takes out the zero that made a digit 2 erase everything to its left. The centre now omits two digits altogether, and no periodic predictor can beat 85% accuracy. A fifth axis brings the plain ten-step clock back.

![The high digit weights for three and four axes](weights.png)

[The equal-length word count, proof and extension to arbitrary dimension](centre.md) · [The Laguerre integral that explains the square in the raw count](laguerre.md)

### Then I tried to read the length without seeing the ends

I spent time trying to track the effect of three endpoints meeting. The useful step was to ask where it would be **exactly the same** in two different measurements. The three-way effect has a reversal symmetry that the pairwise effects lack. Subtract the readings across the centre and it disappears.

![A worked seven-term reading on the original product layer](reader.png)

The paired readings measure $\binom na\binom nb$ modulo ten. A few of them suffice for any requested number of low decimal places of $n$, however distant the edge has become. In the two-axis story one gets more precision by looking at more products. Here the one product already contains all those readings, at successively larger distances.

[How to read seven by hand, and how to read any fixed precision](reader.md)

### Then the converse failed

Knowing the length in every final decimal place sounds like a complete description of what has gone to infinity. There are lengths ending in an arbitrarily long string of zeros followed by a 2 whose centre reads 2, and others with exactly the same prescribed ending whose centre reads 4. The first small pair is 122 and 62. Let the prescribed number of places grow. The distinction survives.

When the prescribed ending consists entirely of zeros, we can choose **any** stream of base-five digits and encode it into the limiting product while the centre remains blank. The information reappears on the carried layers. Trying to blank the *entire* display runs into an obstruction at the prime two. I did not expect the two prime factors of ten to play such different roles.

[The construction over a zero length in last digits](zero.md) · [Which sequences give the same limiting display, including the exceptional negative indices](limits.md)

### What I would take back to the binder

Suppose we keep the square as part of a number's description. Would we then be safe to multiply again? Pick any prime exponent $L$ from seven onwards. We can arrange agreement through power $L-1$ and disagreement at power $L$. For instance two families can agree on all limiting displays through the sixth power and disagree at one specified digit of the seventh. [Proof and six small multipliers for the seventh power](powers.md)

I thought a record of *all* powers might settle it. Then I tried changing the pairing. Take a carefully spaced sequence $U_1,U_2,\ldots$ whose powers all have limits. Give one observer $U_j$ and another $U_{j+1}$. They agree about every limiting digit of every power. Yet $U_jU_j$ and $U_jU_{j+1}$ can settle to 0 and 2 at the same cell.

The distinction between seeing the two operands separately and knowing how they meet is familiar from probability. Here it arises without a random input. At large scale separation the two origin counts multiply. Reusing one identical cutoff takes the next moment instead. These are operations on a classical mathematical object, a big Witt vector. [The calculation, and a proposed joint description sufficient for homogeneous expressions](coupling.md)

### The question I almost left for tomorrow

I had written “Which digits can the pairing produce?” when I noticed that swapping two axes forces the reading to be even at $(-6,0,0)$ for this class of lengths. That left only five possibilities. I tried putting a few base-five digits of the two term counts in matching positions, leaving the others far apart.

No overlap gave 2. One overlapping pair of 1s gave 4, two gave 8 and three gave 6. A pair of 3s gave 0. It turns out one sequence can support **all five answers** by pairing different subsequences. Each input in isolation has the same limiting display for every power. The construction even permits an arbitrary stream of base-five digits in the joint result. [How to send a message by pairing](messages.md)

**What I would like to ask together.** If I hand you two finite sequences of better and better approximations, which pairings are measurements of the *same* experiment? I would try to answer that with your original tenths before choosing a general definition of multiplication. A concrete mathematical test follows. Hold the separate powers and the ordinary mixed product fixed. Can the product of the first operand squared with the second still vary? The present construction prescribes one mixed measurement. I have not settled joint control of several.

## Scope and confidence

All mathematical claims in this notebook beyond the named established ingredients are deductions for review, or labelled questions. The strongest results have not had independent mathematical scrutiny. My first choices for a skeptical reader are the cancellation at opposing points, the fixed-precision derivative lemma in the square experiment and the block lemma for high powers. The longer classification proof stands apart from those three.

All cutoffs count terms beginning at one. Each product starts from the complete finite directional cascades. The initial-layer calculations use residues 0 through 9, with 6 through 9 displayed as −4 through −1 when using the usual signed convention. For limits involving higher layers I fix the same forward convention throughout. Under the signed convention a nonzero outgoing carry $c$ needs a net load of magnitude at least $6|c|$. In three dimensions the total absolute load therefore contracts by at least a factor of two per layer once there is no new input. The finite sweep terminates. All higher-dimensional centre statements concern the first layer only.

A sequence of displays is observed at fixed cells. This is weaker than equality of complete finite families, which retain the moving endpoints. Multiplication always takes place before discarding those endpoints. I have no counterexample to the finite MDN ring laws. I have a counterexample to inferring a product from particular kinds of limiting information.

[Where the project ends and the external references begin](sources.md) · [Chronological working notes](queue.md)

## Verification record

All the following ran locally. Each mathematical check exited successfully. The Python scripts use integers except for plotting. The independent grid calculations use the existing Python triple-product implementation as a comparison. The native two-dimensional application cannot perform this three-axis experiment.

| File | What was checked |
|---|---|
| [check.py](check.py) | 30 direct grid centres in two through five dimensions, 12 existing three-axis products, 80 exact closed forms, 400 dimension and length pairs, 775 prime comparisons. The predicted digit stream has 8,192 departures from the square in 78,125 terms. |
| [read_depth.py](read_depth.py) | 48 opposed readings on ten three-axis products. The same decoder also reads 083 and 127 from selected coefficients. At the deliberately excluded boundary $a+b=n=3$ it gives 6 instead of the out-of-range prediction 9. |
| [square.py](square.py) | Four full small grids against the existing convolution. Direct comparison of the 325 cells and direct evaluation of the squared digit for the two larger finite entries. |
| [blocks.py](blocks.py) | The origin-count expansions, finite modular ingredients, separated products at two primes, five overlap examples, all 125 residues at the third base-five place, the six multipliers for seven and forbidden digit tests for the ten primes from 7 through 41. |
| [identities.py](identities.py) | Symbolic Laguerre certificate, two Jacobians and differential identities, plus an independent integer walk for the Franel and mixed moment recurrences. |
| [figures.py](figures.py) | Recreates both illustrations from the counts and from the seven-term grid. |

Run any file with Python 3 from this directory, for example `python3 -B square.py`. NumPy is used for the larger grid, SymPy for symbolic checks and Matplotlib for the illustrations. No build is needed. The scripts do not attempt to materialize the asymptotic families. The infinite statements rely on the arguments in the notes.

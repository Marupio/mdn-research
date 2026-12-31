# Why four counters are enough

[Short version](start.md) · [How to predict single jumps](pairs.md) · [Checks](followup.md)

Put four counters at the origin. Send one to each of the four cells below. Coordinates count right and up steps from the starting cell. All four counters are present together after this **one** move.

| Right, up | Diagonal, the sum | Sideways steps, the difference |
|---|---:|---:|
| 6, 6 | 12 | 0 |
| 11, 5 | 16 | +6 |
| 5, 11 | 16 | −6 |
| 14, 14 | 28 | 0 |

Why those places? The two on the sides go unusually far sideways for their diagonal. The two in the middle balance them.

## First check, how wide is the spread?

Choose heat units in which the mean squared distance after 12 time steps would be 12. A counter on diagonal 12 at the middle scores **12 below** that expectation. One at distance 6 on diagonal 16 scores **20 above**, because $6^2-16=20$.

Add the four differences. **−12 + 20 + 20 − 28 = 0.** The same total as four at the origin.

## Second check, how much reaches the outside?

Squaring distance twice gives extra influence to the outer counters. For a heat pulse the mean fourth power is three times the square of elapsed time. If the landing times differ, we also have to account for how far a counter had already moved when the next carry began.

Here's the recipe for one counter. Take its score from the first check, square it and triple it. Then subtract twice the fourth power of its sideways distance. The [translation calculation](design.md#why-this-controls-mixed-layers) explains why this works.

| Landing | First score | Second score |
|---|---:|---:|
| Middle on 12 | −12 | $3(12^2)=432$ |
| Either side on 16, each | 20 | $3(20^2)-2(6^4)=-1392$ |
| Middle on 28 | −28 | $3(28^2)=2352$ |

Again the four scores sum to zero. Reflection cancels the odd powers. These checks ensure both totals stay unchanged when we carry at **any** cell. At a cutoff count everything still waiting beyond it. Stop just before layer 16 and you see only the first counter. The three others belong to the answer too.

### Three ways to buy the same two tests

| Design choice | Counters per carry | Last landing layer from the origin |
|---|---:|---:|
| Keep the binary packet size for a single jump | 64 | 6 |
| Single jump with the fewest counters | 6 | 12 |
| Let the counters use different layers | 4 | 28 |

The six-counter rule sends four to the middle of layer 12 and one each to distances ±6. The price of different choices depends on whether small digits or short carries matter more. For a shorter single jump the [12-counter example](start.md) lands on layer 4.

**The rest is optional.** These are local proof arguments for review. The minimum reach for four is also supported by two exhaustive searches.

## What arithmetic are we creating?

Use digits 0 to 3, with the relation

$$4=X^6Y^6+X^{11}Y^5+X^5Y^{11}+X^{14}Y^{14}.$$

At each cell keep the remainder modulo four and send the quotient to each of the four shifts. Addition and multiplication use the [usual forward conventions](arithmetic.md). Under the binary reader, 4 has a bit on layer 2 while all four proposed destinations are beyond it. This cannot be a binary shortcut. Compared with $4=(X+Y)^2$, even the base-four reader sees a difference on layer 2. All four new destinations advance both coordinates. Unlike the ordinary pair, a carry can leave no descendants on either outer axis.

## Why the single-layer numbers are what they are

On layer 4 with symmetric weights let $a$ be the fraction at each end and $b$ at each inner side. The distances are 4 and 2. The tests give $32a+8b=4$ and $512a+32b=48$, hence $a=1/12$, $b=1/6$. The rest, half, stays at the middle. That gives the [fractional row](start.md).

For the smallest symmetric packet on any one layer, list the distances of just one side's individual counters as $x_i>0$. Let $B$ be the total including the middle. Then

$$3=\frac{E D^4}{(E D^2)^2}
=\frac{B}{2}\frac{\sum x_i^4}{(\sum x_i^2)^2}\le B/2.$$

Equality demands one pair and all remaining counters central. Thus at $B=6$ the side distance satisfies $d^2=3n$ on layer $n$. Its middle cell requires even $n$, so $d$ is divisible by 6. The first choice is $d=6$, $n=12$. The [64-counter minimum](design.md#smallest-jumps) has the separate requirement $B=2^n$.

## Why fewer than four cannot work even with different layers

For this stronger claim allow asymmetry and repeated destinations. Require preservation of the two scores at every translation, with unit counters, strictly forward landings and conserved count. Expanding the translated first score forces the sum of displacements to vanish. Denote the individual displacements by $d_i$, layers by $n_i$, and first scores by $a_i=d_i^2-n_i$. The two score sums require

$$\sum a_i=0,\qquad 3\sum a_i^2=2\sum d_i^4.$$

One counter would stay at the origin. For two, the displacements must be $d,-d$ and scores $a,-a$. This gives $3a^2=2d^4$, impossible for nonzero integers by counting factors of 2. Zero displacements would force all layers zero.

For three, put $S=\sum d_i^2$. Since $d_3=-d_1-d_2$, expansion gives $2\sum d_i^4=S^2$. Write the scores as $a,b,-a-b$. We would need

$$6(a^2+ab+b^2)=S^2.$$

Remove the common factors of two from $a,b$. The bracket left over is odd in each of the three possible nonzero parity patterns. Thus the left side has an odd number of factors of two and the right an even number. The all-zero case again forces zero layers. Four is therefore minimal.

## Is there a shorter four-counter rule?

**Checked by exhaustive computation.** Through layer 28 exactly one unordered set with repetitions passes, even if we allow asymmetry. [One search](four.py) matches pairs of opposite score totals on all 434 possible cells. [The other](attack.py) fixes the four displacements and solves two linear equations for the remaining layers. Both require the four backward heat scores of degrees 1 to 4. The first and third are necessary for preservation of the second and fourth at every translated starting point, by expanding the translated polynomials. The answer is the opening table.

**Hand argument with symmetry.** Four central counters cannot pass. For two reflected pairs at displacements $d,e$, their two first scores must be opposites, say $a,-a$. Then $3a^2=d^4+e^4$. Modulo 3 both distances must be multiples of 3, forcing $9\mid a$. Dividing the distances by 3 and the score by 9 repeats the equation, impossible unless all vanish.

That leaves a pair at distance $d>0$ on layer $d^2-A$ and two central landings at $A-h,A+h$, with $0\le h<A$. The second test says $2d^4=6A^2+3h^2$. Thus $3\mid d$, and $A,h$ have the same parity because the central layers are even. Modulo 2 the equation forces $h$ even, hence $A$ even. If $d$ were odd the equation would fail modulo 4. So $6\mid d$. For reach at most 28, $2d^4<9A^2\le9(28)^2$ forces $d=6$. Then $h^2=864-2A^2$ with $h<A$ leaves even $A=18$ or 20. Only 20 gives a square, $h=8$. This proves the symmetric minimum and uniqueness.

## Does a positive finite input settle?

**Proof for review.** Yes. The sum of all counts is finite and conserved. Each settled nonzero digit permanently removes some active count, so only finitely many such events occur. If movement continued, stop just after the last such event and keep the finite unprocessed remainder. All further incoming amounts would have to be divisible by four.

Label a position by $8d-3n$ using its global displacement and layer. Only the step to $(11,5)$ preserves this label. Every other step decreases it. Take the largest label still present. Its counters can only feed that same label by sending one quarter along $(11,5)$. Beyond the last position in the saved remainder on this line, a continuing positive count would therefore have to divide by four exactly forever. It cannot disappear either, because the final positive count on the line must send a positive quarter onward. This contradiction proves termination. It makes no assertion about signed inputs.

In the test with 1,024 at the origin, 3,310 individual group moves leave 568 occupied cells and the final one lies on layer 420. The two implementations agree on these totals.

# A rotation you cannot halve

[Start with the picture of the circle](shape.html) · [Read the illustrated explanation](shape.md)

[Try MDN time and the three spirals](time.html) · [Why counting the lights tells the time](time.md)

[What an XY step predicts and how to test it](interior.md)

[Give the rows different rates and watch time climb](velocity.html) · [Why two MDN rates suffice](velocity.md)

[Watch the distance coordinates and the edge turns](rows.html) · [Angles and the row rule](rows.md)

[Two starting points, the grey dots and the full squared distance](chords.md)

[Draw the A, B plane and follow the 110 turn](orbit.html) · [Why the four stops form a tetrahedron](orbit.md)

[Motion · How many fixed turns can visit every dot?](motion.md)

On an ordinary unit circle the point $(0.6,0.8)$ has two coordinates. Here
each coordinate is an entire MDN. We keep $A^2+B^2=1$. If applying a turn
twice gives the original rotation, we have found a half. Does every rotation
have one?

**There is a binary MDN rotation whose every signed one-direction reading has a half-angle. Each has a quarter-angle, too. The rotation itself has neither.** Three readings suffice to catch the contradiction.

[Try the digits](circle.html) · [Opposite limits](limits.md) · [Which windows can continue?](windows.md) · [Rotations, halves and reconstruction](rotations.md) · [Exact checks](checks.txt)

This is a mathematical exploration of the [forward windows](../forward_completion/README.md). The arguments below have computational checks. Independent review and historical priority remain open. The earlier [vector study](../vector_circle/README.md) put ordinary points into directional fractions. Here both coordinates are themselves grids, and the question is which pairs actually solve the equation.

## A pencil experiment

Put a 1 at the origin of grid A. Put a 1 two steps to the right in grid B. Leave the cells farther out blank. A blank is an invitation to write a digit later. All unoccupied cells on layers 0, 1 and 2 are **known zeros**.

Multiply as usual for MDNs. Positions add. In binary a pair in a cell carries one to the right and one upward, so the two single steps obey $X+Y=2$. A layer is all the cells with the same total number of steps.

$$A=1,\qquad B=X^2,\qquad A^2+B^2=1+X^4.$$

A four-layer instrument sees a perfect 1. The first discrepancy sits on layer 4. Can you put anything in the blanks to make the point lie on the unit circle?

The first available change to A is some pattern $P$ on layer 3. Squaring adds $2P+P^2$. Only $2P$ can reach layer 4. Each of its bits sends a pair of neighbours there. A change to B starts affecting the square still later. **You can toggle neighbouring pairs, but you cannot remove a solitary 1.** The point is impossible.

Now add one neighbour to the original B. Nothing changes on the four-layer instrument.

$$B=X^2+XY=2X.$$

This time the discrepancy on layer 4 has two 1s, at $X^4$ and $X^2Y^2$. The middle term $2X^3Y$ carries onward. Give A two new digits, $X^3+X^2Y$. Their pairs toggle the two ends and toggle the middle twice. The discrepancy moves out. We still owe the later layers.

| Layer | A in one continuation | B in that continuation |
|---:|:---:|:---:|
| 0 | 1 | 0 |
| 1 | 00 | 00 |
| 2 | 000 | 110 |
| 3 | 1100 | 0000 |
| 4 | 10100 | 00000 |

Read each line from the pure X end toward the pure Y end. The [continuation proof](windows.md) pays the entire debt. You may insist that the rest of B be **exactly zero**. Then every missing digit of A is forced.

This is where I found a use for the blank. If the two blanks in A at $X^3$ and $X^2Y$ were recorded as zeros, we would have destroyed the only possible repair. The blank is knowledge about a digit. Giving it the arithmetic of zero changes the question.

## What shape did we get?

In finite binary grid arithmetic the equation $A^2+B^2=1$ has just the four compass points, even with finite backward steps. Allow every successive forward window to settle and each compass point acquires infinitely many branches. Fix the branch near $(1,0)$.

* B starts with zeros on layers 0 and 1. From layer 2 onward write **any even number of ones on each layer**, independently. A is determined.
* If B first moves on layer $r$, A first moves on layer $2r-1$. For a neighbouring pair in B the first reply in A is another neighbouring pair, with the common displacement doubled.
* Applying the rotation twice moves the first change in B out exactly one layer. The new leading pattern is the old one carried to both neighbours, with coincidences cancelled. Repeated doubling draws Pascal's triangle modulo two on the successive leading layers.

Of the 4,096 pairs at depth 3, 256 look like points. Only 32 survive one more layer and 16 can continue forever. At depth 5 there are 262,144 apparent points and 2,048 that can continue forever. [Proof, counts and sharp failure time](windows.md)

So a circle looks like a branching tree when seen by successive windows. The choice of how to look matters. With the topology of agreement on layers there is no nonconstant continuous journey from an ordinary real time interval around this circle. Each finite window would have to remain constant. There is still an exact law of rotation and an additive angle.

## The experiment I like best

Choose the single interior cell $t=XY$. Build the two grids

$$
A=\frac{1-t^2}{1+t^2},\qquad B=\frac{2t}{1+t^2}.
$$

The denominator starts with a 1, so the forward division exists. Multiplying out proves the circle identity. B opens with $X^2Y+XY^2$ on layer 3. A answers with $X^3Y^2+X^2Y^3$ on layer 5. Both coordinate axes of this point agree with the identity rotation forever.

To ask for half a rotation, look for **one** circle point which, applied twice by complex multiplication, gives this point. For the parameter $u$ of a prospective half, the doubling rule is

$$ t=\frac{2u}{1-u^2}. $$

A half of this rotation must be near $1$ or $-1$. Changing its sign leaves its square alone, so we may always use the branch near 1. There $u$ has a zero origin digit. The denominator is invertible. Thus $t$ must be twice a grid. **XY cannot be twice a grid.** Its layer has odd parity. That settles the grid question.

Now make a family of one-direction instruments. Each sends the X step to $a$ copies of the single forward step, and the Y step to $1-a$ copies. Signed copies are allowed. The two outputs still add to one step, exactly what a binary carry needs. This is an external reading of the whole arithmetic, with the instrument setting recorded.

| Setting $a$ | X copies | Y copies | Reading of $t=XY$ | Successive halvings possible |
|---:|---:|---:|---:|:---|
| 0 | 0 | 1 | 0 | unlimited |
| 1 | 1 | 0 | 0 | unlimited |
| 2 | 2 | −1 | −8 | exactly 2 |
| 3 | 3 | −2 | −24 | exactly 2 |
| 4 | 4 | −3 | −48 | exactly 3 |

In one-direction binary arithmetic, the reading is $4a(1-a)$. One of two consecutive integers is even, so **every** reading is divisible by 8. That buys two halvings in this arithmetic. The [proof](rotations.md) explains why the last factor of 2 is needed just to belong to the angle parameter domain.

You can catch the problem without seeing the original grid. For any grid, take readings at settings 0, 1 and 2. Subtract twice the middle from the sum of the ends. The answer must be divisible by 8. For the first two settings a principal half must give parameter 0. At the third setting it must give 4 modulo 8, since $2u/(1-u^2)=-8$. Its second difference would be 4 modulo 8. The individual halves cannot be readings of one object.

This tension persists however close to the identity we insist on starting. With eight factors in place of XY the grid still has no half, yet every one-direction reading can be halved at least **14 times**. And all the readings taken together uniquely determine the original grid. [The exact bound and a reconstruction algorithm](rotations.md#how-much-do-the-readings-know)

## What I would keep from the conjecture

Try $(-3/5,4/5)$, then $(-15/17,8/17)$, then $(-63/65,16/65)$. These are the points with parameters $2,4,8,\ldots$. The same fractions converge to $(-1,0)$ in ordinary distance and $(1,0)$ in binary windows.

Now put the interior digit back. Use $XY+2^n$ in one sequence and $XY/(1+2^n)$ in another. **Both converge to the identical MDN rotation. Yet every fixed signed one-direction instrument, reading the finite fractions in the reals, watches the two sequences approach opposite ends of a diameter.** In fact one can prescribe the real limits separately at all integer settings while keeping any chosen full binary limit. [Two ways of taking a limit](limits.md)

A real-valued arithmetic shadow of this entire completion would have to do something impossible. Inside the one-direction part alone, start with $D=0$ and repeatedly replace it by $-2-D^2$. The first values are $0,-2,-6,-38$. Each update settles at least one more layer because the difference between two updates gains a factor equal to the sum of two even inputs, up to sign. The limiting grid satisfies $D+D^2=-2$, so

$$(1+2D)^2=-7.$$

No map preserving 1, addition and multiplication can take this arithmetic into the reals. In the other direction even $1/2$ has no place in the forward binary ring, as its origin would have to solve $2q=1$ modulo 2. A real-valued observation would have to give up some operation, restrict its domain or use a different completion. The existing fractional-word and fuzzy-boundary constructions have their own rules.

What held up beautifully was a narrower idea. All the one-direction readings together can remember **every digit** and still mislead us about what operations are possible. The missing information in the yes/no answers is how solutions at different settings have to agree. That agreement is measurable, down to one bit.

## One more step

I tried giving the observer a whole two-direction grid. A single interior digit $XYZ$ defeats **every linear** reading from three directions into two. A reading that allows a two-step displacement can catch it. [The shape of an observation](observers.md) gives the example, the sharp degrees 3, 7, 15 for increasing observer dimension, and a way to catch any such obstruction with only two directions. The price is how far out you may need to look.

## Reproduce

From the repository root, with Python 3.10+ and the already built local MDN library for the optional native check, run

~~~sh
python3 research/binary_circle/circle.py
python3 research/binary_circle/shadows.py
python3 research/binary_circle/limits.py
python3 research/binary_circle/observers.py
python3 research/binary_circle/check.py
mkdir -p build/binary-circle
c++ -std=c++17 -O2 -Ilibrary/include research/binary_circle/native.cpp \
  -Lbuild/qt-foundations/lib -Wl,-rpath,"$PWD/build/qt-foundations/lib" \
  -lmdn -o build/binary-circle/native
python3 research/binary_circle/check.py build/binary-circle/native
~~~

The [C++ probe](native.cpp) uses the existing grid input and multiplication for finite radii. It has no concept of an infinite rotation. The [Python code](circle.py) uses the existing carry sweep, with a separate [coefficient checker](check.py) and [reading inverse](shadows.py). The [interactive experiment](circle.html) runs offline in a browser. No native GUI behaviour or general fraxis convergence is inferred.

# What does one dot on the MDN circle hide?

[Turn the picture and change the digits](shape.html)

On an ordinary unit circle we know that $(0.6,0.8)$ belongs because
$0.6^2+0.8^2=1$. Keep the equation. Replace each coordinate with an entire
binary MDN. Now **two whole grids together make one point**.

Imagine photographing the circle with a camera that sees only the first few
digits in each grid. When two points have the same visible digits, the camera
shows one dot. What would we see if we increased the resolution?

## Start with one dot

Look at the two grids on the left. Each starts at the bottom left and
continues to the right and up, beyond the picture. A cell contains one digit.
Cover the three orange cells with your fingers. Everything you see agrees
with the point $(1,0)$.

![Two grids showing 110, next to the four permitted patterns plotted as corners of a cube](shape.png)

Uncover the cells. Read them in the order a, b, c, starting at the lower
right. Here we get **110**. The point was hiding something.

How many different things could have been hiding there? Three binary digits
allow eight combinations. But the equation $A^2+B^2=1$ rules out every
combination with an odd number of ones. The four left are

$$000\qquad110\qquad101\qquad011.$$

All four can be continued to genuine points. Each can be continued in
infinitely many ways. The later digits of A matter. For example, when B
starts as shown, the next four digits of A must be 1100. The
[neighbouring-pair calculation](README.md#a-pencil-experiment) shows why.

## How the cube got here

Use the three newly exposed digits as directions on a little model cube.
Start at corner 000. For 110 take a step along the first edge, a step along
the second direction and no step along the third. Mark that corner. Do
the same for the other possibilities.

The four marks give a regular tetrahedron. You can check it with a ruler
on a physical cube. Every pair of marks lies at opposite corners of one
square face. Each connecting line is a face diagonal of the same length.

The cube is a map of **three particular digits** in a small part of the
circle. The lines join alternatives for comparison. Nothing here says you
can move along those lines on the MDN circle.

## Pull back to the whole circle

A layer is a diagonal of one grid. Start with the origin, then its two
neighbours, then the three cells highlighted above. Our camera always
examines the same number of layers in both grids.

| Layers visible in each grid | Dots on the whole circle | What the camera has learnt |
|---:|---:|---|
| 1 | 2 | Which coordinate starts with a 1. Even $+1$ and $-1$ agree here because both are odd. |
| 2 | 4 | The sign is now visible. We can distinguish the four compass points. |
| 3 | 16 | Each previous dot separates into four, as in the cube. |
| 4 | 128 | Each of the sixteen separates into eight. The new diagonal has four digits with even parity. |
| 5 | 2,048 | The new diagonal has five digits. Four can be chosen freely and the last restores even parity. |

We count only dots belonging to actual infinite solutions. The same branching happens in all four parts. A quarter turn sends $(A,B)$ to $(-B,A)$. It remains on the circle. Doing this four times
gets you back, and closing or opening a layer works the same way after a turn.

Keep following **one** dot as it splits, making one choice each time. That
infinite record specifies exactly one point. The information in the whole
circle is captured by all such paths through the branching diagram.
[Why every permitted sequence works](windows.md#write-one-coordinate-freely)

## Does the drawing tell the truth about distance?

Take the edges from 000 to 110 and from 000 to 011. The cube gives the same
squared length for each, $1^2+1^2=2$ and $1^2+1^2=2$.

Now measure with the familiar squared-distance formula on the **two whole
coordinates**. For points $(A,B)$ and $(C,D)$ calculate

$$L=(A-C)^2+(B-D)^2.$$

Here L is itself a grid. We can test two results for equality without
saying which is larger. Both results start with zeros until the diagonal
four steps from the origin. On that diagonal the answers are

| Edge in the picture | Changed cells in B | First occupied diagonal of L |
|---|:---:|:---:|
| 000 to 110 | 110 | **10100** |
| 000 to 011 | 011 | **00101** |
| 000 to 101 | 101 | **10001** |

Squaring doubles the displacement of each changed cell. The two cross
terms land together and carry farther. The change in A starts too late
to affect this diagonal. That is why a zero appears between consecutive
digits. No choice of later digits can make these three answers equal.

So the picture is faithful about *how soon* the points become distinct.
The full distance calculation remembers *where* they differ.

## A surprise about triangles

On an ordinary circle you can put three equally spaced marks around the
rim. The three straight lines between the marks form an equilateral
triangle. **On this binary circle no three distinct points have identical
MDN squared distances between all three pairs.** This holds everywhere,
even far beyond the resolution of our picture.

Here is a short argument. Rotate the first point to $(1,0)$. If it was
$(a,b)$, the change $(u,v)\mapsto(au+bv,av-bu)$ does that. Expanding
squares and using $a^2+b^2=1$ shows it preserves squared distances.

For any second point $(C,D)$ on the circle, its squared distance from
$(1,0)$ is $2(1-C)$. A third point at that same squared distance must
have the same C. The only other possible second coordinate is $-D$, since
the squares are equal. These cancellations are valid because this
[binary forward ring](../forward_completion/README.md) has no zero divisors.

The squared distance between $(C,D)$ and $(C,-D)$ is $4D^2=4(1-C^2)$.
If all three squared distances were equal, we would have

$$2(1-C)=4(1-C)(1+C).$$

The points are distinct, so $C\ne1$. Cancelling gives $1=2(1+C)$.
Impossible. Twice any forward binary grid has a zero at the origin.

Every face of our little model is an equilateral triangle. None can be
one under the original grid calculation. That gives a precise limit on
what we can infer from a picture of the digits.

## Further geometry for the curious

There is a direct link between camera resolution and the distance calculation.
Number layers from zero. If two points first differ on layer $r$, then
the first occupied layer of L is exactly $\max(1,2r)$.

* At $r=0$ the two points have different occupied origin coordinates.
  Their dot product has origin zero, so $L=2(1-AC-BD)$ starts on layer 1.
* At $r=1$ they agree at the origin and belong to opposite compass groups.
  Their dot product agrees with $-1$ through layer 1. Hence $1-AC-BD$
  starts on layer 1 and L on layer 2.
* For $r\ge2$ put both points in the group of $(1,0)$ by the same quarter
  turns. Their first difference is in B, since A is forced by the earlier
  layers of B. On layer $2r$ the square of that difference survives.
  Its visible pattern is the changed cells with every displacement doubled.
  This uses the [leading-layer product rule](windows.md#set-up-and-two-uses-of-parity).

Thus even discarding all but the first occupied layer of L recovers the
whole branching structure. If a real ruler is desired, one possible
convention is distance $2^{-r}$ for distinct points and zero for identical
ones. Two points matching a third through some layer also match each other
that far. This gives the strong triangle inequality, called an ultrametric.

No fixed finite number of ordinary Euclidean dimensions can faithfully
draw the entire circle with this ruler. Take one point from each child
of a single dot. Every pair separates on the same layer, so they must all
be equally far apart. The number of children grows without bound. In
ordinary $m$-dimensional space at most $m+1$ points can be equally far
apart. To check this, subtract one point from the others. For common
distance $s>0$ the resulting vectors have squared length $s^2$ and pairwise
dot product $s^2/2$. A linear combination with coefficients $c_i$ has squared
length $s^2(\sum c_i^2+(\sum c_i)^2)/2$, positive unless every coefficient
is zero. So there can be at most $m$ such independent vectors.

The precise ruler was a choice. The growing number of branches and the
impossibility of an equilateral triangle under MDN squared distances
follow from the stated arithmetic.

## What was checked

These are arguments for the binary forward model, with finite checks and
no independent review or priority claim. [shape.py](shape.py) builds points
by the existing continuation rule. It checks all four groups at the first
split, all six edges and all 8,128 pairs of representatives of the 128
four-layer views. For those representatives the remaining free B layers
were set to zero before quarter turns. With the optional native probe, the
six squared chords also agree through eight layers with the C++ products
of the settled coordinate differences. The finite probe does not establish
infinite equality. [Recorded output](shape-checks.txt)

From the project root run

~~~sh
python3 research/binary_circle/shape.py
~~~

For the native comparison, build the probe as in the
[original instructions](README.md#reproduce), then run

~~~sh
python3 research/binary_circle/shape.py build/binary-circle/native
~~~

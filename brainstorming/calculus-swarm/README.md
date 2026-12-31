# A harmonic grid can hide from all three faces

Think of recovering a steady temperature field from every boundary reading. If all the readings are zero, can the interior be different from zero? In this grid experiment the answer depends on **how many layers you can read**.

In the first example the 18 occupied cells on layer 12 are all inside. Every earlier layer is empty. All three faces still agree perfectly with the zero grid. Reveal layer 13 and four face digits give it away. No other nonempty pattern can produce that first failure if the entire grid is genuinely harmonic.

[First calculation and proof](boundary/README.md) · [Sharp delay and number of possibilities](boundary/delay.md) · [Checks and sources](checks.md)

## What is being observed?

One number is a grid with three nonnegative position indices. A mark at (1,2,9) is a digit at XY²Z⁹. Its layer is 1+2+9=12. With a fixed total, the possible triples form a triangle. Its edges are the cells having at least one zero index. Stack the layers and those edges make the three faces. A mark is a binary 1. Distance on the picture is just a way of laying out indices. Revealing another layer increases precision.

Two units at one cell carry to one at each of its three forward neighbours. Each finite sweep retains its whole outgoing boundary. When *comparing* to depth d we see only layers below d. No numerical value is assigned to a step.

## A small check before the 18 digits

Ordinary differentiation in X alone would say the derivative of X+Y+Z is 1 and the derivative of the equivalent pile 2 is 0. So pair each increase in X with a decrease in Z. Write U for this formal derivative, and V for the corresponding Y versus Z operation. The two answers now agree. Two independent directions survive the carry. That is why we use three positional axes for this experiment.

Take the Laplacian that treats all three axes equally, L=U²−UV+V². Try one hidden mark XYZ. The squared pure partial derivatives in the original three positions vanish, and the three negative mixed terms give −X−Y−Z = −2. The mark cannot belong by itself to a harmonic grid. At its first layer no later digit can repair that earlier nonzero result. The 18-digit example belongs to an explicit finite polynomial for which **every** Laplacian term cancels exactly. An example that merely fools a truncated test appears earlier, on layer 5.

## Where i enters

David's suggestion gives exactly the control we need. Store a+ib at each position or keep a whole grid A of a counts and another B of b counts. Separating components commutes with independent carries, and multiplying digit pairs gives precisely (AC−BD, AD+BC) by convolution. This works at every cutoff. A cell with 1+i is perfectly legitimate. The earlier [seven-symbol question](../imaginary-swarm/phases/README.md) imposed a smaller alphabet.

With ordinary i, the two formal directions give the familiar Laplacian U²+V². Equal treatment of all three axes instead forces a mixed term. The complex coefficient for this choice turns through 60 degrees. The same two-channel storage still works, with a different multiplication law. This choice, and the fact that we observe the edges of *digit layers*, distinguish the experiment from a physical heat problem. Exact face data do determine an exact finite harmonic grid uniquely.

## Other findings

* [How many copies buy a conjugate?](partners.md) The familiar potential XY is harmonic in the ordinary perpendicular convention. Its stream function needs halves. Doubling repairs it. Higher degrees require arbitrarily large powers of two. With the symmetric convention the obstruction for a lattice component switches to powers of three.
* [Can an analytic prefix be extended?](windows/README.md) A first derivative can miss a defect. Checking formal shift coefficients of orders 1,2,4,8,… decides exact extension using only the visible window.
* [A derivative on a single ordinary grid](intrinsic/README.md) For the previous additive quarter-turn, the first asymmetric digit layer of the slope gives the exact first failure. The fifth power passes for every input through four layers.
* [Integration of one cell](integration/README.md) A primitive of X⁶Y² needs 126 copies for exact finite arithmetic, but only two copies with compatible forward windows. One copy passes at depth nine and fails at ten.

These are proposed arguments and finite checks. No specialist review or novelty claim. The [reproduction notes](checks.md) separate the code tests from the general arguments.

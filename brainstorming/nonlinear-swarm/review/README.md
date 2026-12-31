# What survives a change of coordinates?

Two copies of a binary grid usually send every occupied cell's pair to
its two neighbours. Keep that carry, and change how two **whole grids**
combine. Add twice their product too. Then two copies of the additive
negative of unity cancel, since the two negative copies and the two
positive copies of its square balance. Now also send one copy of the
product one step along each axis. The same two inputs leave exactly
one digit at XY. Can we change the inputs together to restore cancellation
while keeping a 1 at the origin?

**No.** At layer 2 an adjustment can toggle adjacent pairs of cells.
It cannot remove a lone digit. This obstruction can be postponed to any
even layer. Its position is intrinsic if we respect the specified windows.
If we allow information to move across windows, every positive delay here
gives a group equivalent to ordinary addition.

Arguments below are for this model, awaiting review. No novelty claim.

## Proof in the given windows

Use [ordinary forward settlement](../../../research/forward_completion/README.md)
with zero incoming carries on the two axes, X and Y the two steps,
2 = X + Y, and keep layers 0 through N inclusive. Discard the outgoing rim
only for this observation. The tower consists of mutually compatible windows.
In particular −1 means the signed pile settled separately at each cutoff.

Write H = (XY)^m with m ≥ 1, g = 2 + H and F(A,B) = A + B + gAB.
This is a standard multiplicative construction. Sending A to 1 + gA
turns F into multiplication and is injective in the tower by the
first-layer product rule (multiply the first occupied layers as binary polynomials, whose extreme terms cannot cancel).
One can also check associativity by expansion at each cutoff. The inverse
is −A/(1+gA), where the geometric series terminates within each window
since g starts on layer 1. The identity for F is the zero grid.

For A with origin 1, let r be the first occupied layer of A+1,
infinite for A = −1. The self-combination

    F(A,A) = 2A(A+1) + H A²

starts on layer min(r+1, 2m). Indeed the first term moves the leading
pattern of A+1 to both neighbours, cancelling overlaps in pairs.
It survives at the outermost occupied end and has even weight.
The second term starts with a singleton at (m,m). Even on a tie
the sum has odd weight. For nonzero A with origin 0 and first layer k,
2A starts on k+1 while gA² starts later. This proves the claimed
absence of nonzero self-cancellation in the tower. The witness −1
lasts as long as possible among origin-1 grids.

At N ≥ 1 the origin-0 solutions consist of the arbitrary last layer.
Before N = 2m, the origin-1 solutions are −1 plus an arbitrary last layer.
At and after that cutoff they disappear. For g = 2 alone they persist.
Thus the count falls from 2^(N+2) to 2^(N+1) relative to g = 2.
Distinct delays give inequivalent groups at the first distinguishing
cutoff. This forbids even a nonlinear bijective recoding preserving
the group law and every window. At N = 0 both inputs self-cancel.

## If a recoding can move information between layers

A direct construction clarifies the limit of this distinction.
Use the following ordered list of generators for the delayed law.

* −1 starting on layer 0
* X and Y on layer 1
* one X^n for each n ≥ 2 except n = 2m.

Form all their successive self-combinations, keeping the generators too.
At each layer n the leading patterns of those entries starting there
form a binary basis. This holds on layers 0 and 1 by inspection.
For n ≥ 2, doubling a pattern from n−1 sends each bit to both neighbours.
This map is injective by the end cell, so its n independent outputs
span the even-weight patterns of length n+1. Exactly one odd pattern
completes the basis. It is X^n, except at 2m where the first double
of −1 supplies the central singleton instead.

Consequently every grid has a unique expansion selecting entries by bits.
At each new layer the selected entries starting there add their leading
patterns modulo two, since g has zero origin. Earlier choices have already
fixed the incoming carries. Solve for the bits and advance one layer.
Each window uses finitely many entries. Combining expansions carries
two identical entries to the next double in that generator's sequence
by associativity and commutativity. Hence each generator takes one
independent binary coefficient stream with ordinary binary carrying.

For ordinary grid addition the same argument uses one generator X^n
for each n ≥ 0, including unity. Match generators in their listed orders
and copy the coefficient streams. Each output window in either direction
uses only finitely many input layers. This gives a continuous group
isomorphism with continuous inverse, generally changing the windows.
It need not respect shifts or multiplication. For g = 2 the surviving
element of order two prevents even this recoding.

## Why this is not a one-site carry rule

The uncoloured pile A+B cannot determine the result. Even with settled
binary inputs, (1,X) and (1+X,0) give the same pile and different outputs,
differing by gX, visible on layer 2. Furthermore translating both inputs
by X translates their product by two X steps. A homogeneous rule reacting
only to a translated local collision in otherwise empty space cannot
do this. The definition requires a product of the two separate inputs.
This does not rule out implementations with extra state and routing.

## Independent finite checks

Run `python3 check.py` here. Integer pile settlement for all 32,768 inputs
through layer 4 counted 64 self-cancellations for g = 2, then 32, 32, 64
for m = 1, 2, 3 respectively. For each m from 1 through 7, binary elimination
on the computed leading rows through layer 12 found all 91 pivots.
This tests the construction in finite windows only. No library comparison
or literature review was performed here.

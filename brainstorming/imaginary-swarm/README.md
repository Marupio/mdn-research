# Can one whole grid do the job of i?

Multiplying an ordinary complex number by i twice gives its negative. Try to get that operation on **one existing binary MDN**, leaving the digits, the carries and all finite forward cutoffs alone. How far does a digit have to move?

**One extra positional direction makes an exact additive quarter-turn possible. The turn can stay within one extra layer, but no such turn can stay within a fixed distance of each starting cell.** Here a quarter-turn means an additive operation J with J² = −Id. No distance or Euclidean angle on the space of grids is assumed.

[How the turn works](turn.md) · [Why every turn must reach far](locality/README.md) · [If i goes on the digits](phases/README.md) · [Decimal and more channels](alphabets.md)

## Two turns by hand

X means one step right and Y one step up. A term like XY² is one digit at (1,2). Two units at any cell can be carried to one at each forward neighbour. That gives X+Y = 2. Signed counts are allowed and carries work in reverse too.

Start with **one +1 digit two steps up**, Y². On the first turn it becomes **two +1 digits**, X² and XY². On the second turn apply the same rule separately to them and add.

| Starting cell | Its contribution after one turn |
|---|---|
| Y² | X² + XY² |
| X² | −Y² − X²Y |
| XY² | X²Y |

The two X²Y contributions cancel. Exactly −Y² remains, and another two turns restore Y². This is an equality of whole finite grids. Nothing was thrown away. If you run the first step watching only layers 0 to 2, the extra XY² lies outside the window. It can never affect a later turn inside that window.

**Where did that rule come from?** Ask for X to turn to −Y and Y to X. The carry forces twice the turn of 1 to be X−Y. One copy of X−1 does the job since X+Y = 2. We also ask the same turn to work after shifting one step in both directions. Then XY² turns to X²Y. For Y², carry at Y to write Y² = 2Y−XY. Turning gives 2X−XY(X−1) = X²+XY². [The proof](turn.md) shows these choices work on every digit and preserve every carry.

## Two meanings of imaginary

A minus sign can be distributed to every digit in **either** dimension. Even in one dimension signed digits are possible. In both dimensions negating the number is multiplication by a fixed number, −1. Choosing a sign on just one digit can depend on how the number was written. For example changing only the X digit of X+Y gives Y−X, while the equivalent pile 2 has no X digit to change.

* **Keep the original integer digits.** The turn above is an operation available on whole grids. It cannot be multiplication by any fixed grid. The only candidate would be the turn of 1, namely X−1. Its ordinary square is 1−XY. The two disagree already on X, where the difference between multiplying and turning is 2−XY. The [proof](turn.md) also identifies exactly which factors can be moved through the turn.
* **Give each cell a real and an imaginary count.** This adds i to the arithmetic. It works in one direction too. A single phase per occupied cell fails even for a product of two legal displays. With binary digits 0, ±1, ±i, adding just **two** mixed choices, for instance 1+i and −1+i, suffices for every finite complex grid. [Worked product and proof](phases/README.md). If the digit alphabet must itself rotate without any new carries, all four corners are needed.

## Other boundaries from the swarm

* **[Euclid and right triangles](pythagoras/README.md).** Two parameters still generate every triple with no common nonunit factor, allowing signs and leg exchange. Yet all three grids can look empty through any chosen depth. The first occupied rows of the parameters predict the exact first layer of the triple. Blank at unity has ceased to mean even.
* **[Four ticks of an oscillator](oscillator/README.md).** Feed X, Y, −X, −Y to a recurrence. Starting at (1,0), exactly one XY digit first betrays the missed return. Replacing both Y feedbacks by zero brings every state back exactly after four ticks, while two ticks can still fail to negate it.
* **[Distance along a layer](locality/README.md).** Even if the turn need not respect windows, symmetry or diagonal shifts, for any radius R some axis cell through position 10R has no turned display inside its radius-R square. The proof converts a hypothetical local rule into a differential operator. The constant 10 is an upper bound on where to look. Its optimum is open here.

## Status and reproduction

Proposed proofs, with finite tests and an internal review. No specialist review or priority claim. [Checks, prior work and the disagreements that mattered](review.md). The [initial prediction](prediction.md) was written before receiving scout results. These experiments use finite forward grids throughout. Only the compatibility result in the turn note passes to an infinite tower of forward windows. Nothing here changes the library or its directional division.

# Starting mathematics with a grid as one number

Start with a single unit at the origin. Add it to itself $b$ times. It can now occupy **all** the forward neighbours, one unit in each. Declare these two displays equal. Translate that rule to any cell, allow its reverse, add displays cell by cell, and multiply by combining displacements. These rules already produce a precise arithmetic in every finite dimension. What is surprising is how much structure survives, and which familiar laws require a choice about what “the same direction” means.

One can think of the signed integer digits as counts of positive and negative tokens placed in cells. The construction uses ordinary finite counting to specify its rules. Its foundational claim is about the objects that obey arithmetic and the way ordinary integers can be recognized among them.

The six studies below contain proofs, reproducible prototypes, counterexamples and limitations. The equal one-to-each-neighbour carry extends the existing two-dimensional rule. The project’s fractional words, retained far ends and iterative division are part of the starting context. The forward-window construction adds another meaning of convergence. Historical priority and independent specialist review remain open.

## Milestones

**Status of the six mathematical outcomes:** proved here for the stated models, independently read by Fable, and checked on finite examples by the accompanying prototypes. The native division measurements are finite observations. The proposed use of addresses is a choice of foundation. Historical priority is open. [Independent audit and corrections](FOUNDATIONS_AUDIT.md)

| Question | Outcome | Study |
|---|---|---|
| If all the labels disappear, can arithmetic tell us what the grid was? | With finite backward steps permitted and at least two directions, it recovers the radix and the actual forward steps, up to permutation. Ordinary radix ten and a hundred coincide in one direction and become distinguishable in two. | [Recovering the grid](intrinsic_axes/README.md) |
| How many directions does one number really use? | Under splitting one direction into a block whose steps add to the old step, there is a unique coarsest grouping. Independent nonzero forward factors multiply these minimum counts. A step squared in its own frame uses two directions; independently registered copies use four, then eight for three copies. | [Minimum dimension and products](dimension_arithmetic/README.md) |
| Can numbers of different dimensions share ordinary ring laws? | Give the directions addresses and align them by intersections. A single ring then contains every finite forward dimension, with coherent addition and multiplication. Ordinary integers are exactly the numbers unchanged by moving the address bits. Including reciprocals of every proper event step forces products that cannot be displayed on any one finite native grid. | [One registered arithmetic](common_arithmetic/README.md) |
| Must a finite number have a finite display made of legal digits? | Every finite nonnegative input stabilizes exactly in the range $d\le b$, in the sense that outside that range counterexamples exist. In three-axis binary, 7 stops, 8 repeats a translating front, and 12 starts exponential growth. The complete origin-integer binary classification covers every dimension. | [Legal carrying and the binary thresholds](carry_geometry/README.md) |
| Can a number be rebuilt from lower-dimensional observations? | Forward face readings fit exactly when their pairwise overlaps agree. The hidden part is precisely a whole grid shifted one step along every axis. For a degree-$m$ grid, $k$ layers on every face suffice when $dk>m$, with a counterexample at equality. | [Face reconstruction](face_arithmetic/README.md) |
| What can “division gets better” mean entirely in digits? | In one symmetric forward-window arithmetic, a reciprocal exists exactly when the origin digit is coprime to the radix. An iteration doubles the number of certified layers. Decimal admits two nonzero infinite grids whose product vanishes. Separate experiments checked David’s implemented 2D division using the complete finite remainder. | [Windows, infinite numbers and division](forward_completion/README.md) |

## Three examples worth carrying forward

**Eight without a finite binary display.** In three directions, adding two fours that have finite binary digit displays produces the number eight, which has no finite display even with digits $-1,0,1$. After three more layers its incoming pattern repeats, translated by $(1,1,1)$. It deposits nine permanent digits of 1 on each layer of the cycle. Every finite cutoff with its advancing boundary is still exactly eight. This is an example in which the distinction between a number, a legal digit display and the current state of an addition changes the mathematics.

![Layers three to six of the binary eight](carry_geometry/binary_eight.png)

**A product beyond every finite native frame.** Label four fine directions 00, 01, 10 and 11. One coarse axis selects addresses starting with 0. Another selects those with second bit 0. Each backward step is a single cell in its own coarse frame. Their product exists in the arithmetic that admits both, but cannot be any finite Laurent grid in any one registered frame. A native frame would have to make the two overlapping address sets separate atoms of the same partition. This example explains exactly what is gained by enlarging the notion of number.

**One third with a verifiable edge.** In three-direction decimal the settled first two layers of a forward reciprocal of 3 consist of 7 at the origin and 6 on each neighbouring cell. Multiply this by three. Subtract the result from unity and carry: the entire discrepancy sits on layer two, with coefficients $-2$ at the three pure squares and $-4$ at the three mixed positions. Later refinements preserve all four digits already settled. The native two-dimensional fraxis division has a different update and was checked separately.

## Which parts belong to the foundation?

The finite carry, equality, integer embedding and fixed-frame arithmetic are the starting axioms and their immediate consequences. Recovering the radix, the supercritical digit obstruction, and the failure of finite native grids to close under independently placed backward steps are theorems for specified models.

The registration of axes is a proposed choice with a measurable consequence. Keeping the same registered operand makes $F-F=0$. Giving its two occurrences independently placed axes can turn the same written difference into two different numbers and a nonzero result. Using addresses makes reuse explicit. Different physical or geometric meanings of alignment can still be explored.

Infinite numbers require a choice of observations that define agreement at a cutoff. Forward total-degree windows give a complete multiplication and a reciprocal criterion, including for a binary eight that never stops firing. Fraxis limits retain other boundaries. Proving a map between the two constructions would require specifying the preserved information. For the earlier definitions, see the [manuscript guide](manuscript/README.md) and [fractional-word completion](decimal_infinite/FORMAL_PROOFS.md).

Classical algebra explains much of the structure: units in localizations, polynomial rings, adic completions and the Chinese remainder theorem. Directed chip-firing provides a close comparison for legal carries; the recent two-dimensional binary origin study treats exactly the conservative plane and power-of-two inputs. The higher-dimensional results here have their own proofs. [Inagaki, Khovanova and Luo](https://arxiv.org/abs/2601.09125) · [Bond and Levine](https://arxiv.org/abs/1309.3445) · [Tevelev](https://arxiv.org/abs/math/0412329)

## Questions opened by the results

1. In the registered arithmetic, which mixtures of shared and independently placed directions give each possible product dimension? The fully aligned example and the complete independent-product theorem are endpoints.
2. For a base other than binary and more directions than the base, what is the first integer whose display never terminates, and is its frontier translating or growing? For decimal, eleven directions is the first place this can happen. The proof gives a sufficient upper bound for a growing seed, rather than the first seed.
3. How much of the event structure of the enlarged registered ring can be reconstructed from its unmarked arithmetic? The fixed-frame theorem and the group of address relabellings give two different starting points for that question.
4. What quotient digits does David’s actual directional iteration certify as its remainder moves, and for which divisors? All 18 tested finite identities held. A column-selector correction made all nine tested Y quotient/remainder pairs exact transposes of X. The row-based measure still decreased on X and increased on Y for $1/3$ at 1, 2 and 4 iterations. The all-layer reciprocal theorem currently applies to the separate forward-window iteration.

Each study gives commands and dependencies. The C++ backend remains two-dimensional. The new higher-dimensional prototypes run with Python and exact integer or symbolic arithmetic. The automatic library division wrapper now stops after an exact result or once successive batches cease to improve the reported remainder measure. The wrapper and the first directional reciprocal step have native regressions. The Qt project was rebuilt and its headless project smoke test passed. Automatic $1/10$ on X exceeded a five-second cutoff. Full convergence remains open.

# How small can a useful carry be?

[The checkerboard](README.md) · [Try it](checkerboard.html) · [Search results](packets.txt) · [Checks](checks.md)

Seven counters turn out to be a sweet spot. Send two right, two up, one two steps right, one two steps up, and the last one to the middle of diagonal four. This is the smallest group that passes both heat tests while using only the first four diagonals.

Why those counts? The first four land one step from the middle on layer 1, contributing zero to the width score. The next two each score $2^2-2=2$. The last contributes $0^2-4=-4$. The width balances. For the second score, the same three groups contribute $4(-2)+2(-20)+48=0$. Reflection keeps the move balanced at every starting cell.

Increasing the group to eight makes the shortest possible jump **longer**. It takes five diagonals and forces the checkerboard. That extra counter really matters.

## The complete table for two heat measurements

Each row consumes the indicated number of counters at one cell. Spend them all on forward destinations, no fractions, no negative counts. The reach is the farthest destination layer relative to the starting cell. Cells may repeat. Passing both tests means preserving the second and fourth heat scores at **every** translated cell. Reflection exchanges right and up.

| Counters | Smallest reach | If reflection symmetry is required |
|---:|---:|---:|
| 1 to 3 | impossible | impossible |
| 4 | 28 | 28 |
| 5 | 9 | 12 |
| 6 | 7 | 10 |
| 7 | 4 | 4 |
| 8 | 5 | 5 |
| 9 | 5 | 8 |
| 10 | 4 | 4 |
| 11 | 5 | 6 |
| Every size from 12 on | 4 | 4 |

The table combines proof arguments and finite enumeration. The result concerns the two heat scores. Adding another measurement can change the answer. It does not decide which rule is fastest to normalize on a particular input. [Compare actual carry counts](costs.txt). There, “last” is the last occupied layer, “nonzero” counts occupied cells, “group_moves” counts every group individually, and “firing_cells” counts the cells that sent at least one group.

## The familiar decimal case

There are just two reflection-symmetric shortest choices at base ten. In each, the first ten counters at one cell go here.

| Destination | Rule A | Rule B |
|---|---:|---:|
| Right and up neighbours, each | 0 | 2 |
| Two steps right and two steps up, each | 3 | 0 |
| Middle of layer 2 | 2 | 0 |
| All four cells on layer 3, each | 0 | 1 |
| Middle of layer 4 | 2 | 2 |

Both preserve the two heat measurements. Neither permits an exact conversion to the original base-ten MDN at every corresponding cutoff. [The first-layer test](arithmetic.md#a-general-test-using-just-the-first-two-cells) explains why. By contrast, the seven- and eight-counter designs do permit such conversions at their respective bases.

[What if we require one counter at each immediate neighbour?](extension.md#a-decimal-example) That extra condition gives a different decimal design.

## The proofs and searches

Write $n=i+j$, $d=i-j$ for the coordinates of a shift. Define $H_0=1$, $H_1=d$, $H_{j+1}=dH_j-jnH_{j-1}$. A stencil of unit destinations passes through degree $m$ when the sums of $H_1,\ldots,H_m$ vanish. These are exactly the translation conditions for preserving $H_m$ at all starting cells, by expanding the translated polynomial and comparing successive powers of the starting displacement. For even $m$ and a symmetric row the odd conditions hold automatically. [Derivation](accuracy.md#why-it-works).

* [The total layer advance is divisible by 12](budget.md). This justifies the divisibility filter used in the independent search.
* The [four-counter proof](../four.md) excludes fewer than four, also without symmetry.
* Through layer 3, every cell has $7H_2+H_4\le-2$. For $(n,|d|)=(1,1),(2,0),(2,2),(3,1),(3,3)$ the values are $-2,-2,-6,-4,-12$. No nonempty nonnegative combination can sum to zero. This is why no number of counters can beat reach four.
* [The finite search](packets.py) joins two sorted half-lists by opposite score totals. For a fixed packet size it searches **all** multisets through the claimed minimum, so a shorter solution would also be found. The symmetric searches use reflected pairs and distinct accounting for central cells. A second enumeration uses absolute displacements with even multiplicity away from the centre. [Results](packets.txt).
* The unrestricted checkerboard calculation was also run [without pruning](audit_eight.cpp). The first five diagonals have $2+3+4+5+6=20$ available cells. Choosing eight with repetition gives $\binom{27}{8}=2,220,075$. Exactly one passes. For eight counters, the correct cells are all those with odd $i+j$ in $0\le i,j\le3$. Explicitly the new carry is $8=(X+Y)(1+X^2)(1+Y^2)$. The two signs of $d$ cancel the odd tests, and one can sum the even tests across the three occupied layers. For $H_2$ the contributions are $0,8,-8$. For $H_4$ they are $-4,-88,92$.
* The [seed list](packets.txt) exhibits symmetric solutions for 12 through 18 at reach four. Adjoin a seven-counter solution to increase a size by seven without changing the reach. The sums of scores add. This covers every larger integer.
* Symmetry is a real restriction. The shorter five- and six-counter solutions fail the fifth test. Imposing the fifth test as well, even without symmetry, gives the same minima as reflection for those two sizes. [All such rows](front.txt).

## One more heat measurement

Now insist on preservation through degree six. The following **24-counter** rule is the unique smallest packet at the minimum reach. It is symmetric, so it also passes the seventh test.

| Diagonal | Where the counters go |
|---:|---|
| 1 | One at each end |
| 3 | One at each of the four cells |
| 5 | One at each end |
| 6 | Four in the middle and six at each immediately adjacent cell |

A single-layer design spending $2^k$ at layer $k$ required 45 layers. Those rules are much more restricted. Here, no rule of any size can fit in five layers, since $966H_2+168H_4+5H_6\le-256$ at every such site. On layer six a cell at $|d|=2$ breaks that obstruction.

For the minimum packet size at reach six, [six.py](six.py) forgets left versus right first. Keep only the three even scores per destination. At each step the remaining score target must lie in the number of remaining slots times the convex hull of the remaining score vectors and zero. A supporting-plane inequality is found by taking three vertices, then checking that every vertex is on the same side. This only excludes impossible continuations. The last three columns are independent, so solve them exactly. Restore all sign choices and require degrees 1, 3 and 5 as well.

[The independent count](audit_six.py) uses the negative of the same separating combination divided by four as an integer price. Only $(6,2)$ in absolute coordinates has negative price. Choose its count, spend the resulting budget on the more expensive cells, and solve for the three price-64 cells using the remaining number and the $H_2,H_4$ equations. This gives exactly 14 unsigned possibilities through size 24, one of size 12, three of size 23, ten of size 24. Testing signs leaves only the row above. [Both outputs](six.txt). This does not exclude smaller packets if we allow farther landings.

## Beyond six

When packet size can be arbitrarily large, the minimum possible reach is certified by the same kind of linear inequality. The upper certificate is one explicit positive integer combination, with omitted cells carrying zero. The lower certificate is a polynomial combination of the tested scores that is strictly negative on every permitted destination at the preceding reach. Reflection loses nothing for this question, since adding a reflected copy only doubles the unrestricted packet size.

| Through degree | 2 | 4 | 6 | 8 | 10 | 12 | 14 | 16 | 18 | 20 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Minimum reach | 1 | 4 | 6 | 9 | 12 | 14 | 18 | 21 | 24 | 27 |

[Certificates](reach.json) · [Independent integer verification](certificates.py). The listed witness sizes in the certificate file come from a feasibility solver. They need not be efficient. A separate [sparse search](circuits.py) found a packet of 100,352 at reach nine through degree eight. Each sign receives 2,268 at $(n,|d|)=(1,1)$, then 26,271, 10,864, 10,098 and 675 at absolute displacements 1, 3, 5 and 9 on layer 9. The optimal size at reach nine remains open here. I stopped the more expensive size search. The [minimum reach](reach.json) is already certified.

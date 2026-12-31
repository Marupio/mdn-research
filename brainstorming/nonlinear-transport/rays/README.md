# A collision leaves two digits behind

Two beams cross. The larger comes through at full strength. The smaller
loses two copies. Look one step beyond the crossing on **each** beam to
find the two missing copies as stationary binary digits.

This is a proposed transport law. A beam is an even number of copies
advancing along one grid direction, and strength counts those copies.
Take a grid with cells (i,j), where an X step increases i and a Y step
increases j. Fire six X copies from (0,2) and four Y copies from (2,0).
Both travel straight until they meet at (2,2).

| Cell | X and Y arriving | X and Y leaving | Digit kept |
|---|---|---|---|
| (2,2) | 6, 4 | 7, 3 | 0 |
| (3,2) | 7, 0 | 6, 0 | 1 |
| (2,3) | 0, 3 | 0, 2 | 1 |

At the meeting, the first copy from each direction waits. The other five X
and three Y advance straight. When the cell knows all arrivals are in,
both waiting copies follow the majority, X. Each of the next two cells
gets an odd count from one direction, so keeps a digit and passes the
remaining even count straight. Either beam alone would leave no digits.

## The whole machine

Use a finite triangle i,j ≥ 0, i+j ≤ D. Prescribe finite nonnegative
labelled injections, all other incoming counts zero. Each outgoing edge
labels the arriving copy at its destination. Count every edge separately,
including those leaving D, with no return. The front can be read layer by
layer once each layer closes. Layers give a propagation order, with no
physical speed assumed.

While live, hold the first arrival per direction and pass all subsequent
arrivals straight. Close a cell after its own injections and both parent
streams are complete.

* With a single occupied direction keep the parity digit and send any
  remaining held copy straight. Empty cells do nothing.
* With both occupied, compare their total arrivals. If tied send one each
  way. Otherwise keep the parity digit and send the remaining reserve
  toward the larger input.

Every unit either stays as a digit or crosses an edge. Live cells can hold
two units and send single units. Only closure promises a binary residue.
This rule needs an end-of-stream signal and cannot be restarted from its
closed digits. It differs from the [earlier waiting rule](../../nonlinear-swarm/packets/README.md)
in letting a later majority control the fate of a mixed pair.

## Predictions and proofs here, unreviewed

At a mixed site with a > b > 0 arrivals and r the parity of a+b, outgoing
counts are (a+1−r, b−1). Reverse the directions when b > a. A tie gives
(a,b). The counts follow by adding the reserve decision to live outputs
(max(a−1,0), max(b−1,0)). This also proves order independence of the
completed edge counts by induction on i+j. The rule is nonlinear even
under repeated identical input. Doubling (6,4) gives (13,7) out, while
doubling its output gives (14,6).

**Sharp storage.** If either direction could receive arbitrarily many more
copies before closure, enlarge Y alone until it strictly wins. X output
then equals max(a−1,0). Thus no irrevocable online implementation can
already have sent more X copies. Reverse the argument for Y. These bounds
are both attained simultaneously by the live rule. Every mixed state
therefore requires two stored units. This counts copies, excluding control
memory, and assumes no extra information about future deliveries.

**Several crossings.** Start X beams on the left edge at positive row
indices and Y beams on the bottom edge at positive column indices. They
may start on different layers. Leave at least one blank row between X
beams and one blank column between Y beams. Take D at least the last
row index plus the last column index plus one. Suppose all strengths are
even and every X beam strictly exceeds every Y beam.

For m X beams, each Y beam of strength 2b makes exactly min(b,m)
crossings with nonzero input in both directions, at the first such rows
in increasing order. It exits with 2 max(b−m,0) copies. All X beams exit
unchanged. The only digits are the two shown above translated to each
active crossing.

Indeed each such crossing sends two odd streams to two sites that are
off the perpendicular beams, by the spacing assumption. Those sites
immediately recover the even streams of sizes a and b'−2 from arriving
crossing strengths a and b'. No path branches off the occupied rows or
columns. Induction through the crossings now gives the formula. In
particular b encounters can stop a beam of 2b copies although each
encounter redirects just one copy. Scaling the inputs alone with fixed
geometry makes this relative effect vanish.

**Failure with adjacent rows.** Put six X copies on each of rows 1 and 2
and four Y copies on column 1. The second crossing sees (6,3), keeps
one digit and emits (6,2). Two Y copies survive where the spaced formula
predicts zero.

## Strongest objections

The two-unit buffer hides an unbounded comparison counter. After k X
arrivals, adding k Y must make a tie, whereas starting with more X makes
a strict win and changes the Y reserve decision. Distinguishing arbitrary
positive k therefore needs infinitely many control states for this live
rule. A finite alternative compares counts capped at C, tracking both
parities separately. On a capped tie split the reserve for even totals,
or keep one digit and send one toward the odd input for odd totals.
This retains the train formula when all Y strengths are below C and X
strengths exceed them. Two very strong beams can now appear tied.

More fundamentally this changes the carry. Two X copies alone advance
together, whereas an ordinary pair sends one each way. Two Y copies at
the very same site go the other way. Even after one further layer of
settlement the ordinary split has left two visible digits and the pure
decorated beam has left none. This is conservative dynamics on directed
copies with binary deposits. It does **not** define arithmetic on ordinary
MDN equivalence classes. The interaction is designed into the router.
The binary-specific step is how redirecting one copy strands two digits.
No physical model or priority claim is intended.

## Exact finite checks

[Prediction before simulation](prediction.md) · [Code](check.py)

Run `python3 -B brainstorming/nonlinear-transport/rays/check.py` from
the repository root. The event simulator delivers individual copies in
random order and compares every site with the separate count formula.
The hand example, 1,024 prefix witnesses for storage, 200 paired delivery
schedules, 120 spaced trains each with exact and capped comparisons, and
the adjacent-row counterexample passed. Train checks compare the entire
digit set and every nonzero exit with the direct prediction. Ordinary MDN
code has no such directional reserve.

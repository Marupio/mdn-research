# When can a collision pay a bonus?

**A carry can trigger a bonus in one grouping and miss it in another.**
There is an exact test for avoiding that failure if we inspect the two input
digit grids once and then carry as usual. A diagonal bonus everywhere fails.
A diagonal bonus at the starting corner alone works.

## Three tiny inputs

Each input is a whole finite binary grid in the forward quadrant, with no
incoming carries at the lower edges. Write 1 for a single occupied cell
at the corner, X for its right neighbour, Y for its upper neighbour and
XY for the cell one step in both directions. Letters denote shifts only.
An ordinary pair sends one unit right and one up.

Try this change. Wherever both settled inputs have a 1, also put one unit
diagonally ahead. Then settle the combined pile by ordinary binary carries.
Call this operation ⋆. No bonus is paid on a new pair during settlement.

Combine the grids 1, 1 and X. First combine the two corner digits.
They give X + Y + XY. Now the third input X meets a digit at X, so the
second operation pays a bonus at X²Y. If we first combine 1 and X,
we get two separate digits. The remaining 1 sees only the corner collision.

| After both operations | (1 ⋆ 1) ⋆ X | 1 ⋆ (1 ⋆ X) |
|---|---|---|
| Before final ordinary settlement, with the corner pair already carried | 2X + Y + XY + X²Y | 2X + Y + XY |
| Settled through layer 2 | Y + X² | Y + X² |
| Unprocessed units beyond layer 2 | 2X²Y + XY² | X²Y + XY² |
| Complete settled grid | Y + X² + XY² + X³Y + X²Y² | Y + X² + XY² + X²Y |

Layer means the sum of the two cell indices. The outgoing units include
both bonuses beyond the cutoff and carries crossing it. Looking through
layer 2 alone gives a false pass. Layer 3 distinguishes the results.
In particular this failure survives full ordinary settlement.

## The exact test

**Proof here, unreviewed.** Give each site u a fixed packet Pᵤ, possibly
empty, made of finitely many nonnegative units strictly farther ahead in
its forward cone. Sites with a nonempty packet are called active.
Starting from settled inputs, add both grids and one packet per shared
occupied site, then settle ordinarily. This is always commutative and has
the empty grid as identity. For associativity, test the following.

> At each site u, combine two copies of the single digit there.
> Every occupied site in the settled result must be inactive.

Here equality means the same entire settled grid. Finite positive piles
settle finitely. Sweep layer by layer. Beyond the
last input layer the total number of incoming units never increases. If
it stays positive and constant, every occupied count must be even at
every subsequent layer. At the least occupied x index only the upward
branch contributes to that same index on the next layer, halving its
positive count repeatedly. This cannot continue. Thus the count
eventually drops to zero. Forward sweeping fixes every digit uniquely.

**Why necessary.** Write eᵤ for a lone unit, Dᵤ for the test result.
The corner of the local pile, u, is empty in Dᵤ. Take any occupied v of
Dᵤ. In (eᵤ ⋆ eᵤ) ⋆ eᵥ the final ordinary sum is Dᵤ + eᵥ + Pᵥ.
In eᵤ ⋆ (eᵤ ⋆ eᵥ) it is Dᵤ + eᵥ. The first operation inside the latter
brackets has disjoint support and does nothing extra. The two sums
differ if Pᵥ is nonempty. Indeed a positive finite packet settles to
a nonempty grid since each carry preserves the total count of units.
Adding it changes a digit in its first occupied layer, with all earlier
carries unchanged. This uses ordinary equality even for the final test.

**Why sufficient.** At an inactive site the test result consists of the
two ordinary neighbours, so the test makes the inactive region closed
under both forward shifts. In combining any two grids, replace each
coincident pair plus its packet by Dᵤ. All these replacements lie in
the inactive region. Any further carries stay there. Thus each active
digit is just the parity of its two input digits. In either grouping of
three grids, the number of packets issued at each active site is the
integer part of half the number of original 1s there. Ordinary addition
of the original grids and that identical packet list gives the same
settled result. This parity argument is elementary. The particular
two-direction fact is that inactivity propagates right **and** up.

## Consequences and limits

* If packets start at least two layers ahead, neither first neighbour
  can be cancelled. Every noncorner site has a predecessor, so only the
  corner can be active. A translation-invariant nonempty packet of any
  positive forward range fails since every test result is nonempty.
* Allow first-neighbour bonuses and multiple active sites are possible.
  Let only the corner and X be active. The corner emits an extra X,
  giving D₁ = Y + X² + XY. At X emit a bonus at XY, giving
  Dₓ = X² + X²Y + XY². Both tests pass. More generally the test allows
  any finite region of active sites closed under taking predecessors
  if packets can reach far enough. At each such site start with the two neighbours,
  add one unit to each occupied active digit encountered in a forward
  sweep and carry the pair. Record those added units as its fixed
  packet. If both neighbours are inactive, use a single diagonal bonus
  there to keep the source active. All resulting digits are inactive.
* The main limitation is the single inspection of settled inputs.
  Paying a bonus on **every** pair during the sweep would restore
  grouping independence by changing the local pair rule. In that
  arithmetic two corner units give X + Y + XY, while the ordinarily
  equivalent pile X + Y stays X + Y. It does not respect ordinary
  equivalence of raw piles. Here we explicitly settle each operand
  before inspecting it. Signed packets, auxiliary state and interactions
  between noncoincident cells are outside this test.
* A finite observation through layer N compares digits there only.
  Carries and packets move strictly forward, so restricting a full
  associative law to that observation is consistent. A pass at one
  cutoff need not extend. No infinite input or numerical shift value
  is used.

## Checks

[check.py](check.py) fires individual pairs. For the hand example it saves
and resumes both boundary piles. It also compared all four ordinary
settlements with the existing [C++ adapter](../../carry-operators/native.cpp)
using the local library build. Packet choice is in Python.

For a separate finite test, allow the corner to emit any subset of X, Y,
XY, and each first neighbour any subset of its own two neighbours.
Other sites are inactive. That gives 8 × 4 × 4 = 128 laws. The prediction
is **50** associative. At each first neighbour there is one choice if
the corner omits it and four if the corner emits it, because that extra
unit clears its digit. The optional corner diagonal doubles the count,
giving 2 × (1 + 4)². All possible active sites are visible here, so
the proof also classifies these laws on the full quadrant.

**Finite computation.** All ordered triples of the 64 grids through layer
2 for all 128 laws gave 33,554,432 comparisons. Exactly 50 laws passed,
and every classification matched the test. The C++ adapter checks the
hand example only. Run from the repository root, omitting the last
argument to skip the native comparison.

~~~sh
python3 brainstorming/nonlinear-swarm/interaction/check.py build/nonlinear-swarm/native
~~~

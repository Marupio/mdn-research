# The sixth reading

[Try the two sources and uncover the last slope](walk.html) · [Decode the two sources](recovery.md) · [General proof](uniqueness/README.md) · [Independent review](review/README.md)

Imagine a steady temperature problem. Measuring temperature on the walls leaves room for different interior heat sources. Suppose we can also measure how fast the temperature changes as we move inward. How much freedom is left?

In this MDN version **two occupied source addresses can be identified, and every wall slope matters**. Keep all three field readings and drop any one slope, and two different two-address sources can agree on everything left. Allow three addresses and even all six readings can fail.

The positive result is a proposed computer-assisted proof, checked internally. The failures have short explicit witnesses. This is an identifiability statement for a specified formal operator and exact finite grids. No physical interpretation of a cell location or heat law is required.

## Six whole grids to read

The field F is one finite signed integer grid. Write X²Y²Z for the position two steps along X, two along Y and one along Z. Multiplying by a letter moves a mark one step. Two copies at a position can be exchanged for one on each forward neighbour. Write this reversible carry as X+Y+Z=2. All exponents are nonnegative.

* **Field reading on XY.** Keep the slice with zero Z steps. It is itself a grid with the two-direction carry X+Y=2.
* **Slope reading on XY.** Before taking the slice, form the first derivative combination $2\partial_Z-\partial_X-\partial_Y$. Each derivative removes one occurrence of its letter in all possible ways. The combination kills the carry relation. Repeat on XZ and YZ.
* **Source Q.** Add the three mixed second derivatives of F and subtract the three pure second derivatives. This is the negative symmetric Laplacian of the [previous round](../source-swarm/flux/README.md). Q is a second whole grid. We promise a display using at most two positions with positive integer counts **before carrying**. The field may be signed. Every source under comparison has to come from some finite integer field.

Equality means exact equality by finite signed carries including all outgoing terms. Only the window demonstration below truncates any reading. No shift is assigned a scalar value.

## Build the failure before trying to prove the theorem

Work backwards. What difference between two fields would force five readings to agree? Try just one occupied position in the difference,

$$ F_A-F_B=6X^2Y^2Z. $$

All three slices are blank. Removing one letter always leaves at least one X and one Y. Thus the slopes on YZ and XZ also vanish. On XY, removing Z works and carries weight two. The slope difference is $12X^2Y^2$. That is a genuine difference.

Now ask which sources would produce it. The three mixed derivatives contribute $24XYZ+12XY(X+Y)$. The pure terms subtract $12(X^2+Y^2)Z$. Here the carry does something useful. Gather one of the two XYZ contributions into the bracket,

$$
12XY(2Z+X+Y)=12XY(Z+2).
$$

So a single field pile has given exactly the split we wanted.

| | First source pile | Second source pile |
|---|---|---|
| A | 24 copies at XY | 12 at XYZ |
| B | 12 copies at X²Z | 12 at Y²Z |

Look at the XY slice of the **sources**. A leaves 24XY, B leaves nothing. Their **fields** agree there. These are different experiments.

A difference alone would leave a loophole. Can we really make both sources separately with integer fields? Yes. Put $q=XY+YZ+ZX$ and $r=XYZ$. Take

$$ F_A=6X^2Y^2-X^4-Y^4+qr,\qquad F_B=F_A-6X^2Y^2Z. $$

The first three terms of $F_A$ produce $24XY$ because the two pure terms cancel the unwanted squares. The last gives $12XYZ$. Cyclically exchanging the letters puts the distinguishing slope on whichever face we omit.

**Try a finite display.** Start at layer 6 in the [walkthrough](walk.html). The 12 copies at (2,2) carry to 6 and 6, then 3,6,3. That leaves a 1 at (4,2) and (2,4). Double both sources. The two visible marks disappear. Increase the cutoff by one to find the first difference again. At scale $2^k$ the first difference is on layer $6+k$. For the first $2+k$ carry rounds all piles are even. On the next row both outer counts are 3 by the two unique outer paths. Each window starts with zero incoming carries and retains the outgoing row. This disproves a **fixed absolute cutoff** on that slope even with the other five readings exact. The source counts grow in this example.

## Why adding that slope changes the problem

Compare two proposed sources by subtracting, collecting equal addresses and dropping zeros. With at most two piles on each side there are at most four remaining addresses. If the six readings agree, the difference field must contain two of every letter as a factor. For example, zero XY slice first forces a factor Z, and zero slope then forces another Z. Eliminate one letter by a reverse carry to work in a two-variable integer polynomial ring. The three distinct linear factors can be combined.

Look where the Y and Z faces meet. Count only Y and Z steps. A pile at $X^iY^jZ^k$ can first contribute at order $j+k$, since reverse carrying replaces X by $2-Y-Z$. Take a tiny field term $Y^2Z^2$ in these two coordinates. Its source row is

$$-2Z^2+4YZ-2Y^2.$$

Multiply each coefficient by the factorials of its two exponents. The row becomes $(-4,4,-4)$. The same three-number shape appears shifted and rescaled wherever a field term contains at least two of both letters. Factorials absorb the counts of ways to remove letters.

So give the first two slots arrows pointing one sixth of a turn apart. For each new slot take the last arrow minus the preceding one. The directions repeat every six steps. Every shifted copy of that three-number shape sums to zero when weighted by the arrows. An isolated first arrival cannot do this. And if just two piles tie, the next row generally exposes them. The [short argument including the exception](review/README.md) forces **at least three of the four addresses within one step of first arrival at each corner**.

This is the bridge from arbitrary exponents to a finite calculation. Subtract the minimum in each of the three distance columns. Each column has the sorted shape $(0,0,0,H)$ or $(0,0,1,H)$. Only one gap per column can be large. Increasing it by 12 changes relative exponents by sixes, preserving the arrow directions. The proof keeps 0, 1 and 2 exact, records larger gaps modulo 12, and treats their possible further growth separately when testing inequalities. Simply cutting the search off at 14 would be invalid.

The [general proof](uniqueness/README.md) uses those corner rows plus three linear readings from the earlier [Green identity](../source-swarm/flux/README.md). Only one arrangement survives its enumeration. In that arrangement three consecutive arrows cancel at first arrival, but the very next row weights them unequally and breaks the cancellation. This also rules out two distinct sparse displays related by a carry under these bounds. The [separate decoder](recovery.md) recovers the addresses and counts from the wall records without a supplied layer bound. Its proof came after the review.

## What the instrument knows

The arrows can actually be computed from the walls. After eliminating X let $f_i$ be the coefficient of $Y^iZ^{d+2-i}$ in the field times $i!(d+2-i)!$. The factorial-weighted source coefficient at slot j of degree d is $-f_{j+2}+f_{j+1}-f_j$. Write the arrow at slot j as $t^j$ with $t^2=t-1$. This is shorthand for two integer coordinates. Summing over the row leaves just

$$
-f_0+(1-t)f_1+(t^d-t^{d-1})f_{d+1}-t^df_{d+2}.
$$

Even at d=0 the two middle contributions combine correctly. Only the two ends and their immediate neighbours matter. Each end comes from a face. In the two-letter representation the Y normal is $2\partial_Y-\partial_Z$. Thus its slope and the derivative of the known Y face recover the adjacent coefficient. Likewise for Z. [Direct comparison](instrument.py) checked all 321 monomials with both exponents below 18 and total degree at least two.

## Other outcomes and limits

* [My prediction](prediction.md) was wrong. I tried $(XYZ)^2(X-Y)$, hoping the exchange symmetry would pair two piles against two. Direct differentiation gives four against four before further carrying. The successful construction dropped a single factor from the field and with it one slope constraint.
* [The search scout](search/README.md) found 165 ordinary carries and 22 other dependencies among the 220 candidate addresses through layer 9. All 22 split one against three. The scout's separate proof on one common layer explains 20 of them by a classical cubic factorization after reversing factorial-weighted indices. The other two span multiple layers. At the smallest example the integer fields $2qr$ and $2qr-3r^2$ give $24r$ and $6(X^2Y^2+Y^2Z^2+Z^2X^2)$ with all six readings identical.
* [The uniqueness scout](uniqueness/README.md) found the arbitrary-layer reduction. [A fresh reviewer](review/README.md) supplied the shorter exception argument, re-enumerated with fixed signs and caught a one-step offset in the last case, now corrected. I independently derived the first two corner constraints and checked the reduction with [affine coefficient vectors](audit.py). It tests 22,887 signed four-row representatives plus three three-row cases. My checker also uses the scout's second-order inequalities. From the displayed formula for h, $2(h-i)>e-2-e/3$ since $d\ge3$. Thus $h\ge i$ even for e=1,2 by integrality. Its triangle test uses three distinct leading directions with a common positive omitted exponent. The only real relation between them fixes the three weights up to scale. The next row would require multiplying by three distinct lateral exponents to preserve this relation, which is impossible.
* Three agents, small local CPU checks and one browser walkthrough. About thirteen minutes of wall time. Agent billing and token totals unavailable. No external priority or specialist review. The factorial recurrence, polynomial identities and Green's identity are classical tools. The thresholds concern this carry, operator, observation set and source promise.
* **Next question.** How much of each slope is needed? The [decoder](recovery.md) uses the first two orders in a favourable corner to propose a pile, but verifies guesses against complete records. Can a bounded number of adaptively chosen exact coefficients certify the answer? A separate question is whether all three field readings are indispensable when all three slopes are known.

## Reproduce from the repository root

Python 3 with SymPy and assertions enabled. The three enumerations use only the standard library. The labelled review outputs are four versions of one pattern. The main audit folds its last rejection into the code.

~~~sh
dir=brainstorming/two-swarm
python3 -B "$dir/check.py"
python3 -B "$dir/instrument.py"
python3 -B "$dir/recover.py"
python3 -B "$dir/uniqueness/check.py"
python3 -B "$dir/review/recheck.py"
python3 -B "$dir/audit.py"
python3 -B "$dir/search/scout.py" 4 9
~~~

The native library covers the two-direction slope calculation. The three-direction checks use exact Python arithmetic. With the existing local library build,

~~~sh
mkdir -p build/two-swarm
c++ -std=c++17 -O2 -Ilibrary/include brainstorming/two-swarm/native.cpp \
  -Lbuild/qt-foundations/lib -Wl,-rpath,"$PWD/build/qt-foundations/lib" \
  -lmdn -o build/two-swarm/native
build/two-swarm/native
~~~

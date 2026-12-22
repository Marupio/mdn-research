# Independent review of the two-heater test

**Internal mathematical and code review.** I found no remaining obstruction to
the [proposed uniqueness proof](../uniqueness/README.md) for finite grids
with the specified exact face and normal readings. I flagged one count in
the last step, corrected below. This review shares the proof's main
strategy and is not external refereeing.

One source row means one occupied address after subtracting the two lists
and combining equal addresses. Its distance from the Y and Z faces'
intersection is the sum of its Y and Z exponents. For instance, XYZ and
X²Y² both have distance two. Eliminating X by a reverse carry gives
2YZ−Y²Z−YZ² for the first row. Thus its first two contributions have
degrees two and three. The test uses the two coefficients of the formal
weight in the basis 1,t at each degree, with t²=t−1.

## A separate argument for three rows near each minimum

I derived this argument before seeing the proposed proof. Suppose just
two rows lie within one of the minimum distance. Both must tie at the
minimum to cancel. Call their exponents (i,j,k) and (i',j',k'). Their
leading weights must be opposites, forcing j−j' divisible by three. The
next degree gives

    i(j+1) = i'(j'+1),     i(k+1) = i'(k'+1).

Adding proves i=i'. For distinct rows this forces i=i'=0. These rows
then have no further terms at this corner. Any remaining rows have to
cancel separately here. A singleton cannot do so, and another pair must
again have zero X exponents by the same argument.

Each pair now has two different Z exponents at least three apart. At
the corner measured by X plus Z, the minimum Z must be tied, impossible
with only one pair. With two pairs it occurs once in each pair. Both
other rows are at least three higher. Applying the same argument again
forces both tied rows to have zero Y exponents, so they are identical.
This contradiction covers all support sizes through four. For three
rows, parity and at most one 1 per column leave only three distinct unit
vectors, and their minimum ties fail the multiple-of-three test.

## Audit of the remaining filters

* The linear moments weight each unsigned row by its count times the
  positive cell reading divided by total degree plus three. In each
  nonconstant column the side with smaller or equal total weight must
  contain a nonzero gap. A constant column imposes no such condition.
* With the proof's notation, the change B minus A in the constant
  coefficient of the second-order bracket including i(i−1) is
  −e(N+1)[2iJ+(e−1)N]. The t coefficient changes by
  e(2i+e−1)N(N+1)−iK(e+d). These recover the displayed equations.
  In particular 2NhD = 2iJ+(e−1)NK+JiK(1+d/e)/(N+1) > 0.
* Adding 12 to one gap changes the exponent in that column by −6
  and the other two by +6, up to translation. This verifies the signs
  in the growth tests. A gap greater than two is unique in its column,
  so residue reduction preserves strict ordering within each column.
* In the last survivor, the first three rows have relative X exponent
  1 and the fourth has −H/2. The difference is **1+H/2**. The first
  three must therefore have a positive common X exponent. Their next
  degree fails since −t+2t²=t−2 is nonzero.

I ran both the proposed checker and [a separate exact enumeration](recheck.py).
Run `python3 -B brainstorming/two-swarm/review/recheck.py` from the repository
root. It fixes row signs ++−−, sorts whole columns, tests leading directions
by cross products and tries both orientations at a double minimum. Its four
labelled outputs form exactly the orbit of the proposed single survivor.
The computation checks the reduced cases. Covering all layers depends on
the mathematical reduction. No inference about truncated readings follows.

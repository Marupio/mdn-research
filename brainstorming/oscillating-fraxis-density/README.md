# Fraxis displays whose occupied share has no limit

This 17 November 2026 argument follows the [base-ten finite-pattern argument](../typical-fraxis-density/finite-patterns.md). It uses base ten, the display digits −4 through 5 and the zero-incoming finite-prefix rule. It changes no MDN arithmetic. The result below is a proof conditional on the base-ten typical-density theorem.

Let P_N(α) be the fraction of occupied cells in the first N places and N rows of the infinite one-fraxis display of α, when that display exists. There is a dense Gδ set of input streams with a cellwise display for which

    liminf P_N(α) = 0
    limsup P_N(α) ≥ 9/10.

In particular, some irrational inputs have no limiting occupied share. In the topology of decimal cylinders this behavior is generic, even though with Lebesgue probability one the limit is 9/10.

## Why a terminating input has a stable finite window

Fix a terminating decimal t and a finite set of cells. Cut each feeding cone at a column S beyond all the cells and beyond the last nonzero decimal place of t. At column S the phases are all zero. The invariant residual interval [−5/8, 1/2] contains just one lift of phase zero. The same unique-lift property holds in an open arc around zero, with that lift continuous across zero as a real quantity. Thus every terminal lift is determined continuously for all phases sufficiently close to those of t, even if the digits farther out are unknown.

Sweep towards unity from the cut. Given the feeder lifts and a local real representative of the current phase, the local digit is fixed by the residue of their sum minus ten times that representative. This expression is integer-valued and locally constant on the phase constraint. The selected lift varies continuously there. There are finitely many cells in the cones, so every display digit in the chosen finite set is fixed in an open interval about t. The statement applies to the finite-prefix sweeps of any input in that interval once their truncated input values enter it. It follows that each of the chosen cells eventually stabilizes, regardless of whether cells elsewhere have been shown to converge.

## Low and high windows are both dense

Fix any open interval within (0,1), any lower bound M on the side length, and any ε > 0.

- Choose a terminating input t in the interval. By [rational sparsity](../../research/fraction_fractals/SUPPORT.md), some N ≥ M has P_N(t) < ε. The stable-window argument gives a smaller open interval where this entire N × N display stabilizes to the same digits.
- Choose an almost-sure typical input α in the interval. Some N ≥ M has P_N(α) > 9/10 − ε. Since its cells converge, a sufficiently long terminating prefix t of α belongs to the same interval and has this same finite window. Indeed, the limiting display for that terminating prefix is the finite-prefix carry sweep with trailing zeros. Apply the stable-window argument about t again.

For each positive integer m, take the union of all the open intervals certified by a low window with N ≥ m and ε = 1/m. Make the corresponding union for a high window. These open sets are dense. Their intersection over m is dense by the Baire category theorem. Every α in the intersection has arbitrarily large certified squares, so every fixed cell eventually stabilizes. The low and high windows imply the displayed liminf and limsup. Rational inputs are excluded by rational sparsity.

## What to challenge next

Ask whether any part of the result depends on how a terminating prefix is identified with the zero-incoming sweep. Check that the finite-window certificate holds for every near input’s sufficiently long prefixes, including prefixes approaching a decimal endpoint from either side. If the argument survives, a distinct problem is to construct an input with an actual limiting density strictly between zero and 9/10. The high and low subsequence construction by itself gives no such limit.

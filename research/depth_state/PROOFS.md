# Proofs for the depth-state study

Notation follows the [manuscript](../manuscript/mdn_carry_dynamics.tex):
n ≥ 1 is the common term count, L_n and R_n are the finite entries 0.1X and
0.1Y, q = −Y/X is one signed step up-left along an anti-diagonal, and
E = qⁿ. Displays use digits −4…5. No value is assigned to either shift.

**Status.** Sections 1–3 and 5 are proved here. Section 4 is exact
computation over complete display cycles for the listed products.

## 1. The Y tenth is the X tenth seen from its far end

**Proposition 1.** As raw grids, with no carrying,

    R_n = −q^{−n}·L_n,        L_n·R_n = −q^{−n}·L_n².

*Proof.* L_n = Σ_{i<n} (−1)^i X^{−1−i}Y^i and q^{−n} = (−1)ⁿXⁿY^{−n}. Their
product has the term (−1)^{n+i} X^{n−1−i}Y^{i−n}. With j = n−1−i this is
−(−1)^j X^jY^{−1−j}, the negative of the j-th term of R_n. Multiply by L_n for
the second identity. ∎

L_n² has raw coefficients 1, −2, 3, …, ±n, …, ∓2, ±1 along its anti-diagonal:
a tent whose peak ±n sits at its n-th cell. The second identity slides that
peak to the cell (−1, −1). So the fuzzy product is the ordinary one-fraxis
square 0.1X × 0.1X, looked at from the far end of its cascade, and the
marching digit is the tent's peak.

## 2. Equal odds are forced

**Proposition 2.** Fix a cycle length M. The only way to weight the residues
of n modulo M that is unchanged when every cascade is extended by one term is
the equal weighting.

*Proof.* Extending by one term sends residue r to r+1. A weighting unchanged
by that map gives every residue the weight of residue 0. ∎

So "no depth is preferred" has exactly one consistent meaning, and all the
frequencies below are counts over one full cycle.

## 3. The fuzzy product: every digit equally often, one digit fixes all

**Theorem 1.** For F = L_n·R_n and any fixed k, the digit at
(k−1, −k−1) is the residue of (−1)^k·(n−|k|) modulo 10, for all n > |k|.
Over the ten phases it takes each of the ten digit values exactly once. The
digit at any one of these cells determines n modulo 10, and with it every
digit of the eventual display.

*Proof.* The raw coefficient there is (−1)^k·(n−|k|). The anti-diagonal
x+y = −2 is the lowest one occupied, so nothing carries into it and the digit
is that coefficient reduced into the digit set. As n runs over ten consecutive
values so does n−|k|, giving each residue once. The eventual display depends
only on n modulo 10 (period theorem, manuscript Theorem 4.1 with a = c = 1). ∎

Because the lowest diagonal receives no carry, this holds for every digit
convention, including the GUI's. Above that diagonal the digits are not
evenly spread. Computed in a window of radius 6 with digits −4…5: the next
diagonal shows only 0 and −1, and everything higher is 0 in all ten phases.

## 4. Longer products prefer some digits

Counts of the centre raw coefficient modulo 10 over one full cycle
(the cell (−a, −c) of LᵃRᶜ; exchanging a and c gives the same counts):

| Product | Cycle | Residues seen (count) | Never seen |
|---|---:|---|---|
| L R | 10 | each of 0–9 (1) | none |
| L²R | 100 | 0, 1, 5, 6 (20 each); 3, 8 (10 each) | 2, 4, 7, 9 |
| L²R² | 500 | 1, 4, 6, 9 (100 each); 0, 5 (50 each) | 2, 3, 7, 8 |
| L³R | 1,000 | 0 (450); 4, 5, 6 (150 each); 1, 9 (50 each) | 2, 3, 7, 8 |
| L³R², L⁴R | 10,000 | 0, 5 (4,000 each); 1, 6 (1,000 each) | 2, 3, 4, 7, 8, 9 |

For L²R the centre coefficient is n(n+1)/2, and triangular numbers end only in
0, 1, 3, 5, 6, 8. The other rows are exhaustive counts, exact for those
products; no general law for the allowed residues is proved.

One cell no longer fixes the display either: L²R has 100 phases and a single
cell shows at most ten values.

## 5. Nothing in the recipe can be discarded

Let 𝒢 be the sequences n ↦ P(L_n, R_n), where P is a polynomial in two
variables whose coefficients are finite grids. Two sequences are the same
member of 𝒢 when they are carry-equal for all large n. Note E = 1 − 10·L_n
and E⁻¹ = 1 − 10·R_n belong to 𝒢.

**Theorem 2.** Let d be a nonzero member of 𝒢. Then there are an integer
J ≥ 0, an integer k and a nonzero finite grid C in digits −4…5 such that, in
every fixed window and for all large n, the carried display of
10ᴶ·E⁻ᵏ·d is exactly C.

*Proof.* Let J be the degree of P. Since 10·L_n = 1 − E and
10·R_n = 1 − E⁻¹,

    10ᴶ·d = Σ_{j=−J}^{J} C_j·Eʲ

for finite grids C_j that do not depend on n; take each in its canonical
form. If every C_j were zero then 10ᴶ·d = 0, hence d = 0, because finite
grids have no zero divisors. So some C_k ≠ 0. Then

    10ᴶ·E⁻ᵏ·d = C_k + Σ_{j≠k} C_j·q^{(j−k)n}.

A term with j > k is C_j slid (j−k)·n cells up-left: all its cells lie in
rows above n − const. A term with j < k lies in columns right of n − const.
A carry never lowers a row or a column, and a cell receives only from cells
weakly below and to its left. So for large n no cell of a fixed window
receives anything from the slid terms. C_k is already canonical and produces
no carries. The window therefore shows C_k. ∎

**Corollary 1 (faithful boundary record).** The grids C_j are determined by d.
If Σ C_j·Eʲ is carry-equal to zero for all large n, every C_j is zero, by the
same window argument. So "a finite list of finite grids, one per power of E"
is an exact name for 10ᴶ·d.

**Corollary 2 (no smaller state supports multiplication).** Suppose some rule
treats two different members f, f′ of 𝒢 as one, and the rule respects
addition and multiplication. Then it also treats 10ᴶ·E⁻ᵏ·(f − f′) as zero,
although that sequence displays the nonzero grid C in every large window. So
any identification that never merges visibly different displays must be
trivial: the complete recipe is the minimal multiplication-compatible state.

**Example.** F_n and F_{n+10} show the same phase. Here
100·(F_n − F_{n+10}) = (q¹⁰ − 1)·E + (q⁻¹⁰ − 1)·E⁻¹, and multiplying by
E⁻¹ = 1 − 10·R_n displays −1 at unity and +1 at (−10, 10): the hidden
ten-step difference, brought to the centre.

## 6. What the hidden state is

Combining Corollary 1 with the period theorem: a matched mixed number is
fixed by its boundary record (the grids C_j) and its display by the residues
of n modulo 10, 100, 1000, …. Each longer product reads further residues.
This is one definite state with deterministic displays. Every digit is a
function of that state, and reading one digit does not change another, so the
structure is that of an ordinary hidden variable, not of quantum amplitudes.

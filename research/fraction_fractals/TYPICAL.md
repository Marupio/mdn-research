# A typical stream shows every digit one time in ten

Enter a long decimal on one fraxis and carry it into the digits −4…5. If the
decimal is a fraction, the display thins out to nothing
([SUPPORT.md](SUPPORT.md)). If its digits are typical, meaning chosen
independently with every value equally likely, the display settles to a field
in which **each of the ten digits appears one time in ten, and every
arrangement of digits on a fixed shape of cells turns up as often as it would
among independent rolls**. So exactly one cell in ten is blank: the occupied
share is 9/10, where SUPPORT.md proved "at least 31/40".

![Occupied share against window size, and the ten digit shares](figures/typical_density.png)

This 17 November 2026 result sharpens the occupied-cell bound. An
internal review of the square statement (Theorem 1) for base ten used
[a second proof with a different repeat count](../../brainstorming/typical-fraxis-density/finite-patterns.md). The
single-row statement (Theorem 2) has not been reviewed, and no mathematician
has seen any of it. Everything is stated with digits, cell positions and
carries; the one ordinary number used is the stream itself read as a base-b
fraction.

## What is claimed

| Claim | Status |
|---|---|
| For almost every stream, every digit has frequency 1/b in the squares of the first N places and N rows (Theorem 1) | Proved here; reviewed and re-proved by Astra for base ten, digits −4…5 |
| For almost every stream, every finite arrangement of digits on a fixed shape of k cells has frequency b^−k as the shape is moved over the square (Theorem 1) | Proved here; reviewed and re-proved by Astra for base ten, digits −4…5 |
| The occupied share tends to (b−1)/b, which is 9/10 in base ten | Corollary of Theorem 1 |
| The same holds along every single row (Theorem 2) | Proved here in outline, not reviewed |
| The first place is never evenly spread, and the second place ties the digits of adjacent rows | Shown by the second Fable session; checked here on 400 rows |
| The digit left in a cell is given by the leading-digit formula (Lemma 1), for limits and for every finite entry | Proved; checked exactly on finite entries |
| √2 − 1 fills 90.06% of the 1,200 × 1,200 square | Observed. No proof, and none should be expected soon |
| A random stream that uses only the digits 0 and 1 fills 89.97% | Observed |
| Digit sets 0…9 and −1…8 behave the same way | Observed. Outside the hypotheses of the proof |

"Almost every stream" means: choose the digits independently and evenly; the
statement then holds with probability one. It names no particular stream.

## Why, in three sentences

1. Each cell passes on a share of what it holds. What the share leaves over,
   the residual, is fixed up to a whole number by the cell's *phase*: the
   fractional part of (cascade coefficient × the stream from that place on).
2. The digit left in the cell is the leading digit of that phase, shifted by a
   whole number that depends only on cells farther from unity (Lemma 1).
3. Those farther cells pin down b × phase, that is, every digit of the phase
   except the first. For a typical stream the first digit is then as good as a
   fresh roll of a b-sided die, and a fresh roll shifted by anything is still a
   fresh roll.

## 1. Setting

Base b ≥ 5, digits ℓ, …, δ with δ = ℓ + b − 1 and 3 − b ≤ ℓ ≤ −2, as in
[PROOFS.md](PROOFS.md). The running example is b = 10, ℓ = −4. Cells are
addressed as in SUPPORT.md: (s, i) is place s ≥ 0, counted from zero, in row
i ≥ 0. On the X fraxis that is grid cell (−s−1−i, i). PROOFS.md writes the same
cell as (m, i) with m = s + 1.

For a stream d₁ d₂ d₃ … let α be the stream read as a base-b fraction, and

    n(s,i) = −(−1)^i · C(s+i, i) · b^s,      n(s,−1) = 0.

Pascal's rule gives

    n(s+1,i) + n(s+1,i−1) = b·n(s,i).                                  (P)

The **phase** of a cell is x(s,i) ∈ [0, 1), the fractional part of n(s,i)·α.
It is the number f of PROOFS.md §3. The cells (s+1, i) and (s+1, i−1) are the
two **feeders** of (s, i). Row 0 has one feeder.

For almost every stream the limit display exists at every cell
(PROOFS.md, Theorem 5). Write g(s,i) for its digit and ε(s,i) for its residual,
called ε\* there. PROOFS.md §§2–3 give:

- (R1) ε(s,i) is x(s,i) or x(s,i) − 1;
- (R2) −δ/(b−2) ≤ ε(s,i) ≤ −ℓ/(b−2);
- (R3) g(s,i) = ε(s+1,i) + ε(s+1,i−1) − b·ε(s,i), with ε(·,−1) = 0.

Let 𝒲 = [(−ℓ−1)/(b−2), −ℓ/(b−2)], the **two-way window** (base ten:
[3/8, 1/2]). It lies strictly inside (0, 1) and has length 1/(b−2). If x(s,i)
is outside 𝒲 the cell is **one-way** and (R2) leaves one choice in (R1): x
below the window, x − 1 above it. If x(s,i) is in 𝒲 the cell is **two-way**
and ε is whichever of x, x − 1 makes (R3) a digit. Exactly one of them does.

## 2. The leading-digit formula

**Lemma 1.** Let t(s,i) = ⌊b·x(s,i)⌋, the leading base-b digit of the phase,
and u(s,i) = ⌊ε(s+1,i) + ε(s+1,i−1)⌋, the whole part of what the feeders'
residuals add up to. Then

    g(s,i) ≡ u(s,i) − t(s,i)   (mod b).                                 (1)

The digit set holds one member of each class modulo b, so (1) determines g.

*Proof.* Put w = ε(s+1,i) + ε(s+1,i−1). By (R1) and (P), w is congruent modulo
1 to (n(s+1,i) + n(s+1,i−1))·α = b·n(s,i)·α, hence to b·x(s,i). So w and
b·x(s,i) have the same fractional part: w − u = b·x − t. Write ε(s,i) = x − a
with a = 0 or 1. Then g = w − b·ε = u + (b·x − t) − b·x + b·a = u − t + b·a. ∎

In base ten u is one of −2, −1, 0, 1. The same identity holds for every finite
entry, with the truncated tails of PROOFS.md §2 in place of the full ones, by
the same computation. `leading_digit_identity` in [typical.py](typical.py)
checks it with exact integers.

SUPPORT.md §4 observes that a zero digit forces the residual into an arc of
length 9/40. Formula (1) says more: a zero needs the leading digit of the phase
to match the feeders' whole part modulo b, one chance in b.

## 3. The model: phases spread evenly over what Pascal's rule allows

Fix integers R ≥ 0 and M ≥ 1 and let

    D = {(j, r) : 0 ≤ j ≤ M, −j ≤ r ≤ R}.

For a base cell (s, i) with i ≥ M, the pair (j, r) stands for the cell
(s+j, i+r). Call j its column. Every cell of D in a column below M has both
feeders in D, and all of them lie in rows ≥ 1. The **phase vector** X(s,i)
lists the phases of the cells of D. By (P) it lies in

    G = { y in (ℝ/ℤ)^D :  b·y(j,r) = y(j+1,r) + y(j+1,r−1)  whenever j < M }.

**Lemma 2 (two descriptions of G).**

(a) Let B consist of the top column (0, r), 0 ≤ r ≤ R, and the lower diagonal
(j, −j), 1 ≤ j ≤ M. Reading off the coordinates in B is an isomorphism from G
onto the torus (ℝ/ℤ)^B. So G is a torus of dimension R + M + 1, and its uniform
(Haar) measure μ corresponds to independent uniform coordinates on B.

(b) Under μ the coordinates of the last column are independent and uniform on
ℝ/ℤ. For each j < M, given all columns beyond j, the coordinates of column j
are independent, and y(j,r) is uniform on the b solutions of
b·y = y(j+1,r) + y(j+1,r−1).

(c) Hence under μ, given all columns beyond j, the leading digits ⌊b·y(j,r)⌋
of column j are independent and uniform on 0, …, b−1. Every single coordinate
is uniform on ℝ/ℤ.

*Proof.* (a) Solve the relation for the upper feeder:
y(j+1,r) = b·y(j,r) − y(j+1,r−1). Starting from the diagonal cell
(j+1, −j−1) and moving up, this fills column j+1 from column j, so the
coordinates in B determine the rest, and any values on B extend. The map is a
continuous bijective homomorphism of compact groups.

(b) Restriction to the last column is a homomorphism π from G onto
(ℝ/ℤ)^(last column): any values there can be continued inwards by choosing
solutions column by column. The image of Haar measure under a surjective
homomorphism is Haar measure. The kernel K of π is finite, μ is invariant
under K, and each fibre of π is a coset of K, so given the last column μ is
uniform on the fibre. A point of the fibre is one choice among b solutions at
every cell of columns M−1, …, 0 in turn, and different choices give different
points. Uniform on the fibre therefore means that all choices are independent
and uniform.

(c) The solutions of b·y = z are (z′ + k)/b, k = 0, …, b−1, with z′ the
fractional part of z, and the solution numbered k has leading digit k. ∎

**Model residuals and digits.** Take y in G and J ≥ 0. Call a cell one-way or
two-way according to whether its coordinate, taken in [0, 1), lies outside or
inside 𝒲. A cell is **resolved at depth 0** if it is one-way, and resolved at
depth J ≥ 1 if it is one-way or both its feeders are resolved at depth J − 1.
This is defined for cells in columns j ≤ M − J. For a resolved cell define the
model residual ε̂ by the rules of §1: the admissible choice at a one-way cell,
and at a two-way cell the choice that makes (R3), computed from the feeders'
model residuals, a digit. For a cell not resolved at depth J put ε̂ = its
coordinate in [0, 1); any fixed rule would do. For cells in columns
j ≤ M − J − 1 define û = ⌊ε̂ of one feeder + ε̂ of the other⌋ and the
**model digit** ĝ as the member of the digit set congruent to
û − ⌊b·y(j,r)⌋ modulo b.

If y = X(s,i) is the phase vector of a stream, and a cell and its two feeders
are resolved at depth J, then ĝ at that cell is the true limit digit: the true
residuals obey exactly the rules that define ε̂, and Lemma 1 gives the digit.

**Lemma 3 (the model digits are independent and uniform).** Let
p ≤ M − J − 1. Under μ the model digits of all cells of D in columns 0, …, p
are independent, each uniform on the digit set.

*Proof.* The model residual of a cell depends only on coordinates in its own
column and beyond. So û at a cell of column j depends only on columns beyond
j, and ĝ there is a function of that and of the cell's leading digit. Given
the columns beyond j, the leading digits of column j are independent and
uniform by Lemma 2(c), and k ↦ (digit congruent to û − k) is a bijection from
0, …, b−1 onto the digit set. So given the columns beyond j, the digits of
column j are independent and uniform, whatever the digits of the columns
beyond j are. Induction on j from p down to 0 gives the claim. ∎

**Lemma 4 (most cells resolve quickly).** For a cell in a column j ≤ M − J,
the μ-measure of the set where it is not resolved at depth J is at most
(4/b)^J.

*Proof.* The cell is unresolved at depth J exactly when there is a chain
c₀, c₁, …, c_J, starting at the cell, each next cell a feeder of the previous
one, all two-way. Fix a chain. Given the columns beyond that of c_k, the
coordinate of c_k is uniform on b points spaced 1/b apart, and 𝒲 is a closed
interval of length 1/(b−2) < 2/b (this is where b ≥ 5 is used), so it holds at
most two of them. Thus c_k is two-way with conditional probability at most
2/b, while the status of c_(k+1), …, c_J is fixed by the columns beyond.
Multiplying, the chain is all two-way with probability at most (2/b)^(J+1).
There are at most 2^J chains. ∎

## 4. A typical stream follows the model

**Lemma 5.** For almost every stream, and every R and M: as N grows, the phase
vectors X(s,i) over 0 ≤ s < N, M ≤ i < N become equidistributed in G with
respect to μ. That is, for every subset A of G whose boundary has μ-measure
zero, the share of these base cells with X(s,i) in A tends to μ(A).

*Proof.* By Lemma 2(a) and Weyl's criterion it is enough to show, for each
nonzero integer vector h on B, that for almost every α

    S_N(α) = N^−2 · Σ exp(2πi·Φ(s,i)·α)  →  0,
    Φ(s,i) = Σ over (j,r) in B of h(j,r)·n(s+j, i+r),

the outer sum running over the same base cells. Φ takes integer values.

*Step 1: Φ is not identically zero.* Dividing by n(s,i),

    n(s, i+r)/n(s,i)   = (−1)^r · Π_{k=1..r} (s+i+k)/(i+k),          0 ≤ r ≤ R,
    n(s+j, i−j)/n(s,i) = (−b)^j · Π_{k=0..j−1} (i−k)/(s+1+k),        1 ≤ j ≤ M.

These R + M + 1 rational functions of (s, i) are linearly independent over the
rationals. As functions of i, the first kind with index r has a pole at i = −r
that none with smaller index has, and the second kind are polynomials; so in a
vanishing combination the largest r ≥ 1 present is impossible. What remains is
a constant plus polynomials in i of distinct degrees j, which forces every
coefficient to vanish. Hence Φ(s,i) = n(s,i)·P(s,i)/Q(s,i) with
Q(s,i) = Π_{k=1..R}(i+k) · Π_{k=1..M}(s+k) and P a nonzero integer polynomial
of degree at most Δ = R + M in each variable.

*Step 2: no value of Φ is taken often.* Claim: every integer is the value of Φ
at no more than C·N of the base cells, with C = 4Δ(Δ+1) + Δ + 1. Fix a row
i ≥ M. If P(·, i) vanishes identically in s, which happens for at most Δ rows,
count the whole row: at most Δ·N cells. Otherwise let
A(s) = |Φ(s,i)| = b^s · C(s+i,i) · |P(s,i)|/Q(s,i). Where P(s,i) ≠ 0,

    A(s+1)/A(s) = b · (s+i+1)/(s+M+1) · |P(s+1,i)/P(s,i)|  ≥  b · |P(s+1,i)/P(s,i)|.

Over the complex roots z of P(·, i), at most Δ of them,
|P(s+1,i)/P(s,i)| = Π |s+1−z|/|s−z| ≥ Π (1 − 1/|s−z|). Call s *near* if
|s − z| < Δ + 1 for some root; at most Δ(2Δ+2) integers are near. For every
other s the product is at least (Δ/(Δ+1))^Δ ≥ 1/e, so A(s+1) > A(s) because
b > e. The integers of [0, N) that are not near form at most Δ(2Δ+2) + 1 runs
of consecutive integers, and A increases strictly along each run. So a given
value occurs at most once per run and at most once per near integer: at most
4Δ(Δ+1) + 1 times in the row.

*Step 3: from few repeats to almost every stream.* The integral of |S_N(α)|²
over 0 ≤ α ≤ 1 is N^−4 times the number of pairs of base cells with equal Φ,
hence at most N^−4 · N² · C·N = C/N. Along N = k² these bounds are summable,
so S_(k²)(α) → 0 for almost every α. For k² ≤ N < (k+1)² the squares of side N
and k² differ by at most (k+1)⁴ − k⁴ ≤ 15k³ cells, so |S_N − S_(k²)| ≤ 30/k.
There are countably many triples (R, M, h), so almost every α serves them
all. ∎

Step 3 is the classical L² method for sequences of integer multiples of α
(Weyl; Davenport, Erdős and LeVeque). What had to be supplied is Steps 1 and
2 for these particular integers.

## 5. The theorem

**Theorem 1.** For almost every stream the following holds. Let 𝒫 be a finite
set of offsets (j, r) and let a digit a(j,r) from the digit set be prescribed
for each. Then, among the base cells (s, i) with 0 ≤ s, i < N, the share at
which g(s+j, i+r) = a(j,r) for every offset in 𝒫 tends to b^−|𝒫| as N grows.

Taking 𝒫 to be one cell: every digit has limiting frequency 1/b.

*Proof.* Moving 𝒫 by a fixed offset changes the count by O(N), so assume 𝒫
lies in columns 0, …, p and rows 0, …, R of D. Fix J and put M = p + J + 1.
Take a stream for which the limit display exists and Lemma 5 holds. In G let E
be the set where every cell of 𝒫 and each of its feeders is resolved at depth
J, and let A be the set where the model digits on 𝒫 equal the prescribed
ones. Both are cut out by finitely many conditions of the form "a coordinate
lies on one side of a threshold". The thresholds are the window ends, 0, and
the multiples of 1/b; the last cover the jumps of û, since a feeders' sum that
is a whole number forces b·y(j,r) to be one. By Lemma 2(c) each coordinate is
uniform, so the boundaries have μ-measure zero and Lemma 5 applies to A and
to E.

At a base cell with i ≥ M and X(s,i) in E, the model digits on 𝒫 are the true
digits. So the share of base cells showing the prescribed arrangement differs
from the share with X(s,i) in A by at most the share with X(s,i) outside E,
plus M/N for the rows i < M. Letting N grow, the first share tends to
μ(A) = b^−|𝒫| by Lemma 3 and the error to at most μ(G∖E) ≤ 3|𝒫|·(4/b)^J by
Lemma 4. J was arbitrary. ∎

**Corollary (occupied share).** For almost every stream the share of nonzero
digits among the first N places and N rows tends to (b−1)/b. In base ten with
digits −4…5 it tends to 9/10.

**Theorem 2 (single rows).** For almost every stream, in every row i, every
block of k consecutive digits along the row has limiting frequency b^−k as the
places run to infinity. Row 0 is Borel's theorem that almost every number is
normal, read in the signed digits.

*Proof, as changes to the above.* Average over s alone, with i fixed. Replace
D by the cells (j, r), 0 ≤ j ≤ M, max(0, i−j) ≤ r ≤ i, in absolute rows, with
M ≥ i. Row 0 has the one-feeder relation b·y(j,0) = y(j+1,0), and Lemma 1 holds
there with u = ⌊ε(s+1,0)⌋. The free coordinates are the i + 1 cells (j, i−j),
0 ≤ j ≤ i. Lemma 2(b) and (c), Lemma 3 and Lemma 4 hold with the same proofs.
In Lemma 5 the ratios n(s+j, i−j)/n(s,i) are nonzero constants times
1/((s+1)⋯(s+j)), independent because they decay at different rates;
A(s+1)/A(s) = b·|P(s+1)/P(s)| exactly; each value of Φ is taken a bounded
number of times; the integral of |S_N|² is at most C/N; and N = k² with
|S_N − S_(k²)| ≤ 6/k finishes as before. ∎

## 6. What was measured

All figures are from the finite carry sweep in [typical.py](typical.py), a
column-by-column sweep written separately from `fractals.py` and tested equal
to it. Each entry runs 40 places past the point where the truncation could still
reach a counted cell, so an unsettled digit would need a phase within b^−40 of
a window end. Base ten, digits −4…5, N = 1,200 (1,440,000 cells):

| Stream | Occupied, whole square | Occupied, first 40 places and rows left out | Digit statistic | Largest neighbour statistic | 2 × 2 block statistic |
|---|---:|---:|---:|---:|---:|
| Random digits, seed 1 | 89.97% | 89.95% | 9.0 | 107.5 | 9,992 |
| Random digits, seed 2 | 89.91% | 89.97% | 5.4 | 121.1 | 9,809 |
| Random digits, seed 3 | 90.01% | 90.00% | 4.6 | 87.2 | 9,908 |
| √2 − 1 | 90.06% | 90.05% | 11.7 | 124.2 | 9,972 |
| Random digits, only 0 and 1, seed 7 | 89.97% | 90.02% | 12.6 | 123.7 | 10,105 |

The statistics are Pearson chi-squares against equal frequencies, taken with
the first 40 places and rows left out. Independent uniform digits would give
about 9 ± 4 for single digits, 99 ± 14 for pairs of neighbours (four kinds of
neighbour were tested, the largest is shown) and 9,999 ± 141 for 2 × 2 blocks.

The ten digit shares of the seed-1 stream, in the same window, in percent:

| −4 | −3 | −2 | −1 | 0 | 1 | 2 | 3 | 4 | 5 |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 10.02 | 9.96 | 10.00 | 9.99 | 10.05 | 10.03 | 9.98 | 9.98 | 10.01 | 9.99 |

**The edges are not typical, and that is expected.** In the first column every
cell has the same phase up to sign, and the first few rows and columns stay
visibly dependent. They are O(N) cells out of N², so they vanish in the limit,
but at N = 1,200 they still move the whole-square figure in the fourth decimal
(seed 2).

**Nothing grows.** On nested squares of one stream, from N = 150 to N = 1,200,
the statistics stay in the same range while the number of cells grows a
hundredfold. A dependence in the bulk would make them grow in proportion to
the number of cells. The table is in
[typical_results.json](typical_results.json) under `growth_on_nested_squares`.

Other bases and digit sets, random digits (seed 11), N = 1,200:

| Base, digits | Covered by the proof | Occupied | Expected |
|---|---|---:|---:|
| 10, −2…7 | yes | 90.02% | 9/10 |
| 10, −7…2 | yes | 90.00% | 9/10 |
| 7, −3…3 | yes | 85.79% | 6/7 = 85.71% |
| 5, −2…2 | yes | 80.03% | 4/5 |
| 10, −1…8 | no | 90.02% | |
| 10, 0…9 | no | 90.05% | |

## 7. What this does not say

- **No named number.** √2 − 1 looks typical in every measurement above, but
  Theorem 1 holds for almost every stream and identifies none. Already in row 0
  the claim for √2 − 1 is of the same kind as the open question whether √2 is
  normal in base ten.
- **Which streams are typical is open.** The 0-and-1 stream is far from
  typical in row 0, which shows only 0 and 1, yet its square fills to 90% with
  even digit shares. The cascade seems to do the mixing. That is an
  observation.
- **Nothing between 0 and (b−1)/b is known.** Fractions give 0, typical
  streams (b−1)/b. Whether some stream has an occupied share strictly between,
  or none at all, is open.
- **Other digit sets.** The proof needs two digits on each side of zero. 0…9,
  which is what the GUI's Positive convention shows, measures the same but is
  not covered.
- **Speed.** The proof gives no rate. The measurements suggest frequency errors
  of the size expected from N² independent cells.
- **Fixed cells only.** The statement is about the digits that fixed cells
  settle to as the entry lengthens. It says nothing about the far end of a
  finite entry, which this project keeps rather than discards, or about
  products of two fraxes.
- **Determinism.** The stream fixes every digit. "Independent" means that no
  count of patterns distinguishes the display from independent rolls; nothing
  is undecided.
- **Not independence across streams.** The theorem counts positions inside
  one display. It does not say that two fixed cells are independent when the
  stream is drawn at random. The second Fable session's example: for the
  one-place entry 0.d, nothing carries into place 1, so the digits there in
  rows i and i+1 are ≡ ±d and always add up to 0 modulo ten, whatever d is.
- **A fixed place is a different question.** Going up one place, rows running
  to infinity, the first place is never evenly spread: for √2 − 1 it shows
  only 4 and 5 on even rows and −4 and 5 on odd rows, in 400 rows. In the
  second place the digits of adjacent rows never add up to 4, 5 or 6 modulo
  ten, in 400 rows, though each digit appears. In the third place all ten sums
  occur. Whether every place from the second on shows each digit one
  time in ten for *every* irrational stream is being worked on in the
  brainstorming sessions; it is not claimed here. These places are O(N) cells
  of the N × N square, so they do not affect Theorem 1.

## 8. What is classical and what is particular to MDNs

- **Classical tools.** Weyl's criterion and the L² method of §4, Step 3. Row 0
  of Theorem 2 is Borel's normal number theorem.
- **Expected from known theory.** The carry rule is the polynomial b − X − Y.
  As I understand the theory of algebraic ℤ²-actions (I did not re-read the
  papers for this note), the group attached to that polynomial has entropy
  log b, the same as independent digits on b symbols, and digit fields are the
  standard symbolic picture of its Haar measure. So "Haar measure looks like
  independent uniform digits" should surprise no specialist. I have not found,
  and have not searched hard for, the statement that one line of digits
  entered on one fraxis already produces such a field. Astra points to Li and
  Liu, *Bernoullicity of lopsided principal algebraic actions*, as the
  framework: b − X − Y is lopsided. See [NOVELTY.md](../manuscript/NOVELTY.md).
- **Particular to this display.** The leading-digit formula (1), which names
  the signed digit a cell shows; Steps 1 and 2 of Lemma 5 for the cascade
  integers; and the contrast with fractions, whose displays are the Pascal
  fractals of PROOFS.md and SUPPORT.md.
- **Not claimed.** Novelty.

David's hunch that the fuzzy product `0.1X × 0.1Y` has no preferred digit was
exactly right there and fails for longer products, where some digits are
forbidden ([depth_state](../depth_state/README.md)). Here it holds again, for
single-fraxis entries of typical streams, and for a different reason.

## 9. For the reviewer

Astra has been through items 1 to 4 for base ten and found no error; its own
proof handles item 1 by counting sign changes of a row's first difference
instead of distances to roots. The places I would still attack first:

1. Lemma 5, Step 2. Is the bound on repeated values right, including rows
   where P(·, i) has roots near the integers being counted?
2. Lemma 2(b). Is the column-by-column description of Haar measure correct,
   in particular the independence within a column?
3. The sentence after the model definitions: do the limit residuals of
   PROOFS.md §3 satisfy exactly the recursion used for ε̂, including chains of
   two-way cells?
4. Theorem 1: are A and E really sets with boundary of measure zero?
5. Theorem 2 is written as a list of changes. It deserves the same scrutiny
   as Theorem 1, especially the one-feeder relation in row 0.

## Reproduce

From the repository root (Python standard library, plus matplotlib for the
figure):

```bash
python3 -m unittest discover -s research/fraction_fractals -p 'test_*.py' -v
python3 research/fraction_fractals/typical.py
python3 research/fraction_fractals/make_typical_figure.py
```

The second command takes about a minute and rewrites
`typical_results.json`. The tests check that the sweep equals the grid model,
the leading-digit formula and the residual bounds at every cell of finite
entries in five base and digit-set combinations, the two-candidate bound of
Lemma 4, the free coordinates of Lemma 2(a), the independence in Step 1 and a
repeat count for Step 2.

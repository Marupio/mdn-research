# Proofs for the displays of one-fraxis digit streams

Everything is stated with integer digits, cell positions, carries and digit
strings. No value is assigned to either positional shift. The only ordinary
numbers used are a digit string read as a base-b fraction, and for a rational
its long-division remainders.

**Conventions.** The base is b ≥ 5. Displays use the b consecutive digits
ℓ, …, δ with δ = ℓ + b − 1 and 3 − b ≤ ℓ ≤ −2 (at least two digits on each
side of zero). The running example is b = 10, ℓ = −4, δ = 5.

**Status.** Sections 1–7 are proved here. Section 8 records the original open
questions. The zero incoming carry of finite entries also selects a limit
when the decimal digits end in 555…. This supplies the row-zero boundary
condition for those cases. [Finite cutoff proof and occupied-cell counts](SUPPORT.md)

## 1. Set-up

Take a digit stream d₁ d₂ d₃ … with 0 ≤ d_k < b. Its **tail** at place m is
the string d_m d_{m+1} … read as a base-b fraction,

    τ(m) = Σ_{k≥m} d_k·b^{m−1−k} ∈ [0, 1],      b·τ(m) = d_m + τ(m+1).

For a fraction a/q with long-division remainders r₀ = a,
b·r_{k−1} = d_k·q + r_k, the tail is τ(m) = r_{m−1}/q.

The X-fraxis entry with K places and n cascade terms puts, for each place
m = 1, …, K and row i = 0, …, n−1, the raw digit

    c(m,i)·d_m   at cell (−m−i, i),   c(m,i) = (−1)^i · C(m−1+i, i).

We call (m,i) the **place** and **row** of that cell. Pascal's rule gives

    c(m,i) = c(m+1,i) + c(m+1,i−1),   with c(·,−1) = 0.          (1)

The two cells that carry into (m,i) are (m+1,i), from the left, and
(m+1,i−1), from below. The sweep starts at place K. Write h(m,i) for the
integer carried out of cell (m,i) and g(m,i) for the digit left there:

    v(m,i) = c(m,i)·d_m + h(m+1,i) + h(m+1,i−1),   g = v − b·h ∈ {ℓ,…,δ},
    h(K+1,·) = 0.

A cell in row i only receives from rows ≤ i, so for i < n the finite cascade
length plays no part. The Y fraxis is the transpose.

## 2. The carry is an exact share plus a bounded residual

Let τ_K(m) = Σ_{k=m}^{K} d_k·b^{m−1−k} be the tail cut at place K. Define the
**share** and the **residual**

    σ(m,i) = c(m,i)·τ_K(m),        ε(m,i) = h(m,i) − σ(m,i).

**Lemma 1.** b·σ(m,i) = c(m,i)·d_m + σ(m+1,i) + σ(m+1,i−1), σ(K+1,·) = 0, and

    g(m,i) = ε(m+1,i) + ε(m+1,i−1) − b·ε(m,i).                     (2)

*Proof.* By (1) the right side of the first identity is
c(m,i)·[d_m + τ_K(m+1)] = c(m,i)·b·τ_K(m). Subtract it from the definition
of v. ∎

**Lemma 2.** −δ/(b−2) ≤ ε(m,i) ≤ −ℓ/(b−2) for every cell. (Base ten, −4…5:
−5/8 ≤ ε ≤ 1/2.)

*Proof.* True at place K+1, where ε = 0. If it holds at place m+1, then (2)
with ℓ ≤ g ≤ δ gives ε(m,i) ≤ (−2ℓ/(b−2) − ℓ)/b = −ℓ/(b−2), and likewise
below. ∎

**Lemma 3.** ε(m,i) ≡ −σ(m,i) modulo 1, because h is an integer.

So the residual is known modulo 1 and confined to an interval of length
1 + 1/(b−2). Usually that leaves one possibility.

## 3. The limit display

Let θ(m,i) = c(m,i)·τ(m) and let f(m,i) be the fractional part of −θ. The
numbers congruent to −θ that satisfy Lemma 2 are f, or f − 1, or both. Both
are admissible exactly when

    (−ℓ−1)/(b−2) ≤ f ≤ −ℓ/(b−2).                                   (3)

Call the cell **two-way** if (3) holds and **one-way** otherwise. (Base ten:
3/8 ≤ f ≤ 1/2.) Since 3 − b ≤ ℓ ≤ −2, a cell with f = 0 is one-way, with
residual 0.

**Definition.** The limit residual ε\*(m,i) is the single admissible
candidate at a one-way cell. At a two-way cell it is the candidate for which

    g\*(m,i) = ε\*(m+1,i) + ε\*(m+1,i−1) − b·ε\*(m,i)

lies in {ℓ,…,δ}. Exactly one candidate does: the two values differ by b, both
are integers (b·θ(m,i) ≡ θ(m+1,i) + θ(m+1,i−1) modulo 1, as in Lemma 1), and
the digit set holds one representative of each class modulo b. At a one-way
cell the same expression is also a digit, by Lemma 2's computation.

**Lemma 4 (the definition terminates).** If every row of the stream has
infinitely many one-way cells, every chain of two-way cells
(m,i) → (m+1,i) or (m+1,i−1) → … is finite, and ε\* is well defined.

*Proof.* Rows never increase along a chain, so an infinite chain would
eventually stay in one row and pass through all its cells from some place
on. ∎

**Lemma 5 (rationals).** Let the stream be the expansion of a/q.
- Every row j ≥ 1 has infinitely many one-way cells.
- If 4 − b ≤ ℓ ≤ −3 (three digits on each side of zero), row 0 has infinitely
  many one-way cells unless the digits end in δ, δ, δ, ….

*Proof.* Row j ≥ 1: whenever m−1+j is a multiple of q·j!, the coefficient
C(m−1+j, j) = ((m−1+j)/j)·C(m−2+j, j−1) is a multiple of q, so θ is an
integer and f = 0. Row 0: the cell is two-way exactly when the tail x = τ(m)
lies in [1 + ℓ/(b−2), δ/(b−2)]. If x and the next tail x′ are both in that
interval, with x = (d + x′)/b, then the digit d satisfies

    b − (b−1)(1−ℓ)/(b−2) ≤ d ≤ (b−1)(ℓ+b)/(b−2) − 1.

For 4 − b ≤ ℓ ≤ −3 the only integer in that range is d = δ. So a tail that
stays in the interval forever has all digits δ. ∎

The excluded streams are real two-way cases. In base ten with −4…5, a run of
5s can be written 5, 5, 5, … or as a carry followed by −4, −4, −4, ….

## 4. The finite entry shows the limit digit

Let η(m,i) = c(m,i)·(τ(m) − τ_K(m)) = c(m,i)·b^{m−1−K}·τ(K+1), so σ = θ − η.
By (1),

    η(m+1,i) + η(m+1,i−1) = b·η(m,i).                              (4)

**Theorem 1.** Call a cell **settled** (for a given K) if ε = ε\* + η there.
- A one-way cell is settled as soon as |η| is smaller than the distance on
  the circle modulo 1 from f to the window (3).
- A cell whose two feeding cells are settled is settled, and its digit is
  g = g\*.

*Proof.* For the first claim, Lemma 3 gives ε ≡ −θ + η and Lemma 2 confines
it; for small η only ε\* + η is in range. For the second, put x = ε\* + η.
Then σ + x is an integer, and by (4)

    v − b·(σ + x) = [ε(m+1,i) + ε(m+1,i−1)] − b·x
                  = ε\*(m+1,i) + ε\*(m+1,i−1) − b·ε\* = g\*,

a digit. The sweep's carry is the unique integer leaving a digit, so
h = σ + x, ε = x and g = g\*. ∎

**Theorem 2 (limit display).** If every row of the stream has infinitely many
one-way cells, then for every fixed cell below the unity line the digit of
the K-place, n-term entry equals g\* for all sufficiently large K and all n
above the cell's row.

*Proof.* By Lemma 4 the cell depends on finitely many one-way cells. Each is
settled once η there is small, and η → 0 as K grows. Theorem 1 then settles
every cell up the finite tree. ∎

By Lemma 5 this covers every rational whose digits do not end in δ, δ, δ, …
(for digit sets with three digits on each side of zero).

## 5. The digits determine the residuals

**Proposition 1.** Under the hypothesis of Theorem 2,

    ε\*(m,i) = − Σ_{j≥0} b^{−j−1} Σ_{t=0}^{min(i,j)} C(j,t)·g\*(m+j, i−t).

*Proof.* Rewrite the definition of g\* as
b·ε\*(m,i) = ε\*(m+1,i) + ε\*(m+1,i−1) − g\*(m,i) and apply it J times. The
remainder is b^{−J}·Σ_t C(J,t)·ε\*(m+J, i−t), at most (i+1)·Jⁱ·b^{−J} times
the bound of Lemma 2, which tends to 0. ∎

So the display of rows 0, …, i from place m onward fixes ε\*(m,i), and with
it the fractional part of c(m,i)·τ(m).

## 6. Rationals

**Theorem 3 (thirds; base ten, digits −4…5).** For 1/3, with ρ(t) ∈ {−1,0,1}
the residue of t modulo 3, u = ρ(c(m+1,i)) and w = ρ(c(m+1,i−1)):

    g\*(m,i) = (10·ρ(u+w) − u − w)/3.

The digits of 2/3 are the negatives. Only −4, −3, 0, 3, 4 occur. The formula
is exact for the K-place entry at every cell with
C(m+i, i)·10^{m+2} < 10^K and i < n.

*Proof.* Every remainder is 1, so f ∈ {0, 1/3, 2/3}, never in [3/8, 1/2]:
every cell is one-way and ε\* = −ρ(c)/3. Substitute, using
ρ(c(m,i)) = ρ(u+w) by (1). In the stated region |η| < 1/24 at the cell and
both feeding cells, inside every margin (the nearest are 3/8 − 1/3 = 1/24 and
2/3 − 1/2 = 1/6). ∎

| u, w | 0, 0 | ±1, 0 or 0, ±1 | 1, −1 or −1, 1 | 1, 1 | −1, −1 |
|---|---|---|---|---|---|
| digit of 1/3 | 0 | ±3 | 0 | −4 | 4 |

The digit is 0, positive or negative according as c(m,i) is 0, 1 or −1 modulo
3. So the display of 1/3 is a recolouring of Pascal's triangle modulo 3, the
three-fold Sierpinski pattern.

**Theorem 4 (row periods).** Let q be a prime not dividing b, let a/q be in
lowest terms with digits not ending in δ, δ, δ, …, let p be the length of its
repeating block, and let q^k be the least power of q above the row number y.
1. Rows 0, …, y of the limit display each repeat along the row with period
   dividing p·q^k.
2. The least common period of rows 0, …, y is exactly p·q^k.
3. For 1/3 and 2/3 in base ten with digits −4…5, row y alone has least period
   exactly 3^k.

*Proof.* (1) ε\* at a cell depends only on the numbers f in its finite chain
tree, all in rows ≤ y. Each f depends on r_{m−1}, of period p in m, and on
c(m,j) modulo q for j ≤ y. From (1+z)^{q^k} ≡ 1 + z^{q^k} modulo q, the
residue of C(t, j) is unchanged by t → t + q^k when j < q^k.

(2) Let P be a common period of rows 0, …, y, from some place on. By
Proposition 1 the residuals ε\*(m,j), j ≤ y, then have period P, and so do
the residues of c(m,j)·r_{m−1} modulo q. Row 0 gives r_{m−1} period P, so
p divides P. The remainders are invertible modulo q, so C(m−1+y, y) modulo q
has period P. Its least period is q^k: it divides q^k by (1), and it is not
q^{k−1}, because C(t, y) is 0 at t = y − q^{k−1} and 1 at t = y. (For y = 0
there is nothing to show.) So q^k divides P.

(3) By the table, the digit at (m,i) fixes c(m,i) modulo 3, whose least
period in m is 3^k as in (2). ∎

The least period of the binomial columns modulo a prime is classical (Zabek;
Trench; Fray); the short argument is included to keep this note
self-contained.

**Corollary.** A rational's row 0 is its ordinary repeating expansion written
with signed digits. Every higher row also repeats, but the rows taken
together need blocks that grow without bound. No single block repeats over
the whole display.

## 7. Almost every stream

**Theorem 5.** Choose the digits d₁, d₂, … independently and uniformly
(equivalently, take almost every real number in [0, 1)). With probability 1:
1. in every row, the two-way cells have density exactly 1/(b−2), so every
   row has infinitely many one-way cells;
2. the limit display exists at every cell below the unity line, each finite
   entry agrees with it in the sense of Theorem 2, and its digits are given
   by the recursion of Section 3;
3. no row-0 block repeats, so the display is not periodic.

*Proof.* In row j, θ(m,j) ≡ ±C(m−1+j, j)·b^{m−1}·α modulo 1, where α is the
number with digits d₁ d₂ …. The integers C(m−1+j, j)·b^{m−1} are strictly
increasing in m. By Weyl's metric theorem, for almost every α the multiples
of α by any sequence of distinct integers are uniformly distributed modulo 1.
So f(m,j) is uniformly distributed, and the window (3) has length 1/(b−2).
There are countably many rows. (2) follows from Lemma 4 and Theorems 1–2;
(3) holds because almost every α is irrational. ∎

In base ten one cell in eight is two-way, in every row, for almost every
stream.

## 8. Relation to known work, and what is open

- The share is the convolution of the raw grid with the expansion of
  1/(b − X − Y) in powers of (X + Y)/b. In the theory of algebraic
  ℤ²-actions this expansion is the summable homoclinic point of the
  polynomial b − X − Y, and the map "configuration ↦ shares modulo 1" is the
  standard symbolic cover (Einsiedler–Schmidt; Schmidt–Verbitskiy; Strasser).
  What is added here is the explicit digit rule, the signed digit sets, and
  the row structure for rationals. See
  [the literature notes](../manuscript/NOVELTY.md).
- **Checked, not proved:** each single row y of a/q has least period p·q^k
  (measured for 1/7, 2/7, 1/11, 1/13). Part 2 of Theorem 4 proves this only
  for the rows taken together, and part 3 for thirds.
- **Since settled:** digit frequencies for almost every stream. Each digit
  has frequency 1/b and finite patterns occur as among independent digits.
  [Proof and measurements](TYPICAL.md)
- **Open:** any statement about a specific irrational such as √2 − 1. Its
  rows show no repeating block in 150 places, but Theorem 5 is an
  almost-every statement and names no particular number.
- **Open:** composite denominators (the period of the binomials modulo q
  replaces q^k), and digit sets with fewer than two digits on one side of
  zero, where cells with f = 0 become two-way.

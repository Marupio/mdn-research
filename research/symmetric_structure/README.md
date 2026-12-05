# Symmetric numbers, transposition and the primes of 2DN

**Every finite 2DN is "a symmetric number plus a symmetric number times X",
in exactly one way.** Transposing the grid acts like complex conjugation on
that form. Ordinary primes stay prime, integers gain no new factors, and each
way of splitting ten into two parts shows up as its own pair of new primes.

Everything here is about finite grids, carries and transposition. No value is
given to either positional shift, and no display is read as a magnitude.

## 1. Two components over the symmetric numbers

Call a number **symmetric** when transposing its grid gives the same number.
Write T for the single cell at (1, 1), which is X times Y.

- **Every symmetric number is an integer combination of the diagonal cells**
  …, T⁻¹, 1, T, T², …, in exactly one way. Integers are the symmetric numbers
  that use only the unity cell.
- **Every finite 2DN equals P + Q·X** for exactly one pair of symmetric
  numbers P and Q.
- **Transposing** sends P + Q·X to (P + 10Q) − Q·X.
- **Multiplying** follows one rule:
  (P + Q·X)(P′ + Q′·X) = (PP′ − QQ′·T) + (PQ′ + QP′ + 10·QQ′)·X.

This has the same shape as the two-component rule for the tenths,
(A + B·L)(C + D·L) = (AC − BD·F) + (AD + BC + 10F·BD)·L, with the diagonal
cell T in the place of the fuzzy product F. Whole grids relate to symmetric
grids the way the two tenths relate to their fuzzy product.

**A cleaner second component.** Let J be the grid with 1 at (1, 0) and −5 at
unity. Then:

- X − Y = 2·J, so J is half the difference of the two shifts;
- transposing J gives −J;
- J² = 25 − T, a symmetric number;
- every 2DN is (symmetric) + (symmetric)·J, and the numbers that change sign
  under transposition are exactly the symmetric multiples of J.

This is the precise form of the "like imaginary numbers" hunch for finite
grids: one extra unit J whose square is symmetric, with transposition as the
conjugation. The difference from the complex numbers is that J² is not a
fixed integer but the number 25 − T.

## 2. Primes

- **Factorisation is unique.** Every finite 2DN is a product of primes in one
  way, up to order, sign and single-cell shifts. Single cells (±XⁱYʲ) are the
  only numbers with finite inverses.
- **Every ordinary prime is still prime**, including 2 and 5. The carry pair
  itself factors: X + Y = 2 × 5.
- **Integers gain no new factors.** If a product of two finite 2DNs is a
  nonzero integer, each factor is an integer moved to some cell, up to sign.
- **There are new primes.** For every integer a other than 0 and 10, the grid
  X − a (1 at (1, 0), −a at unity) is prime, and so is its transpose Y − a.

## 3. Every split of ten is a pair of primes

For every integer a,

    (X − a)·(Y − a) = T − a·(10 − a).

So the symmetric numbers T − 9, T − 16, T − 21, T − 24 factor as
(X−1)(Y−1), (X−2)(Y−2), (X−3)(Y−3), (X−4)(Y−4): one for each way of writing
ten as 1+9, 2+8, 3+7, 4+6. The split 5+5 is the special one where the two
primes coincide: T − 25 = −J².

A symmetric number T − t with t an integer factors this way exactly when
25 − t is a perfect square. Otherwise it is itself prime.

This puts the old question "is ten 5+5, or 3+7?" in the 2DN's own terms. The
grid does not pick a split. Each split is a different pair of primes, all
present at once. The superseded 1DN readings in `pitfalls/` each amount to
declaring one of those primes to be zero, which is why each of them lost
information.

## 4. What primes look like

Nothing distinguishes them visually, as far as a first probe shows. Among
1,600 integers just above one million with no factor 2, 3 or 5, primes and
composites had the same average number of occupied cells (23.2 against 23.3),
the same average digit weight and the same top anti-diagonal.

Two bookkeeping facts do hold for every display:

- A carry removes ten and adds two, so **the total of all digits changes by
  exactly eight**.
- With signs alternating by anti-diagonal, a carry changes **the signed total
  by exactly twelve**.

An integer built from N additions of unity therefore shows N modulo 8 in its
digit total and N modulo 12 in its signed total, in every display. These
record how many times unity was added; they are not magnitudes of the grid.
One consequence: the square of any prime above 3 has digit total 1 modulo 8
and signed total 1 modulo 12.

## 5. Proofs

Finite grids modulo carries are the ring ℤ[X, X⁻¹, (10−X)⁻¹], where X is a
formal symbol and Y stands for 10 − X (manuscript, Section 1).

**Two components.** X² = 10·X − T, since X·(X + Y) = 10·X. A cell XⁱYʲ is a
power of T times a power of X or of Y = 10 − X, and powers of X reduce by
X² = 10X − T. That gives existence. For uniqueness, suppose P + Q·X = 0 with
P, Q integer combinations of powers of T. Transposing, P + Q·Y = 0, so
Q·(X − Y) = 0 and Q = 0 because there are no zero divisors. Then P = 0 as a
number; T = X·(10 − X) is not constant, so no nonzero polynomial in T
vanishes, and P has no nonzero coefficient.

**Symmetric numbers.** G = P + Q·X is symmetric exactly when Q·(X − Y) = 0,
that is Q = 0.

**Transpose and product rules.** Substitute Y = 10 − X, and X² = 10X − T.

**J.** 2J = 2X − 10 = 2X − (X + Y) = X − Y. J² = X² − 10X + 25 = 25 − T.
Then P + Q·X = (P + 5Q) + Q·J, and its transpose is (P + 5Q) − Q·J.

**Unique factorisation.** ℤ[X] has unique factorisation, and inverting X and
10 − X keeps it; the only new units are their powers. An ordinary prime p
stays prime because the grids modulo p are polynomials in X over the field of
p elements with X and 10 − X inverted, which have no zero divisors. If G·H is
a nonzero integer N, the prime factors of G are among those of N, which are
ordinary primes; so G is an integer times a unit. X − a is a polynomial of
degree one with coprime coefficients, hence prime unless it is a unit, which
happens only for a = 0 (X) and a = 10 (−Y).

**Splits.** (X − a)(Y − a) = XY − a·(X + Y) + a² = T − 10a + a². In terms of
X this is −(X² − 10X + t) with t = a(10 − a); a quadratic X² − 10X + t factors
over the integers exactly when 100 − 4t is a perfect square.

**Checksums.** A carry of k changes three digits by −10k, +k, +k. The total
changes by −8k. The two added cells lie on the next anti-diagonal, so the
alternating total changes by ∓12k.

## Reproduce

```bash
python3 -m unittest discover -s research/symmetric_structure -p 'test_*.py' -v
```

Ten test groups pass, on random grids and random carries, using the Python
carry model. The decomposition routine is [structure.py](structure.py).

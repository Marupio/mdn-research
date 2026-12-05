# Closest prior work: first-pass notes

A reading list with a first judgement of overlap. It is not a literature
review and it supports no novelty claim. Its job is to show where such a
claim would have to be defended.

The 13 November 2026 search covered abstracts and parts of some texts.
Two references were added on 17 November 2026. The arXiv titles and authors below were checked against the
abstract pages on 17 November 2026. Entries without an arXiv number are cited
from memory of the search and need checking before they appear in the
manuscript.

## 1. The carry rule as chip-firing

- **Inagaki, Khovanova and Luo, *Chip-firing on the Lattice of Nonnegative
  Integer Points*, arXiv:2601.09125 (2026).** The same right-and-up lattice.
  A cell holding two chips sends one right and one up; the start is 2^n chips
  at the origin. The abstract says the nonzero entries of the stable
  configuration correspond to the odd entries of an intermediate
  configuration, whose structure the paper describes. In the part read, that
  intermediate table is 2^(n−i)·C(i, x). *Overlap:* this is the MDN carry in
  base two with non-negative digits and whole-number input. *Not found in what
  was read:* fractions, signed digits, other bases, multiplication. The
  November 2026 revision has not been read.
- **Borodin, Han, Ji, Khovanova, Peng, Sun, Tu, Yang, Yang, Zhang and Zhao,
  *Chip-Firing and Fractional Bases*, arXiv:1809.09676 (2018).** One
  dimension: a vertex with a + b chips sends a left and b right. A
  one-dimensional relative.

## 2. The polynomial b − X − Y as an algebraic ℤ²-action

- **Einsiedler and Schmidt (1997); Lind and Schmidt (1999).** Homoclinic
  points and symbolic covers of algebraic ℤ^d-actions. For b − X − Y the
  summable homoclinic point is the expansion of 1/(b − X − Y) in powers of
  (X + Y)/b. The "share" of [PROOFS.md](../fraction_fractals/PROOFS.md) §2 is
  convolution with it.
- **Schmidt and Verbitskiy, *Abelian sandpiles and the harmonic model*
  (2009); Strasser, *Abelian sandpiles and algebraic models*,
  arXiv:1707.02281 (2017).** Sandpile models as equal-entropy covers of
  algebraic models, extended by Strasser from simple sandpile polynomials to
  arbitrary ones. In that language b − X − Y is a sandpile polynomial.
- **Li and Liu, *Bernoullicity of lopsided principal algebraic actions*,
  arXiv:2108.09907 (2021).** Principal algebraic actions attached to lopsided
  elements of the integral group ring, under an orderability condition, are
  Bernoulli. b − X − Y is lopsided: its constant term exceeds the sum of the
  other coefficients. Supplied by Astra; only the abstract was read here.
- **Lind and Schmidt, *New Examples of Bernoulli Algebraic Actions*,
  arXiv:1905.09966 (2019).** Explicit isomorphisms to Bernoulli actions built
  from homoclinic points. Supplied by Astra; only the abstract was read here.
- **Lind, Schmidt and Ward (1990).** Entropy of such an action is the
  logarithm of the Mahler measure of the polynomial, which is log b here.
  Cited from memory.

## 3. Pascal's triangle modulo primes and prime powers

- **Kummer's theorem; Fine (1947); Rowland, *The number of nonzero binomial
  coefficients modulo p^alpha*, arXiv:1001.1783 (2010).** Counting the
  binomial coefficients that survive modulo a prime or a prime power.
- **Zabek (1956); Trench (1960); Fray (1967); Kwong (1989).** The least period
  of C(n, k) modulo a prime as n varies.
- **Allouche, von Haeseler, Peitgen and Skordev (1996).** The double sequence
  of binomial coefficients modulo m is automatic exactly when m is a prime
  power.
- **Gamelin and Mnatsakanian; Reiter; von Haeseler, Peitgen and Skordev,
  *Pascal's triangle, dynamical systems and attractors*.** Carry-rule gaskets
  and the dimension of Pascal's triangle modulo p. The last is cited in
  [SUPPORT.md](../fraction_fractals/SUPPORT.md).

## 4. Numbers whose multiples spread evenly

- **Borel (1909); Weyl (1916); Davenport, Erdős and LeVeque (1963).** Normal
  numbers, Weyl's criterion and the mean-square method for "almost every"
  statements about integer multiples of a number. Cited from memory.

## Where the fraction and stream results sit

| Result | Classical ingredient | What appears to be added |
|---|---|---|
| A fraction's display is Pascal's triangle modulo its denominator, with an exact digit rule and row periods ([PROOFS.md](../fraction_fractals/PROOFS.md)) | Pascal's triangle modulo q and its periods (§3); the share as a homoclinic convolution (§2) | The rule for the signed digit actually shown, the two-way cells, the finite-entry boundary that selects 0.555…, and the periods of the display rows |
| Occupied cells of a fraction grow like N^d (log N)^(e−1) ([SUPPORT.md](../fraction_fractals/SUPPORT.md)) | The counts of surviving coefficients (§3) | The bounded-distance comparison between surviving coefficients and nonzero digits after signed carrying |
| Almost every stream shows each digit one time in ten, with patterns as among independent digits ([TYPICAL.md](../fraction_fractals/TYPICAL.md)) | Bernoullicity of the action of b − X − Y (§2); the mean-square method (§4) | That the cascade of a single line of digits already produces such a field, which needs the repeat count for the cascade integers; and the leading-digit formula |

The third column is a first judgement by the authors of those notes. Nobody
has yet searched specifically for any of its entries.

## Not yet searched

- Signed or balanced digit sets in two-dimensional carry systems.
- Generic points of algebraic ℤ²-actions produced by a one-parameter family,
  which is what a single fraxis stream is.
- Numeration systems or radix expansions built on b − X − Y under other names.
- Chip-firing with fractional or directional initial data.
- The products, boundaries and period theorems of the
  [manuscript](mdn_carry_dynamics.tex), which this note does not assess.

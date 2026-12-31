# Fractions display fractals

**A repeating decimal entered on one fraxis has a display built from Pascal's
triangle modulo its denominator.** For 1/3 that is the three-fold Sierpinski
triangle. There is an exact rule for every digit of every fraction under
the finite-entry convention, including decimal tails ending in 555….

On a three-axis grid the decimal third reproduces that triangle on two unity
planes. In the interior, three equal feeder residues can leave an extra digit
of magnitude one. [Three-dimensional proof, counts and rotating figure](THIRDS_3D.md)

A decimal ninth can also lose a predicted cell, even on a unity plane. Its
carried and modular patterns stay within one carry step of each other.
The binary study constructs an exact tetrahedron and identifies the obstruction
for a single ordinary X input. [Worked cells, figure and proofs](NINTHS_BINARY.md)

Counting occupied cells gives a second way to see the pattern. Every rational
has vanishing occupied density. For a repeating decimal, the largest prime
factor left in the denominator after removing twos and fives sets the growth
exponent. Almost every uniformly chosen decimal has lower occupied density at
least 77.5%. [Proofs and four example displays](SUPPORT.md)

The exact figure is 90%. In expanding squares of almost every decimal's
display, each of the ten digits −4…5 appears one time in ten. A specified
pattern on any fixed set of $k$ cells occurs with frequency $10^{-k}$
as it moves across the square. [Proof](TYPICAL.md) ·
[Second derivation for base ten](../../brainstorming/typical-fraxis-density/finite-patterns.md)

Along a single fixed decimal place, the [row counts](../../brainstorming/typical-fraxis-density/fixed-place.md)
and [prefix selection study](../../brainstorming/row-one-prefix-selection/selection.md)
describe which digits settle and how often they occur. Two exploratory
notes consider [base-three carries](../../brainstorming/typical-fraxis-density/extremal-lifts.md)
and [inputs whose occupied share has no limit](../../brainstorming/oscillating-fraxis-density/README.md).

![Carried displays of 1/3, 1/7 and √2 − 1](figures/fraction_fractals.png)

The picture shows the cells left of unity and above the X axis after carrying
into the digits −4…5. The top two panels are fractions; the bottom is an
irrational for contrast.

## What the pattern is

Enter `0.333…` on the X fraxis. Each decimal place brings its own cascade, and
the cascade coefficients are binomials: 1, −1, 1, … for tenths; 1, −2, 3, …
for hundredths; 1, −3, 6, … for thousandths.

Carrying then does one simple thing at every cell: it passes on a third of
what the cell holds, rounded to a whole number. What is left behind depends
only on the remainder when the cell's binomial coefficient is divided by 3.

- Remainder 0: nothing is left.
- Remainders 1 and 2: a digit ±3 or ±4 is left, by a five-line table.

Binomial coefficients modulo 3 form the Sierpinski pattern, so the display
does too. Only the digits −4, −3, 0, 3 and 4 ever appear.

For 1/7 the same thing happens with remainders modulo 7, combined with the
six-step cycle 1, 3, 2, 6, 4, 5 of long-division remainders. The triangles
have side 7, 49, ….

## The rule for any fraction

Each cell passes on a share fixed by two things:

1. the long-division remainder of the fraction at that decimal place;
2. the cascade's binomial coefficient at that cell, modulo the denominator.

The digit left behind is a small combination of the rounding leftovers of the
cell and of the two cells that carry into it. [fractals.py](fractals.py)
computes it directly, with no grid and no carrying.

## What repeats

| Fraction | Row 0 | Next rows (measured) | Rows after that (proved bound) |
|---|---|---|---|
| 1/3 | every cell | rows 1–2 every 3; rows 3–8 every 9; rows 9–26 every 27 | rows 27–80 every 81 |
| 1/7 | every 6 | rows 1–6 every 42 | rows 7–48 every 294 |
| 1/11 | every 2 | rows 1–10 every 22 | rows 11–120 every 242 |
| 1/13 | every 6 | rows 1–12 every 78 | rows 13–168 every 1,014 |

Row 0 is the ordinary repeating decimal. Every higher row repeats as well,
but the block gets longer each time the row number passes a power of the
denominator. So a rational is recognisable row by row, yet no single block
repeats over the whole display.

For prime denominators the period divides (decimal period) × (first power of
the denominator above the row number). That is proved. In every measured case
it is exactly that number; that part is checked only.

## Status

| Claim | Status |
|---|---|
| Digit formula for 1/3 and 2/3, with an explicit region where a finite entry already shows it | Proved |
| Digit rule for every fraction with zero incoming carry at the cutoff | Proved |
| Each finite entry agrees with the infinite display away from its deepest places | Proved |
| Row periods divide the numbers above | Proved for prime denominators |
| Common period of rows 0 through the stated row equals the bound | Proved for prime denominators coprime to ten |
| A single row attains that bound | Proved for thirds, checked for the other listed fractions |
| Irrationals show no repeating block | Observed for √2 − 1 only |
| Almost every decimal shows each digit one time in ten, with patterns as among independent digits | Proved in [TYPICAL.md](TYPICAL.md); re-proved by Astra for base ten |

Digits −4…5 can write a run of 5s two ways. Starting each finite entry with
zero incoming carry selects +5 throughout the row-zero tail. [Digit and period
proofs](PROOFS.md) · [Finite cutoff and occupancy proofs](SUPPORT.md)

## What was checked

- **Python model:** 22 tests pass (14 for the digit rule and occupancy, 8 for the typical-stream note). In a wider run during the original study the
  formula matched the carried grid on about 400,000 cells, for every reduced
  fraction with denominator 7, 9, 11, 13, 17, 21, 27, 37, 41, 49, 99 or 101
  (except 5/9) and five fractions whose denominators share a factor with ten,
  with no mismatches.
- **C++ library:** 28 cases across the two fraxes, 24 decimal places, depth 29. The
  library's complete grid equals the model in every case, and all 11,508
  predicted interior digits match. Results are in
  [backend_results.json](backend_results.json).

The library displays with its own sign policy. The comparison carries its
grid into −4…5 first, so the pattern above is what the canonical digits show,
not necessarily what the GUI's Positive convention shows.

## Reproduce

From the repository root:

```bash
python3 -m unittest discover -s research/fraction_fractals -p 'test_*.py' -v
python3 research/fraction_fractals/make_figure.py
python3 research/fraction_fractals/make_support_figure.py
python3 research/fraction_fractals/backend_check.py
```

The last command compiles only the existing decimal-input probe against
`build/fraxis/libmdn.so`.

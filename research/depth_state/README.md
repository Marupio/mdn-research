# What the fuzzy number hides, and what it shows

David's hunch: `0.1X × 0.1Y` has no preferred digit anywhere on its diagonal,
like an evenly spread probability field, and it snaps into one definite state
the moment a single digit is seen.

**For `0.1X × 0.1Y` the hunch is exactly right, and provable.** For longer
products it changes in a specific way: some digits become forbidden, and one
observation no longer fixes everything.

## 1. No preferred digit, one digit fixes all

Extend both cascades together and watch any cell on the product's own
anti-diagonal (the cells (k−1, −k−1)).

- Over ten consecutive depths the cell shows **each of the ten digits exactly
  once**.
- Seeing the digit at any one of these cells tells you the phase, and the
  phase fixes every other digit of the display.
- This holds under every digit convention, because nothing carries into the
  lowest diagonal.

Why the odds must be equal: extending the cascades by one step moves every
phase to the next one. The only weighting of the phases that this leaves
unchanged is the equal one. "No preference" has one consistent meaning, and it
is the uniform one.

Above the product's own diagonal it is different. With digits −4…5 the next
diagonal shows only 0 or −1, and everything higher is 0 in every phase.

## 2. It is a hidden state, not a quantum one

The thing that is "not yet decided" is the cascade length, and only its last
digit matters for this product. Every cell is a fixed function of that one
number. Looking at one cell does not disturb another, and there is nothing
like interference. So the structure is a classical one: a definite hidden
state, revealed by observation. The analogy with quantum measurement is good
for the snapping and does not extend further, as far as these results go.

## 3. Longer products prefer some digits

Counting the centre digit over one complete cycle (last digit of the raw
centre coefficient, so again independent of digit convention):

| Product | Phases | Digits the centre shows | Never shows |
|---|---:|---|---|
| `0.1X × 0.1Y` | 10 | all ten, equally | none |
| three tenths (two of one fraxis) | 100 | 0, 1, 5, 6 twice as often as 3, 8 | 2, 4, 7, 9 |
| `(0.1X × 0.1Y)²` | 500 | 1, 4, 6, 9 twice as often as 0, 5 | 2, 3, 7, 8 |
| four tenths, three of one fraxis | 1,000 | 0 nearly half the time; 4, 5, 6; rarely 1, 9 | 2, 3, 7, 8 |
| five tenths (3+2 or 4+1) | 10,000 | 0 and 5 four times as often as 1 and 6 | 2, 3, 4, 7, 8, 9 |

For three tenths the centre coefficient is a triangular number, and triangular
numbers never end in 2, 4, 7 or 9. The other rows are exact counts; a general
law for which digits survive is open.

## 4. Snapping happens in stages

- The plain fuzzy product reveals the last digit of the depth.
- A three-tenth product has 100 phases, so one cell (ten possible values)
  cannot fix it. It reveals the last two digits.
- Each longer product reads further digits (the period theorem in the
  manuscript).

The complete hidden state is therefore the depth read from its last digit
backwards, without end. Each observation of a longer product pins down more
of it.

## 5. The Y tenth is the X tenth seen from the far end

With equal cascade lengths n, the grid of `0.1Y` is the grid of `0.1X` slid n
steps down the anti-diagonal with its signs flipped. No carry is needed.

Consequently `0.1X × 0.1Y` is `0.1X × 0.1X` slid the same way. That one-fraxis
square has coefficients 1, −2, 3, −4, … rising to a peak ±n at its last term.
The slide puts the peak at the centre. **The marching digit is that peak**:
the fuzzy number is an ordinary one-fraxis product looked at from the end of
its cascade.

One line, two ends: X fractions sit at one end, Y fractions at the other, and
a mixed product sits at both.

## 6. Nothing in the boundary record can be thrown away

The manuscript asks for the smallest state that still multiplies correctly.
The answer is that there is nothing to remove.

Take any two different mixed expressions built from the two tenths, however
alike they look near the centre. Their difference, multiplied by a suitable
power of ten and a suitable boundary shift (itself built from a tenth), shows
a fixed non-empty pattern at the centre at every large depth.

Example: depths n and n+10 give the same fuzzy phase. Multiply the difference
of the two fuzzy numbers by 100 and by `1 − 10 × 0.1Y`. The result shows −1 at
unity and +1 at (−10, 10).

So any rule that merged the two would have to call a visibly non-empty number
zero. The complete state is the boundary record (one finite grid per power of
the boundary shift) together with the depth's digits.

## Status

| Claim | Status |
|---|---|
| Far-end identity | Proved |
| Uniform digits and one-cell snapping for `0.1X × 0.1Y` | Proved |
| Equal weighting is the only depth-shift-invariant one | Proved |
| Digit counts for the longer products in the table | Exact counts over full cycles |
| A law for the forbidden digits of general products | Open |
| Nothing can be discarded; boundary record is faithful | Proved |

Proofs are in [PROOFS.md](PROOFS.md). The model is
[depth_state.py](depth_state.py); it reuses the period code in
`research/general_products`.

## Reproduce

```bash
python3 -m unittest discover -s research/depth_state -p 'test_*.py' -v
```

Eight test groups pass. They use the Python carry model only; the C++ library
was not run for this study.

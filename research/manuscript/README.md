# MDN manuscript and reproduction guide

## Travelling fronts in multidimensional binary carrying

The [engineer's guide](../../output/pdf/carrying_eight_engineers_guide.pdf)
starts with the numbers written in four cells and follows the carries by hand.
[Editable guide source](carrying_eight_engineers_guide.tex)

The [binary carrying paper](../../output/pdf/travelling_carry_fronts.pdf)
classifies nonnegative origin piles in every binary dimension. In three
directions eight through eleven travel, and twelve starts exponential growth.
The second draft proves that the least peak of any finite traveller is 15,
determines the arrival directions and Gaussian bulk for twelve, and bounds
the distance of every exponentially growing finite seed from each lower
coordinate face. The second draft leaves the leading constant open.

**Before the next revision**, [review the proposed constant and decide whether
to incorporate it](travelling_carry_fronts_audit.md#next-revision).
The manuscript still contains the original bounds.

[LaTeX source](travelling_carry_fronts.tex) ·
[Proofs and numerical certificates](../carry_geometry/README.md) ·
[Manuscript audit](travelling_carry_fronts_audit.md) ·
[Face-retreat proof](../carry_geometry/face_retreat.md)

The first-draft source and PDF, including the decimal fractions appendix,
are preserved together at Git checkpoint `604a497`. For a side-by-side
reading, extract the first PDF into the build directory with these commands.

```bash
mkdir -p build/binary-carry-paper
git show 604a497:output/pdf/travelling_carry_fronts.pdf > build/binary-carry-paper/first-draft.pdf
```

The [minimal cycle and embedded 15](../carry_geometry/minimum.txt) and
[ribbon construction](../carry_geometry/exterior_proof.txt) give additional
examples of finite travelling fronts. The figure commands below use Matplotlib
and NumPy. Both paper figures are included in the repository.

To reproduce the thresholds and compile the paper, run from the repository root
with Python 3 and a LaTeX distribution including the packages in the source.

```bash
python3 research/carry_geometry/carries.py
python3 -m unittest discover -s research/carry_geometry -v
python3 research/carry_geometry/check_cycle.py
python3 research/carry_geometry/exploding_twelve.py
python3 research/carry_geometry/check_face_retreat.py
python3 research/carry_geometry/ribbon_probe.py
mkdir -p build/binary-carry-paper
pdflatex -interaction=nonstopmode -halt-on-error -output-directory=build/binary-carry-paper research/manuscript/travelling_carry_fronts.tex
pdflatex -interaction=nonstopmode -halt-on-error -output-directory=build/binary-carry-paper research/manuscript/travelling_carry_fronts.tex
```

To build the illustrated guide, run the same two LaTeX commands with
`research/manuscript/carrying_eight_engineers_guide.tex` as the input.

## Boundary-sensitive products and periodic carry patterns

David Gaden's [manuscript](../../output/pdf/mdn_carry_dynamics.pdf),
*Boundary-sensitive products and periodic carry patterns in a two-dimensional
radix system*, is a draft for independent proof and novelty review.
The [LaTeX source](mdn_carry_dynamics.tex) is editable and self-contained.

The construction and first C++ numerical application date to around 2000;
the current application began in 2025. The entire grid is one number.
A carry removes ten units at one cell and adds one at each of its two
forward neighbours. Recent AI assistance helped formalize the author's
observations and conjectures and develop proof drafts and exact checks.

The paper's central result is a finite test for the eventual canonical display
period of a product of X and Y tenths at matched cutoffs. It also shows why
limiting digit displays alone are insufficient to determine products. Boundary
terms are retained throughout. No ordinary scalar magnitude is assigned to
either positional shift, and no general arithmetic of arbitrary infinite real
inputs or novelty claim is assumed.

## Reproduce the finite checks

Use the corrected source, rather than the 1.1.2 or older prebuilt packages.
First follow the [standalone backend instructions](../../tests/README.md).
Then, from the repository root, run these tests (Python standard library only):

```bash
python3 -m unittest discover -s research/fuzzy -p 'test_*.py' -v
python3 -m unittest discover -s research/decimal_infinite -p 'test_*.py' -v
python3 -m unittest discover -s research/phase_products -p 'test_*.py' -v
python3 -m unittest discover -s research/general_products -p 'test_*.py' -v
```

Generate the period certificates and run the two native suites used in the
paper (Linux C++ toolchain):

```bash
python3 research/general_products/experiments.py
python3 research/general_products/backend_check.py --library build/fraxis/libmdn.so --work build/research-checks/general --output build/research-checks/general/results.json
python3 research/vector_circle/backend_check.py --library build/fraxis/libmdn.so --work build/research-checks/vector --output build/research-checks/vector/results.json
```

The general-products suite checks 989 native cases and 14,832 exact conditions,
plus 372 large-shift formula checks. The vector/circle suite checks 45 cases
and 4,045 exact conditions. Saved compact results accompany each study;
full grids and explicit carry certificates are regenerated under `--work`.
Paths and library hashes in older saved JSON files record the original run,
not files that a reader must already possess. A new compiler/build may produce
a different binary hash while preserving every checked identity.

The period calculations certify the mathematical criterion without attempting
to materialize grids at enormous predicted periods. Computation supports the
proofs; it is not a substitute for independent review.

## Compile the manuscript

With a standard LaTeX installation, run from the repository root:

```bash
mkdir -p build/manuscript
pdflatex -interaction=nonstopmode -halt-on-error -output-directory=build/manuscript research/manuscript/mdn_carry_dynamics.tex
pdflatex -interaction=nonstopmode -halt-on-error -output-directory=build/manuscript research/manuscript/mdn_carry_dynamics.tex
```

The repository PDF is the reviewed reading copy. A permanent archival release
and a comparison with the closest prior theorems remain work for submission.
Historical notes under `pitfalls/` and `STATE_OF_THE_ART.md` are explicitly
qualified; the manuscript and its current proofs govern the outreach claims.

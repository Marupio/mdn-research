# Multidimensional Numbers

**[The Rest of the Number](../../output/pdf/writing_one_third.pdf)** · [Mathematical notes](../../output/pdf/writing_one_third_notes.pdf)

On graph paper put a 9 in a square and add 1. Erase the ten, put a 1 to its right and another 1 above it. The whole grid still represents ten. What happens if we try to write one third this way?

These are discussion drafts from David Gaden's MDN project, dated 18 December 2026. The results have not been peer reviewed. The computations check particular claims. Priority is open.

## A reading guide

| Question | PDF | Editable source |
|---|---|---|
| How did a question in a theory binder lead to the fractal inside one third? | [The Rest of the Number](../../output/pdf/writing_one_third.pdf) | [Introduction](writing_one_third.tex) |
| Why do division and decimal entry agree at a fixed cell? What happens at a finite boundary? | [Mathematical notes](../../output/pdf/writing_one_third_notes.pdf) | [Notes](writing_one_third_notes.tex) |
| Can two products look identical at every fixed position yet behave differently under multiplication? | [Boundary-sensitive products and periodic carry patterns](../../output/pdf/mdn_carry_dynamics.pdf) | [Carry algebra](mdn_carry_dynamics.tex) |
| Why do seven, eight and twelve behave so differently? | [What happens when you carry eight?](../../output/pdf/carrying_eight_engineers_guide.pdf) | [Engineer's guide](carrying_eight_engineers_guide.tex) |
| Which binary piles stop, travel or grow? Where does the front go? | [Travelling fronts in multidimensional binary carrying](../../output/pdf/travelling_carry_fronts.pdf) | [Binary fronts](travelling_carry_fronts.tex) |
| Must the period-set count exceed a positive power infinitely often? | [Period-set complexity and return times](../../output/pdf/period_set_complexity.pdf) | [Remark 6](period_set_complexity.tex) |
| What can a zero-density set of changes do to the count? | [Period sets of words with sparse departures from periodicity](../../output/pdf/sparse_period_sets.pdf) | [Sparse changes](sparse_period_sets.tex) |
| Which shifts match when we extend the factors of a product together? | [Period sets of finite multidirectional products](../../output/pdf/periods_of_products.pdf) | [Decimal products](periods_of_products.tex) |

For [Remark 6 of Rampersad and Shallit](https://arxiv.org/html/2612.19321v1#S3.SS1), start with the three-page note. Page 1 gives a uniformly recurrent counterexample, page 2 proves a doubling lemma under controlled returns, and page 3 treats automatic words. The other two papers are independent of the proof of the counterexample. The digit sequence that motivated the investigation and the two-prime example are different words.

## Origins and contributions

David Gaden developed the multidirectional carry arithmetic and wrote two generations of the two-dimensional numerical engine. The original work includes addition, subtraction, signed digits for negatives, polymorphism and polymorphic equality, multiplication, division, fractional cascades along a chosen axis (a fraxis), cross-fraxis products and fuzzy numbers. A saved calculation from July 2004 already contains a finite piece of the pattern in one third. Recognition and proof of its fractal structure came later.

Gaden supplied the framework and computational observations and guided the investigation. AI tools helped formalize the arithmetic, derive results, develop arguments, draft the papers and write code for checks and illustrations. In the period-set work AI also proposed the counterexample, the doubling construction and the extension to automatic words. Separate AI reviews challenged those proofs and led to stronger tests. Independent mathematical scrutiny is still needed.

The overview, mathematical notes and engineer's guide share binary examples with the travelling-fronts paper. The specialist paper includes the proofs and additional results on minimum peak mass, arrival directions, distance to a face and Gaussian fluctuations. The [earlier audit](travelling_carry_fronts_audit.md) applies to the [December 5 first version](https://github.com/Marupio/mdn-research/blob/639caea06920bd929c0a738a3d1f1f5138ad1036/output/pdf/travelling_carry_fronts.pdf) only.

## Reproducing the calculations

Run commands from the root of this checkout with Python 3.10 or later. The two period-set programs below use the standard library. Assertions must be enabled.

~~~bash
python3 -B research/period_sets/mdn.py 3 100 --show
python3 -B research/period_sets/review.py
python3 -B research/period_sets/check.py
~~~

The first command lists the six distinct period sets among all 100-letter windows of the three-axis centre sequence. Each reported start is a common term count for the three factors. The [review code](../period_sets/review.py) checks divisibility through length 200, 73 doubling configurations and 76,363 windows for automatic examples. The [second suite](../period_sets/check.py) also checks the sparse constructions and the finite ancestry triangle. These are checks on examples alongside the general proofs.

For the illustrated introduction and the native comparisons, first build the corrected C++ backend as in [tests](../../tests/README.md). Install NumPy, Matplotlib and mpmath in your Python environment. The figure generator uses a C++17 compiler and the Linux shared library. The historical check alone uses standard Python.

~~~bash
python3 -B research/fraction_fractals/check_2004.py
python3 -B research/fraction_fractals/primer_independent_cube.py
python3 -B research/fraction_fractals/make_primer_figures.py
python3 -B research/period_sets/check.py --native
~~~

The [numerical transcription](../fraction_fractals/check_2004.py) includes both 2004 grids. The two saves agree under carrying. Subtracting the modern sixteen-column result leaves a nonzero edge term. The cause is unknown. The [three-dimensional calculation](../fraction_fractals/THIRDS_3D.md) uses Python. The desktop engine implements two dimensions.

For the binary fronts, the [origin calculation](../carry_geometry/README.md) gives a starting example. The following programs also check the minimum travelling cycle, layer 90, slab lifetimes and a family of larger travellers.

~~~bash
python3 -B -m unittest discover -s research/carry_geometry
python3 -B research/carry_geometry/check_cycle.py
python3 -B research/carry_geometry/exploding_twelve.py
python3 -B research/carry_geometry/check_face_retreat.py
python3 -B research/carry_geometry/ribbon_probe.py
~~~

## Building the PDFs

Use a LaTeX installation with pdfLaTeX, TikZ, the TeX Gyre fonts and the packages listed in each source. Run the two primer programs above first to populate build/primer. Both introductory documents share the [layout file](one_third_layout.tex). The other six papers build without generating the primer figures.

~~~bash
mkdir -p build/papers
for name in writing_one_third writing_one_third_notes mdn_carry_dynamics \
            carrying_eight_engineers_guide travelling_carry_fronts \
            period_set_complexity sparse_period_sets periods_of_products
do
    for pass in 1 2
    do
        pdflatex -halt-on-error -interaction=nonstopmode -output-directory=build/papers \
            "research/manuscript/$name.tex" || exit 1
    done
done
~~~

## Additional checks for the two-dimensional product paper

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

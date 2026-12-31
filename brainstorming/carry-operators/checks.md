# Checks, comparisons and limits

[Opening calculation](README.md) · [Design proof](design.md) · [Coarse arithmetic](arithmetic.md) · [Captured output](checks.txt)

## Neighbouring work

Three established ideas meet in this notebook.

* **Moving integer counts.** [Inagaki, Khovanova and Luo](https://arxiv.org/abs/2601.09125) study the same binary move on the nonnegative plane from a power of two at the origin. Their termination argument is a close comparison for the extreme-cell proof here. [Strasser](https://arxiv.org/abs/1707.02281) connects sandpile polynomials with algebraic models. The signed forward rules here do not require a stochastic or dissipative sandpile interpretation.
* **Choosing weights by moments.** This is very close to lattice Boltzmann velocity design. [Karlin and colleagues](https://arxiv.org/abs/0911.5529) discuss one-dimensional lattice admissibility via Gaussian moment constraints. [Spiller and Duenweg](https://arxiv.org/abs/2004.03509) formulate weight selection as a linear system. [Di Nardo and Oliva](https://arxiv.org/abs/1310.4254) treat time-space harmonic polynomials and generalized Hermite polynomials. [Bayer and Friz](https://arxiv.org/abs/1304.4623) give a random-walk interpretation of weak approximation by cubature. Those ideas motivate the pulse and its polynomial tests. Our positional condition ties together the jump, the available cells, the integer packet size and the bit at which changing the stencil first becomes visible.
* **Digits and equality.** [Scheicher, Surer, Thuswaldner and van de Woestijne](https://arxiv.org/abs/1004.3729) study polynomial quotient rings and digit representations with one generating step. The [project's forward completion](../../research/forward_completion/README.md) supplies the binary coefficient chart used to attack the window calculations. The coarse question here retains a specific subset of diagonals and asks for exact integral conversion with partial blocks at the cutoff.

These are focused comparisons from a literature search, including abstracts. I did not establish whether the exact jump classifications, integrality argument or positional delay bounds appear elsewhere. No external proof review or priority claim.

## Reproduce from the checkout root

Use Python 3.10 or later with assertions enabled. The scripts use only the standard library.

~~~sh
python3 brainstorming/carry-operators/experiment.py
python3 brainstorming/carry-operators/design.py
python3 brainstorming/carry-operators/audit.py
~~~

For the optional C++ comparison, the recorded run used the existing local library build.

~~~sh
mkdir -p build/carry-operators
c++ -std=c++17 -O2 -Ilibrary/include brainstorming/carry-operators/native.cpp \
  -Lbuild/qt-foundations/lib -Wl,-rpath,"$PWD/build/qt-foundations/lib" \
  -lmdn -o build/carry-operators/native
python3 brainstorming/carry-operators/experiment.py build/carry-operators/native
~~~

## What was checked

* [experiment.py](experiment.py) keeps sparse signed grids, Euclidean quotients and all boundary counts. It tests the three explicit corrections, the first changed binary layer, the 30-rule edge through layer 59, 100 seeded signed sweeps with reconstruction and polynomial checks, and 117 coarse conversions including 39 products. The polynomial test uses explicit coefficients.
* [native.cpp](native.cpp) compares the complete positive binary normalization of four inputs through the project's Mdn2d addition interface. They are 4, 64, the ordinary six-layer row and its proposed replacement. The native library checks how those inputs look to a **binary** reader. It does not implement the new operators. No library rebuild or changes.
* [design.py](design.py) uses rational interpolation and exact integer repairs. It constructs positive witnesses for all four minimum jumps and checks their moments. Its jump-45 row is a second solution and differs from the one optimized for binary agreement. The scan starts at twice the number of required even powers. The divisibility arguments and the exclusion of jump 3 supply the lower bounds independently of the scan.
* [audit.py](audit.py) independently enumerates every symmetric nonnegative row through jump 6. It checks separately recorded rows for 6, 9 and 45 by moment sums and by eliminating Y to find the first disagreement, without a carry sweep. It enumerates five complete small coarse window images and checks the congruences over full residue periods. For the four algorithmic witnesses it takes the designer's returned rows and recomputes the translated heat tests using the recurrence $H_{a+1}=dH_a-anH_{a-1}$ at three starting positions. This is an independent test of those rows, not a second generator.

The finite checks establish the stated examples. The proofs about all depths, optimality, sufficiently large jumps and convergence of the averaging step need mathematical review. No physical simulation, benchmark of large-packet efficiency or tests on backward axes were attempted.

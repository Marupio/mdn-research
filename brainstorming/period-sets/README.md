# How a rare wrong digit changes the set of periods

**Start with seven letters.** On a row of zeros, move a window past a single 1. Try shifting each window four places and compare only the three positions that still overlap.

~~~text
first window     0 0 0 1 0 0 0       000 matches 000
one step later     0 0 1 0 0 0 0     001 differs from 000
~~~

The first window passes shifts 4, 5 and 6. The second passes 5 and 6. Record **the whole set** for each window. Across an infinite row, how many different sets do we see for length $N$? Call that count $f(N)$. Ignore shifts 0 and $N$. A **border** of length $b$ means the first and last $b$ letters match, so the corresponding shift is $N-b$.

Our original row comes from decimal multiplication. Every time we add one term to **each** of three directional tenths, we form the new finite product and read one digit at $(-1,-1,-1)$. Most of these letters are the last digit of the square of the common term count. Infinitely many differ. A shift divisible by ten aligns the predicted squares, and a single error at the edge of a long clean stretch can reveal exactly how far the window has moved. **For this word that already forces linear growth at every large length.**

## Where the arithmetic led

[Remark 6 in Rampersad and Shallit](https://arxiv.org/html/2612.19321v1#S3.SS1) asks if every aperiodic word beats some positive power of $N$ infinitely often. **The answer appears to be no as written and yes with the linear recurrence hypothesis of the preceding corollary.** In the latter case every block of length $s$ is guaranteed to reappear within a distance proportional to $s$. Uniform recurrence alone allows the distance bound to grow much faster.

Here is the distinction in one calculation. Write two lights at integer $i$. Count the factors of 2 and 3 in it, lighting each lamp for an odd count. The pair is one letter. At position 4 the letter is 00 and at 10 it is 10. Adding six always flips the first light at positions $4,12,20,\ldots$. Every eight-letter comparison at that shift must therefore fail. Other shifts have their own regularly spaced witnesses. A long match requires the shift to contain **both** a large power of 2 and a large power of 3.

Now compare two different shifts that work somewhere at the same window length, even in different windows. If both overlaps are at least $b$, their difference inherits both divisibilities. It must exceed $b^2/36$. So the list of possible overlap lengths across **all windows** grows at least quadratically from one large entry to the next. Only about $\log_2\log_2 N$ entries can fit. Even counting every subset gives just $O(\log N)$ sets. Yet the word never settles to a period. At length 100 its exact possible shifts are 96, 98 and 99, and the five sets are the empty set, the three singletons and $\{96,99\}$.

The [18 December review of the Remark 6 proofs](REVIEW.md) reports three fresh AI audits, a test coverage gap, stronger checks and a slightly improved doubling bound. These are research drafts awaiting independent human review. Novelty is unestablished.

| Start here for… | Result |
|---|---|
| [The open question and its two readings](remark6.md) | Quadratic recurrence allows a counterexample. A doubling argument gives a power lower bound infinitely often for linear recurrence and a corollary for every aperiodic automatic word. |
| [A slower binary example](binary.md) | Explicit uniformly recurrent word with $f(N)=O(2^{\log_2^* N})$, plus an independent short route via Beck. |
| [Sparse departures from periodicity](sparse.md) | Density-zero changes force peaks above $N/(\log N)^{1+\epsilon}$ for every $\epsilon>0$. Examples show why linear peaks and an all-length rate each need extra hypotheses. |
| [Two directions, ten factors](displays.md) | Ellipsis's formula holds on the entire limiting display word and on a fixed 45-cell reading from the first finite input. |
| [Three directions and all decimal dimensions](centres.md) | Proof of the proposed linear bound, exact finite calculation for any length, dimension reduction and the six sets at length 100. |
| [Four directions](four.md) | At $10\cdot5^k$ the count is $F_{k+3}-1$. The proof identifies every possible set. |
| [Prior work and the paper decision](sources.md) | Credits, overlaps, research scope and suggested private wording for Professor Rampersad. |

## Reproduce the checks

From this directory, use Python 3.10 or later. No extra Python packages are required for the calculations. The project checkout supplies the existing triple-product comparison.

~~~bash
python3 -B mdn.py 3 100 --show
python3 -B mdn.py 4 250 --show
python3 -B check.py
python3 -B check.py --native
~~~

The first two commands report the number of period sets and one starting **term count** per tuple of shifts. An empty tuple means no successful nontrivial shift. The witness need not be the first. Work for a single length is quadratic in that length with the present implementation. The final command adds the existing two-dimensional C++ backend, requiring g++ and the project's build/fraxis/libmdn.so. It compiles only a temporary probe. The proof certificates never build grids hundreds of millions of cells long.

**Checked locally with the native option.** All assertions passed. The tests include 570 plane congruences with degree bounds, 36 direct finite convolutions, 540 native triangle digits, direct small multidimensional grids, the existing triple product through 10, a separate Franel calculation through 444, every proposed slide length 20–500 and all predicted four-axis sets through $k=4$ by weight reduction. For the general results they check exact two-light languages at selected lengths through 200, reserved binary classes through bit 256, 48 small doubling configurations, 11,958 finite packing inequalities and both coloured gap constructions on 1,024 markers. These checks can expose mistakes in the arguments. They do not certify the infinite theorems independently.

**Still open here.** A compact all-length formula or sharp limiting constants for three axes, the full growth envelope for four axes, and optimal lower bounds in terms of a general recurrence function. The claims for arbitrary dimensions are about one centre digit with one matched factor per axis in decimal. Other radices, arbitrary multiplicities and unrestricted whole-grid observations have not been classified.

# Walk of 16 December 2026

Work locally. Preserve the other notebooks and the uncommitted introduction.

1. Started with the existing decimal input and multiply probe on 0.37 × 0.24 at depth 1 and 0.314 × 0.159 at depth 2. Read the complete outside edges. Determine how much of each factor survives exposure of a cross product. Look for an ambiguity and an exact inverse.
2. Find a use for information that a one-dimensional reading cannot carry. Compare with a familiar physical or numerical operation. Give a test that could rule it out.
3. Check the closest established tools, keep exact scripts, and leave a short handoff.

## Early results

For decimal products a complete edge gives the opposite word times one final digit. Both give at most nine trials immediately. With both counts at least two, two coefficients from each side give a mod-100 argument bounding the total by four. At one term each, separate ordinary polynomial roots. Nine native checks and two-digit enumeration passed. A pair of equal edges need not mean equal products.

For the split process, found an exact recovery map from selected bits. At width eight, ten injection sites, all 1,024 histories gave distinct triangular samples in each of five windows. A simpler guess, storing the low 1, 2, 3 and 4 bits, yielded just 64 distinct results in each window. Storing digits by *layer* matters. Next check the determinant criterion and the application to erasures and corrupted sites.

## Closing record

* The 175 possible sets of last-digit pairs give a five-pair edge bound and a single obstruction to four. The second coefficient removes the obstruction. Tested signed spare-axis recovery and the explicit difference of -13Z.
* The snapshot strip test passed for all widths to 24 and primes 2, 3, 5, 7. Multiplication of snapshot polynomials agreed with the older forward-window implementation. One sensor eventually suffices with an exponential wait.
* Narrowed the fixed-mask proof during review. The general necessity uses a deadline at each bit level. Two three-site placements can defer the earliest bit. Independent exhaustive search still rules out a common six-bit mask across the six placements at width eight.
* Verified parity access for small examples. Four residual bits give a gap between first information and certainty. Direct enumeration at 16 sources and 32 sites gave success rates 1/2, 5/8, 3/4, 1 for the proposed placements.
* The interactive notebook was run locally in headless Chromium. Its small example enumerates all histories, independently of the analytic solvers. Desktop and narrow layouts were inspected. The switch to step eight, alternative matching input, exact reading, reset, toggles and position/policy changes were exercised.
* No unanswered decision blocks the work. Further questions and commands are in README.md. No builds of the GUI, edits to the existing research, commits, outside review or publication.

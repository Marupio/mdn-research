# Supper walk

* Start with steady heat on a line of equally spaced sites. Keep two endpoint grids fixed. Change the two coefficients 1,1 to the two one-step grids X,Y. Their sum still carries to 2. No positivity assumption.
* Check the three-link case directly, seek a general compatibility test, then try a chain with reversed links. Track how a finite cutoff affects the test.
* Compare with classical difference equations and related work. Keep exact checks separate from the proofs. Build a small way to try the example if it helps. No commit or remote change.

The project sweep rejected all four possible interior origin choices for the straight three-link chain with endpoint one. For endpoint X² + XY + Y² the two local residuals vanished, including the tails. Reversing weights turns the sequence of drops into a walk on a single layer. The visit counts give the admissible endpoint generator. Predicted three cases at eight links, span three and endpoint eight. Test for a finite polynomial, for an infinite-only solution and for failure. Verify minimality. The first exploratory enumeration included an extra power of two in the binomial transform, immediately exposed by the missing one-step case and corrected.

Eight links verified by carrying and chart algebra. The paths 01212123, 01212323, 01232323 yield 8, 8 + 4X(X−1), 8(1−X+X²). Each transition swaps one adjacent pair. A closed settled digit formula for 1/(1−X+X²) agrees with the rational expression by symbolic cancellation. The first 127 switch words (through 7 links) suggest no earlier infinite-only case. Derived a candidate sharp bound for how late an incompatible integer endpoint can fail. Seek an independent finite test using only local equations, including the delayed family D = 2^(r−1)(2+X^(r−1)).

The direct modular solver for the site equations agreed in 9,088 comparisons plus 30 checks on the delayed family. The native C++ library agreed on 20 sites. The HTML sandbox ran through the 128 words and all nine site grids for each solvable word at depth 12 in Chromium. Browser harness and logs are in build/heat-chain. Next record proofs, test the sharp upper bound beyond the special family and examine what changes under symmetric edge conductances.

Correction to the early shortest-case language. Eight links is minimal with gap equal to length, while six suffice if the gap can change. Integer criteria and the sharp failure bound are in proof.md and deadline.md. Checked sharp examples at m=0 through 8 via the local solver. A physical interpretation with one reciprocal monomial per link passed 456 checks. The four-bracket puzzle in brackets.md was checked by two exhaustive programs covering all 91,392 directed four-cube paths and the 600 candidate projections. Avoid exhaustive five-cube enumeration given its cost. Next verify sources and the readable handoff.

The primary example, proofs, interactive experiment and comparison notes are in place. For a distribution question take N=2^m links, endpoint gap N, each switch independently fair. Prediction before counting more lengths: finite probability has log cost N/(2m), total solvability probability has log cost pi^2 N/(2m^2). Use confined walks and explicit counts, with no five-bracket Gray enumeration.

Independent exact counting through 16 links matches the grouped method. For 64 links the grouped count gives 161,133,954,594,272 finite out of 1,727,668,727,693,466 feasible. The max-entropy shape suggests a stronger result than the probabilities alone. Test a constructive family that approximates the squared sine eigenvector under the carry congruences. Prove concentration via the spectral gap.

The random-line argument is in chance.md. Exact visits for 64 links and the asymptotic reference curves are plotted separately. The narrowing-span construction gives integer-feasible nearly optimal counts. To make the conditioning claim directly measurable without huge enumeration, hold the number of factors of 2 fixed and lengthen by odd multiples. For exactly three factors of 2 the predicted acceptance among full-span walks is one quarter, with limiting heights proportional to 1, φ², φ², 1.

The fixed-span residue and Fibonacci counts matched the direct recurrence for all 33 N=8 mod 16 through N=520. New dynamic question. Add the local imbalance at each tick with fixed endpoints and zero interior. Prediction before computing: a cold start never relaxes, even when a unique balance exists. But one grid at the site beside the right endpoint, tick 15, through layer 16 inclusive, should distinguish all 128 words. Words first differing h switches from the right should first differ on layer 4+2h. At tick 16 the entire line should look cold through layer 7. Verify direct signed sweeps and the clock, then compare with inverse Jacobi literature.

Transient check succeeded. A single grid at tick 15 distinguishes all 128 words. Better, the same seven fixed positions (h,h+4) suffice, independently of switch pattern. At tick 13 the whole grid through layer 16 works but those positions give only 40 readings. Predicted exact diagonal timing condition from binomial parity. Verified all 8,128 pairs at tick 15 and smaller cases with other endpoints. Add an independent chart implementation and a single-grid experiment.

At cutoff through layer 16 all signed one-direction readings at every tick resolve five nearest switches, versus the full seven from a diagonal. The first scalar prototype sampled one site too far in because of a missing endpoint in a temporary list. Fixed and cross-checked 102,400 observations against the actual finite grid. New connection to the circle time convention: t=2^k−1 approaches −1. Verify that its limit is a continued fraction whose single diagonal recovers arbitrary half-line data. Keep the changed equation explicit.

## Handoff

Start with [the seven digits](echo.html), or [two swaps](line.html) for the steady problem. [README](README.md) links the optional branches. No external communication, library edits or commits. All notes and programs live together in this new directory.

The clock calculation and the predecessor agree on the first full-state return to the predecessor window at tick 8191 in the depth-17 examples. The seven cells already carry all the information at tick 15, with a different encoding. The two browser checks ran at 360 and 1060 pixels, including all 128 predecessor views. The final reproduction commands are in checks.md, console output in checks.txt. Temporary harnesses and screenshots are under build/heat-chain.

Open review priorities are the shortest-walk argument in echo.md, the uniform failure bound in deadline.md and the conditioning proof in chance.md. Research priority is unsettled. The observed counts stand independently of the asymptotic prediction. Direct five-bracket enumeration is parked for cost. No user decision is needed to use the examples.

Review added checks across two full timing periods at each length 1–7 and 120 extra endpoint cases. No mismatches. The previous split-field work had known dynamics and unknown inputs. Here the unknowns are switch settings. Comparison added to echo.md.

The endpoint audit covers 30,720 four-layer cases with full-grid gaps and a separate modular solve. The exact count of compatible gap windows was added to proof.md. Timing, feasibility, source and link checks complete.

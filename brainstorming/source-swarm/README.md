# What can the boundary tell us about a source?

[Start with the illustrated guide](walk.html) · [Jump to the source example](walk.html#source)

Think of a steady temperature problem. A known source and known boundary values can determine the interior. Now reverse the question. We know the field at the boundary. Could a source be present even when the readings are exactly those of an empty field?

In this formal grid version, **one source unit at unity has to show, but two can hide forever**. Only three boundary bits are needed to learn whether the number of units there is odd or even.

## A small example with three distinct objects

1. The **field** F is one signed grid. The position XYZ means one step in each direction.
2. The **observations** are the three unity planes of F, each a two-direction grid. The XY plane, for example, retains the cells with zero Z steps.
3. The **source** Q is another whole grid, computed from the field by the negative of the [symmetric Laplacian](../calculus-swarm/boundary/README.md). A source position is an index of a polynomial term. No particle or physical heater has been assigned that spatial location.

A binary carry sends two units to one on each forward neighbour, so X+Y+Z=2. Use finite signed grids with nonnegative exponents. Except for the explicit window experiments, readings include the entire face. To compute Q, add the three mixed second derivatives and subtract the three pure second derivatives. The combination respects the carry because it is minus one half the sum of the squares of the three pairwise derivative differences.

| Field | Source calculation | Face observations |
|---|---|---|
| 0 | 0 | Empty |
| XY | Removing X and Y leaves 1 | XY appears on the plane without Z |
| XYZ | Removing each unlike pair gives Z + X + Y = 2 | Empty |
| XY − XYZ | 1 − 2 = −1 | Identical to those of XY |

Each of these examples has no repeated letter in a term, so the pure second derivatives vanish. No finite resolution issue is involved. This is compatible with the earlier uniqueness result because that result required the two sources to agree.

**A three-bit instrument.** Read the settled digit at XY, YZ and ZX on their respective planes. Add the three bits modulo two. This gives the origin digit of Q for *any* field. Indeed the pure second derivatives of layer two contribute even counts to unity. Each mixed term contributes its own digit once. A derivative lowers degree by two at most, so nothing from layer three or higher can change the result. One may settle the field first because the operator respects whole-grid equality, keeping the outgoing boundary. Under the promise of a constant source, these readings give its parity. Adding any integer multiple of XYZ to F changes the source by twice that integer without changing one face. Even all three complete faces cannot determine more of the constant.

## Results from the scouts

* **[A source concentrated in one cell](cells/README.md).** Pick an address for all copies before carrying. Only seven addresses admit any nonzero multiplicity hidden behind three blank faces. The minimum copy counts are 2 at unity, 12 at XYZ, 1,680 at X²Y²Z² and at each permutation of X⁴YZ, and 3,153,150 at X⁴Y⁴Z⁴. At those addresses exactly the multiples of the indicated count hide. Some other sources cannot occur at all in the finite integer model.
* **[Unknown source shape](inverse/README.md).** For an attainable source of the form c + aX + bY after eliminating Z, all faces fix a and b and fix the parity of c. The note gives a finite decision method for arbitrary degrees, and the exact list of independent symmetric signals over rational coefficients.
* **[Add a wall derivative](flux/README.md).** In the first example the inward derivative at the X face reads 2YZ, so it distinguishes XYZ from zero. Given the full field readings on all faces, a weighted derivative reading on one face detects any nonzero source that has a nonnegative display. With a single occupied source position promised, all three face and slope readings suffice to recover the position and multiplicity. Without that promise a one-cell and a three-cell source can agree on every field and slope reading.

This last argument uses the classical idea of [Green’s second identity](https://mathweb.ucsd.edu/~lni/math110/7.1.pdf#page=3). Here the proof uses factorial weights on signed cell counts, derived to respect the carry. The new questions are the integer divisibility, identifiability and cutoff consequences for this model. The results do not establish a physical heat law, accuracy advantage or novelty.

## What was checked

Three independent scouts studied cell sources, general source recovery and flux. I recorded the [initial prediction](prediction.md), derived the three-bit measurement, and independently solved the reduced source equations in one matrix. A fourth agent reviewed the arguments, recovered the five distinct position types by a separate solve and flagged two distinctions. Existence of a source differs from whether it can hide. Also the full normal derivative must be formed before reducing the face. I filled a missing residue case (0,2,2) in the scout's necessity proof. General proofs remain open to specialist review. The agents used the session's model. Per-agent monetary cost was unavailable.

Run from the repository root with Python 3, SymPy and assertions enabled.

~~~sh
python3 -B brainstorming/source-swarm/audit.py
python3 -B brainstorming/source-swarm/cells/check.py
python3 -B brainstorming/source-swarm/inverse/check.py
python3 -B brainstorming/source-swarm/flux/check.py
~~~

* The independent matrix solve used the general degree bound and both unconstrained shifts, without importing any witnesses or the recurrence. It recovered the seven positions and multipliers among 455 ordered cells through degree 12. The parity test passed on all 1,024 three-layer windows and on carried versions of each.
* The certificate checker differentiated each explicit witness in three directions and screened 1,771 sorted triples with each exponent up to 20. The inverse check tested symmetric ranks through degree 14. Flux checks covered Green's identity examples, 165 single cells and ten delayed signals.
* The available native library handles two directions. I repeated the 136 native turn cases and 20 native site checks, plus all 1,024 four-layer turn windows and 9,088 line feasibility comparisons. I exercised all six chapters in Chromium at 360 and 1,050 pixels. The three-direction calculations use exact Python code.

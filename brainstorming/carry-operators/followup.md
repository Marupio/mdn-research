# Checks for the two follow-up results

[Short version](start.md) · [Four counters](four.md) · [Jump recipe](pairs.md) · [Proof for review](law.md) · [Run output](followup.txt)

The four-counter answer was found twice. The jump recipe was attacked with a calculation that uses neither the odd-pair formula nor the interpolation routine to decide whether a denominator fails.

## Reproduce

From the checkout root with Python 3.10 or later and assertions enabled, run

~~~sh
python3 brainstorming/carry-operators/four.py
python3 brainstorming/carry-operators/packets.py
python3 brainstorming/carry-operators/attack.py
~~~

* [four.py](four.py) forms every unordered pair with repetitions from all 434 nonorigin forward cells through layer 28. It combines pairs with opposite heat scores and deduplicates the resulting four-cell multisets. There is exactly one. The original signed sweep reconstructs the input and checks the heat scores through degree five on four inputs at eight cutoffs, including a negative count and untouched input beyond the window. A first cutoff at 150 did not settle the 1,024-counter case. Keeping the remainder and checking with a second algorithm identified layer 420 as the last occupied one.
* [attack.py](attack.py) independently solves the four-counter problem. Sort the four sideways displacements and choose the first three. Zero sum fixes the fourth. Their sum of squares must equal the sum of layers, at most 112. Fix the inner two layers and use the second and third scores to solve for the other two. The only singular case has four equal displacements, necessarily zero, incompatible with strictly positive layers. Check the fourth score independently. A simultaneous positive firing calculation agrees with the forward sweep on total moves, total mass, occupied cells and last occupied layer at 1,024. Neither new operator is implemented in the C++ library.
* [packets.py](packets.py) computes the odd-pair multiples. It also samples a finite Gaussian in decimal arithmetic and then uses exact rational interpolation from [design.py](design.py) to repair the central counts. The finite calculation needs no assumption on the precision of the proposal because the final row is checked directly. At jumps 315 and 630 it matches through power eight, and at 1,575 through power ten. The second test script sums the full integer rows at every power required and one additional odd power.
* The divisibility test in [attack.py](attack.py) expands falling factorials and computes their exact target expectations. It checks for odd denominators after dividing by the factorial. There are 16,000 comparisons at jumps 1 through 1,000 for even degrees 2 through 32. Another 900 probe allowed jumps and divisors of the predicted multiple through degree 80. These test the arithmetic obstruction. The all-order positivity argument is a proof for review. No vast rows were generated for powers above ten.
* The earlier [native comparisons and checks](checks.md) were rerun with unchanged output. The two searches and additional arithmetic checks are independent implementations in this notebook. There has been no independent human proof review.

## Mathematical context

The [earlier literature notes](checks.md) cover directed chip-firing, lattice Boltzmann velocity design and heat polynomials. Two more familiar tools enter the general jump argument.

* [Cahen and Chabert, *What You Should Know About Integer-Valued Polynomials*](https://doi.org/10.4169/amer.math.monthly.123.4.311) survey polynomials taking integers to integers, binomial bases and related derivative conditions. Here the quantity tested is the expected value under the specified Gaussian moments after multiplying by the allowed packet size.
* [Trefethen and Weideman, *The Exponentially Convergent Trapezoidal Rule*](https://doi.org/10.1137/130932132) discuss why evenly spaced samples can integrate analytic functions so accurately, including on the real line. The application here needs enough accuracy to change a few **integer counts** without making a cell empty.

I have no priority assessment for the specific divisibility law, the Gaussian repair argument under these constraints or the four-counter minimum. A useful review would check the first bad denominator under exponentiation, the uniform positivity bound and whether a comparable result already exists for exact Gaussian quadrature with integer weights.

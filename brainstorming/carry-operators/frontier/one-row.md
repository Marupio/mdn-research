# Change one diagonal and choose the accuracy

[**Move eight counters offline**](one-row.html) · [Short introduction](README.md) · [General design argument](extension.md) · [The measurement](accuracy.md) · [Run output](single.txt)

**Can we give an MDN a higher order of accuracy by moving counters sideways?** For a particular heat-flow measurement the answer appears to be yes. We can keep the base, the reach and even the number of counters landing on every diagonal exactly the same.

## Try one move

Put 90 counters at the origin. Carry once. The following rows **all stay on the grid together**. Each row lists cells on one diagonal from the up end to the right end. A 9 is nine counters stacked at one cell. Each row is two sideways steps per cell, since taking one more right step also means one fewer up step.

~~~text
                0                   original cell after carrying
              1   1                 diagonal 1
            0   0   0
          1   1   1   1
        0   9   0   9   0
      1   0   0   0   0   1         diagonal 5
    2   0  24  12  24   0   2       diagonal 6
~~~

The first five diagonals receive 26 counters. The last receives the remaining 64. All are legal digits in base 90. Use exactly this same move at any cell with a group of 90, leaving any remainder there.

Now make two more carry rules. **Change only the bottom line.** The column labels give sideways distances with signs. Each line is a separate choice.

| Rule | −6 | −4 | −2 | 0 | 2 | 4 | 6 |
|---|---:|---:|---:|---:|---:|---:|---:|
| A | 2 | 1 | 20 | 18 | 20 | 1 | 2 |
| B | 1 | 6 | 9 | 32 | 9 | 6 | 1 |
| C, as drawn | 2 | 0 | 24 | 12 | 24 | 0 | 2 |

Check A against C. Take four from each stack of 24. Put six in the middle and one on each of the two empty cells. Did that change the spread?

* The eight removed each stood two units from the centre. Their squared distances added up to $8\times2^2=32$.
* The two outer additions stand four units away. Their squared distances also add up to $2\times4^2=32$. The six in the middle contribute zero.
* Try **fourth** powers. We removed $8\times2^4=128$ and added $2\times4^4=512$. The difference is **384**.

So A and C look identical to a width measurement. A more sensitive measurement can tell them apart. B agrees with C even on fourth powers, but differs at sixth powers.

## Does that survive a whole calculation?

Start a fresh grid with 262,144 counters, use one rule everywhere and let every digit settle. Now start again with eight times as many, 2,097,152. Plot the finer grid with half the sideways spacing and a quarter of the spacing between layers. [Here is why](size.md). Use the same three heat-flow averages of the finished digits in each case. The reported error is the largest absolute departure from the initial averages with [fixed normalizations](accuracy.md#one-error-measure-for-every-rule).

| Last row | Error reduction | What halving the spacing predicts |
|---|---:|---:|
| A | 3.93× | 4× at second order |
| B | 15.80× | 16× at fourth order |
| C | 62.85× | 64× at sixth order |

[Every resolution](single.txt) · [Raw integer data](one-row.txt). At 64 counters no group of 90 moves, so that case has zero error and no useful ratio. All totals were formed with integer arithmetic before scaling. A reported error below $10^{-15}$ is meaningful here.

There is a smaller comparison too. With **24 counters** we kept every diagonal's total fixed at 2, 0, 4, 0, 2, 16. Changing the sideways allocation on diagonals 3 and 6 gave reductions of **3.99×, 15.97× and 63.69×**. [Results](comparison.txt) and [exact rules](errors.py).

## What we can claim

The finished MDNs are exact. The error belongs to a question we ask about them. How closely do the final counters reproduce certain averages that a diffusing heat pulse would preserve? These tests do not establish pointwise convergence of a computed temperature field.

All three base-90 rules can be translated into ordinary base-90 addition and multiplication at **every finite precision**. Each puts one counter to the right and one above on the first diagonal. This makes the [translation reversible](arithmetic.md#a-general-test-using-just-the-first-two-cells). The conversion moves digits around. It need not preserve the heat measurements.

## The short derivation

The changes from C to A and from C to B are familiar finite differences, respectively
$$
(0,1,-4,6,-4,1,0),\qquad (-1,6,-15,20,-15,6,-1).
$$
At fixed layer a heat polynomial $H_j(d,n)$ is monic of degree $j$ in $d$. The fourth difference kills degrees below four and returns $2^4\,4!=384$ on degree four. The negative sixth difference returns $-2^6\,6!=-46,080$ on degree six and vanishes below it. The spacing is two. These signed lists describe transfers of existing counters. Every actual destination count stays nonnegative.

C was built by superposing the [24-counter design](front.md) and a [66-counter witness](circuits.txt) for the sixth-degree tests. Direct [substitution](prefix.txt) gives zeros through degree seven and $-2,039,712$ at degree eight. Thus the first nonzero degrees are 4, 6 and 8. The [growth and error argument](accuracy.md#why-it-works) subtracts two powers of the spacing over a whole sweep. It gives sharp orders 2, 4 and 6 for the stated error. This proof argument needs review.

The question that follows is whether the same trick will work for **any chosen finite order**. [The proposed construction](extension.md) allows even the nearby cells to be specified in advance.

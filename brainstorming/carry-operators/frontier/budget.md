# Add up the distances travelled

[Start with the checkerboard](README.md) · [How short can a move be?](front.md) · [Integer checks](budget.py)

Send four counters to the first diagonal, two to the second and one to the fourth. That is the [seven-counter move](front.md). The counters travel a total of $4+4+4=12$ layers. The checkerboard sends two to layer one, four to layer three and two to layer five. Total $2+12+10=24$.

**Every carry that passes the two heat tests has to spend a multiple of 12 layers in total.** This holds even if we drop symmetry, allow arbitrary packet sizes and let the counters travel as far as we like. Every positive multiple is possible by taking copies of the seven-counter move. The copies define one larger packet with larger digit capacity.

## A hand check

For each destination write $d$ for right steps minus up steps and $n$ for their sum. Count repeated destinations separately. Put $a=d^2-n$. This is even because $n$ and $d$ have the same parity. The second and fourth heat scores demand
$$
\sum a=0,\qquad 3\sum a^2=2\sum d^4.
$$
The integers $a/2$ add to zero. Their squares therefore add to an even integer since squaring preserves parity. So $\sum a^2$ is divisible by eight and $\sum d^4$ by twelve. Now $d^4-d^2$ is divisible by three and four for every integer $d$. Hence $\sum n=\sum d^2$ is a multiple of twelve.

## Higher tests

Use all [heat scores](accuracy.md) from degree 1 up to $m$. Fix the scores, but allow the packet size and the last layer to vary. Here are exact divisors from a finite certificate calculation. Each divides the total distance of every permitted carry. Conversely **all sufficiently large multiples** of each divisor are achievable with positive integer counters. The argument below does not predict the first achievable multiple.

| Highest degree $m$ | Required divisor | Least common multiple of 1 through $m$ |
|---:|---:|---:|
| 2 | 2 | 2 |
| 4 | 12 | 12 |
| 6 | 60 | 60 |
| 8 | 840 | 840 |
| 10 | 2,520 | 2,520 |
| 12 | 27,720 | 27,720 |
| 14 | 360,360 | 360,360 |
| 16 | **360,360** | 720,720 |
| 18 | 6,126,120 | 12,252,240 |
| 20 | 116,396,280 | 232,792,560 |

The tempting rule in the last column breaks at degree sixteen. This is a different question from fixing a single jump and insisting on $2^n$ counters, as in [the earlier jump law](../law.md).

### Why a finite test covers arbitrarily distant destinations

At each destination $(i,j)$ form the integer vector $V=(n,H_1,\ldots,H_m)$ with $n=i+j$ and $d=i-j$. Each component is a polynomial in $i,j$ of total degree at most $m$. Any such polynomial has the finite forward difference expansion
$$
P(i,j)=\sum_{a+b\le m}\binom ia\binom jb\,\Delta_i^a\Delta_j^b P(0,0).
$$
Indeed expanding each shift as identity plus forward difference gives this formula and differences above degree $m$ vanish. Every vector is thus an integer combination of vectors through layer $m$. The origin vector is zero.

[The program](budget.py) uses integer column elimination on just those vectors. It supplies two certificates per degree, checked by a separate formula for the scores.

* An integer combination of the vectors equals $(g,0,\ldots,0)$. Its coefficients may be negative.
* A rational linear form with first coefficient $1/g$ is integer on every one of those vectors. The difference formula makes it integer everywhere. On a carry whose heat scores all vanish it gives the total distance divided by $g$.

These two checks settle the exact common divisor for **signed** combinations. [Output](budget.txt) gives degree, $g$, the comparison column and the largest bit length among the signed coefficients.

### Why the signed calculation applies to positive counters

Here is a proposed argument for any fixed degree. Drop the first component of $V$ temporarily and call the remaining vector the score. The scores of a finite selection of destinations positively span the entire score space. To see this, take any nonzero real linear combination of the scores. Let $k$ be its highest degree. Choose large $n$ and $d$ with the required parity and $d/\sqrt n\to x$. Dividing by $n^{k/2}$ leaves the leading coefficient times $H_k(x,1)$. This polynomial takes both signs. It is monic and its standard Gaussian mean is zero, by averaging the generating series $\exp(ux-u^2/2)$. Either sign is therefore obtainable at a finite destination.

On the unit sphere of linear combinations, strict negativity at any one destination is an open condition. Compactness gives a finite collection of destinations such that every combination is negative somewhere in the collection. The convex hull of their scores must contain zero in its interior, since otherwise a separating or supporting plane would contradict this property. Hence any vector can be cancelled by a nonnegative combination of the selected scores. For a rational target the coefficients can be chosen rational by reducing to linearly independent columns and solving the resulting linear equations.

Take the signed witness $J$ above. Place enough positive counters at each negative position to cancel its deficit. Cancel the resulting scores using the finite collection, then multiply the whole correction by a common denominator. The resulting nonnegative packet $P$ has zero scores and covers all deficits of $J$. One may add an extra nonempty zero-score packet to ensure both $P$ and $P+J$ are nonempty, using the same cancellation argument on one positive counter. Their distances are $Ag$ and $(A+1)g$ for some positive integer $A$. All integers at least $A(A-1)$ are nonnegative combinations of $A,A+1$, by division with remainder by $A$. This gives the assertion for all sufficiently large multiples using a fixed finite set of destinations.

This part is a proof for review. The code verifies the two finite certificates, and does not construct these potentially very large positive packets.

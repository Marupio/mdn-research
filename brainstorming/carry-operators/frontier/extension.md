# Can we choose the nearby cells first?

[Change just one diagonal](one-row.md) · [Divisibility of the distance](budget.md) · [How to translate](arithmetic.md)

Put one counter immediately to the right and one immediately above, just like the familiar carry. Leave the next three diagonals empty. Can we fill more distant cells so that the carry preserves six heat measurements? Ten? A hundred?

**Proposed answer.** We can specify any finite number of those measurements and any fixed nonnegative integer pattern on any finite number of initial diagonals. Every sufficiently large radix admits a conservative carry with exactly that beginning. The distant destinations can all lie in one fixed finite region, independent of the radix. A symmetric beginning can have a symmetric continuation.

There is a further choice. For the same radix and the same number of counters going to each diagonal, we can select **any of a prescribed finite list of even orders of accuracy** by reallocating counters along just one distant diagonal. We may even choose the sign of the first error. [Three actual rules](one-row.md) show how this works at radix 90.

This is an existence argument for review. The threshold can depend very badly on the chosen pattern and accuracy. It does not promise an economical implementation or arbitrarily high order while holding a small radix fixed.

[An executable construction](extension.py) generated and checked [48 rules](extension.txt) for three prescriptions. These include the opening pattern through degree six, an asymmetric pattern through four and a symmetric one through eight. For the opening example this conservative recipe gives a sufficient base of about $3.2\times10^{22}$. It stores counts as integers and verifies the stencil without firing that many counters. The threshold is not a lower bound. The practical [90-counter example](one-row.md) was designed separately.

## A decimal example

Spend ten counters. Require exactly one at each immediate neighbour and reflection symmetry. Pass the second and fourth heat tests at every position. How far do we need to go?

There are just two solutions through diagonal eight. Here are all the nonzero landings. A pair such as $(3,1),(1,3)$ gets the listed count **at each** position.

| Right and up steps | A | B |
|---|---:|---:|
| (1,0), (0,1) | 1 | 1 |
| (2,0), (0,2) | 1 | 0 |
| (1,1) | 1 | 0 |
| (3,0), (0,3) | 1 | 1 |
| (3,1), (1,3) | 0 | 2 |
| (2,2) | 0 | 1 |
| (3,3) | 1 | 0 |
| (5,3), (3,5) | 1 | 0 |
| (4,4) | 0 | 1 |

Both rules can be translated to ordinary base ten at every window. Both need eight diagonals. If we waive symmetry, four solutions with those same immediate neighbours exist through diagonal six and none through five. If we allow a different but invertible first layer there are two through five. None of the eight [shortest decimal designs](front.md) through four is invertible in that sense.

The sixth heat errors of A and B are $+1656$ and $-3864$. Seven copies of A plus three of B therefore cancel even that error. This gives a **base-100** rule, with a catch. The first layer now carries 10 and 10. The [first-layer test](arithmetic.md#a-general-test-using-just-the-first-two-cells) fails at base 100. Improving the heat measurement can change the arithmetic that the first layer sees.

[Search and checks](prefix.py) · [Output](prefix.txt). The finite counts above come from complete multiset searches at the specified cutoffs. Native checks use the ordinary base-ten library as one side of the translation.

## Proof argument for arbitrary finite prescriptions

Fix the first $L$ diagonals of a rule and the tested degree $m\ge2$. A destination $(i,j)$ has $n=i+j$, $d=i-j$. Its score vector consists of $H_1(d,n),\ldots,H_m(d,n)$ as defined in [the accuracy note](accuracy.md). A packet passes when its total score is zero. Its mass is the number of counters in it, including multiplicities.

### 1. Move an unwanted score out of the way

Every component of the vector $(1,H_1,\ldots,H_m)$ is a polynomial in $i,j$ of total degree at most $m$. Choose $v=(L+1,L+1)$. For every position $p$ the vector satisfies
$$
V(p)=\sum_{a=1}^{m+1}(-1)^{a+1}\binom{m+1}a V(p+av)
$$
by the vanishing forward difference of order $m+1$. Every position on the right is beyond the prescribed diagonals.

For each prescribed counter subtract that signed copy of its vector on the distant cells. We now have a signed pattern with the correct prefix, zero scores and **zero mass**. Denote it by $F$. Applying the same formula to the origin gives a distant signed pattern $J$ with zero scores and **mass one**, since every positive-degree heat score vanishes at the origin. No destination of either correction lies at the origin.

### 2. Pay for every subtraction

The [positive spanning argument](budget.md#why-the-signed-calculation-applies-to-positive-counters) works even if every cell through diagonal $L$ is forbidden. Its sign test uses arbitrarily distant points. We can therefore start with any finite list of required minimum counts outside the prefix, cancel its scores with nonnegative rational weights at other permitted positions, and clear denominators. This gives a nonempty, nonnegative, zero-score pattern $P$ outside the prefix meeting all those minima.

Choose the minima large enough to cover the negative parts of $F$ and $J$. If symmetry is required, $F$ and $J$ already respect it by the diagonal shift. Add the reflection of $P$ to itself to obtain symmetric coverage. We may reserve extra counts at specified distant sites by raising the minima.

Put $A=$ mass of $P$. The pattern $F+P$ now has the prescribed prefix and mass $A$. Both $P$ and $P+J$ are permissible additions beyond that prefix. Their masses are $A$ and $A+1$. Every integer $b\ge A^2$ has
$$b=A+uA+v'(A+1),\quad u,v'\ge0\text{ integers},$$
by taking the remainder of $b-A$ modulo $A$ for $v'$. Combining the three patterns gives the desired mass $b$ and keeps every score zero. Their union is a fixed finite set of cells.

### 3. Tune one diagonal without changing its total

Choose a finite list of positive even orders $p$. Start the construction with $m$ at least the largest $p+2$. Pick an even diagonal beyond the prefix with at least $m+1$ cells. Reserve enough counters in step 2 at each of its central $m+1$ cells (or $m+2$ if $m$ is odd). Specifically cover the deficit of $F$ plus the largest absolute coefficient to be used at that cell. The additions $P$ and $P+J$ are nonnegative, so the reserve survives at every allowed radix.

For order $p$ set $s=p+2$. Add either sign of the order-$s$ difference with weights $(-1)^a\binom sa$ at sideways positions $-s+2a$ for $0\le a\le s$ on this diagonal. The pattern is symmetric, conserves the total and cannot create a negative count. It leaves every lower score zero and changes score $s$ by exactly $\pm 2^s s!$. Thus all the designs have the same diagonal totals and agree cell by cell off one diagonal.

We can include two noncollinear reserved sites so that [the size theorem](size.md) applies. Use the same error test on all these designs, taking the maximum over even scores from 4 through $m$, with the [fixed normalizations](accuracy.md). Its sharp order is $s-2=p$ for each choice. This is a result about finished-grid averages under a specified refinement.

### 4. Keep a familiar arithmetic at each precision

If the prescribed first layer has one at each neighbour, take the old right step to be X and the old up step to be the rest of the new stencil. Their leading terms are X and Y. This is the [invertible substitution](arithmetic.md) at every forward cutoff. If the prefix agrees with ordinary carrying through layer $L$, the conversion is the identity there. All these statements use the same chosen radix on the two sides.

We can simultaneously ensure the **finite** signed arithmetic is different. Pick the finite set of score-cancelling destinations in step 2 first. Then require one additional occupied point $(K,K)$ with $K$ larger than either coordinate of every other location used anywhere in the construction. Use the already chosen cancelling set to cover its scores. Its coefficient stays positive. Suppose an isomorphism to ordinary finite arithmetic existed. Eliminating the ordinary up step identifies that ring with integer polynomials in one variable. Let the images of X and Y be polynomials $f,g$. If both are nonconstant, the corner term $f^K g^K$ has uniquely largest degree and the carry's right side cannot be constant. If one is a nonzero constant the same corner still has uniquely largest degree in the other. If one is zero, the first-layer term in the other variable ensures a nonconstant polynomial remains. Constant images cannot generate the target ring. This rules out an isomorphism.

Thus matching every prescribed finite set of early cells, allowing reversible conversion at every precision and preserving many heat averages are compatible with genuinely different finite carry relations. No evaluation of either positional axis is involved.

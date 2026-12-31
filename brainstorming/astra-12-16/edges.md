# What does a cross product give away?

Start with the complete grid returned by the C++ library for
$0.37_X\times 0.24_Y$ at depth 1. That means **two terms** in every cascade.
Positive sign policy, unlimited precision. Zeros are dots.

~~~text
           x     −3   −2   −1    0    1
        y
        1        −4   −1    ·    ·    ·
        0         6    3    ·    ·    ·
       −1         4    8    8    ·    ·
       −2         ·    ·    ·    4   −1
       −3         ·    ·    4    ·   −3
~~~

Read the left column from its **bottom coordinate** of −3. It gives
$4(100)+6(1000)-4(10000)=-33{,}600$.
Read the bottom row from its left coordinate of −3. It gives
$4(100)-3(10000)=-29{,}600$.

Both readings have a known factor of $-200$. Remove it. What remains is

$$168=7\times24,\qquad 148=4\times37.$$

One edge gives the whole opposite word multiplied by the **last** digit of
the near word. Try the possible last digits. Exactly two pairs survive, 37
with 24, and 74 with 42. Their edges match even as signed digits after a
common sweep. The cell $(-1,-1)$ in that sweep reads $-1$ in the first
product and $3$ in the second. The complete grid picks the first pair.

The little surprise for me was the 24. I expected to learn something about
the boundary of the Y entry. I got **all of its digits at once**.

## Result and scope

**Deduced here, awaiting review.** Two finite nonzero fractional digit
strings in radix ten, one entered per fraxis, give **at most four ordered
input pairs per complete carry class**, at any common known depth. Four
really occur. The direct bound of nine trials works with arbitrary known
depths, even if different. A small finite lemma below extends four to
unequal depths as well.

Use ordinary digits 0 through 9, keep leading zeros, remove trailing zeros
and exclude integer parts. No precision clipping, unknown translation,
hidden linear combination or noise is allowed. The zero product has
arbitrarily many preimages. The result concerns one specified multiplication.
A cropped view, an infinite display and a keyed cryptosystem are different
experiments. In particular, complicated-looking interior digits provide
little concealment under this full-output model.

## The two readings

Let $A,B$ be the integers written by the words of lengths $L,M$, with last
digits $a,b$. Let $n,m$ be the term counts. The raw X entry has digit
$a_k(-1)^j\binom{k+j-1}{j}$ at $(-k-j,j)$ for $0\le j<n$. The Y entry
uses the transposed rule. This is the project's
[finite cascade](../../research/fuzzy/BOUNDARY_PROOFS.md#3-the-apps-higher-fractional-places).

The least coordinates of the product are $x_0=1-n-L$ and $y_0=1-m-M$.
At $x_0$ only the last term from the last X place and the root terms
from Y contribute. Within that column the vertical part of a carry does
exactly the ordinary decimal carry. The horizontal part leaves the column.
There is no incoming carry from farther left. The two anchored readings are

$$
\begin{aligned}
\sum_y g(x_0,y)10^{y-y_0}
 &=(-1)^{n-1}\binom{n+L-2}{n-1}10^{n+m-2}\,aB,\\
\sum_x g(x,y_0)10^{x-x_0}
 &=(-1)^{m-1}\binom{m+M-2}{m-1}10^{n+m-2}\,bA.
\end{aligned}
$$

Neither reading vanishes. A forward sweep cannot remove either outside
line. A user can of course add a representation of zero farther out.
First sweep to the common digits $-4,\ldots,5$ in that case. This works
because the lowest altered layer in a finite combination of carries
differs by multiples of ten, impossible for two distinct normalized digits.
Termination follows because a nonzero carry of size $c$ needs at least
$6|c|$ in absolute load and sends $2|c|$ onward after the last input layer.

The anchored readings are particular cases of the project's
[face arithmetic](../../research/face_arithmetic/README.md). The formula
uses their special form on cross products. No ordinary magnitude is
assigned to either shift.

Now $x_0,y_0$ give $L,M$. Strip the known factors to get $u=aB,v=bA$.
For each $a=1,\ldots,9$, the first equation forces $B$, its last digit
forces $b$, and then the second forces $A$. Reject nonintegral quotients,
incorrect lengths and incorrect last digits. Re-form each remaining product
and check its full carry class. This already gives the nine-trial bound,
without polynomial factorization. With a prescribed last digit, even this
choice goes away. Binary nonzero words have only one possible final digit.

## Why four is sharp

### At least two terms per input

Take two pairs of words giving the same product. Use primes for the second
pair. Put $h=ab-a'b'$. The two edges already imply $10\mid h$.
We will get a second decimal digit of information.

Use the formal signed diagonal shift $q=-Y/X$. Let $P_A(q)$ denote the
X word with $X^{-1}=(1-q)/10$. By the
[endpoint formula](../../research/fuzzy/BOUNDARY_PROOFS.md#3-the-apps-higher-fractional-places),

$$
P_A(q)=10^{-L}\left[A-q^n\sum_{j=0}^{L-1}
 A_{j+1:L}\binom{n+j-1}{j}(1-q)^j\right],
$$

where $A_{j+1:L}$ is the integer written by the last $L-j$ places.
The Y factor is $P_B(q^{-1})$ with its own count $m$. This is a faithful
rational chart of the finite ring, since $X=10/(1-q)$ and $Y=10-X$.
In particular, the constant of $P_B$ is $B/10^M$ and the next $m-1$
coefficients vanish.

The two highest powers of $P_A P_B(q^{-1})$ thus give the two highest
coefficients of $P_A$ times $B/10^M$. The highest gives $aB$ up to the
known scale. In the next, remove the known contribution from $j=L-1$.
The remaining term gives $A_{L-1:L}B$, again up to a known nonzero factor.
For $L=1$, $A=a$ already. Consequently
$aA'\equiv a'A\pmod{100}$, and similarly $bB'\equiv b'B\pmod{100}$.
Since $bA=b'A'$ and $aB=a'B'$, we obtain

$$100\mid hA,\ hA',\ hB,\ hB'.$$

If $h$ is a nonzero multiple of ten with $|h|<100$ and $5^2\nmid h$,
all four last digits must be 5. That gives $h=0$. The sole remaining
possibility is $|h|=50$. Then all four last digits are even, making
$4\mid h$, impossible. So every surviving pair has the same last-digit
product. An integer has at most four ordered factorizations with both
factors in $1,\ldots,9$ (count the 81 entries of the multiplication table).
Each such pair determines both entire words by the two edge equations.

When $m\ge L$ and $n\ge M$ the same triangular recovery reaches every
digit. The high $L$ coefficients determine every $a_i B$, the low $M$
coefficients every $b_j A$. Hence the only freedom is reciprocal scaling
of the two **digit vectors**, with no ordinary decimal carries in that
scaling. Whether that stronger conclusion holds at every intermediate
depth for arbitrary word lengths is open in this note.

### One term each

Clear $X^L Y^M$. The resulting ordinary polynomial is
$f_A(x)f_B(10-x)$, with $f_A(x)=a_1x^{L-1}+\cdots+a_L$ and similarly for
$B$. Here $x$ is an indeterminate. Every complex root of a nonconstant
$f_A$ has real part below 5. Indeed, divide by the leading power $x^r$.
For $\Re x\ge5$ the leading positive coefficient is at least 1, the next
term has nonnegative real part, and the remaining terms have combined modulus
at most $9\sum_{j\ge2}5^{-j}=9/20$. Cancellation is impossible.

The roots of the second polynomial lie on the other side of that line.
Separate them, including multiplicity. This fixes the two polynomials up
to reciprocal constants, including the cases where a factor was constant.
Thus $ab$ is fixed here too. This root argument only concerns factors
of an auxiliary polynomial.

### Unequal counts and the exact edge-only bound

For completeness, the following finite lemma avoids any assumption about
the two missing second coefficients when only one count equals one.
The possible last-digit pairs from $u$ are $(a,(u/a)\bmod10)$ for divisors
$a$ between 1 and 9 with a nonzero second entry. This set depends only on
$u\bmod 25200$, since $25200=10\operatorname{lcm}(1,\ldots,9)$.
Form the 175 distinct sets. Intersect each with each transposed set from $v$.
The only intersection of size greater than four is

$$\{(3,8),(4,6),(6,4),(8,3),(2,2)\}.$$

This tiny exhaustive step is in
[test_any_edge_multiplicity](test_walk.py). It proves the universal bound
of five using just the two outside readings. With either count at least
two we also have either $100\mid hA,hA'$ or $100\mid hB,hB'$. Compare
$(2,2)$ with $(3,8)$, where $|h|=20$. Neither a word ending in 2 nor
one ending in 3 or 8 is divisible by five. All five cannot survive.

Both bounds occur in one example. Edges $u=v=24$ with two places on each
side allow $03\times08,04\times06,06\times04,08\times03,12\times12$.
The first four products are identical because all four raw products are
24 times the product of the hundredth templates. The fifth differs.

## What does an empty third direction buy?

Keep the two inputs, add Z to the carry and allow each directional cascade
to use both of its transverse neighbours. At the least X coordinate the
entire Y entry on the YZ plane survives, multiplied by
$(-1)^{n-1}a\binom{n+L-2}{n-1}(Y+Z)^{n-1}$.
On that anchored face $Y+Z=10$. Retain the shift used to clear negative
Y positions. The result is the complete two-direction Y number up to a
known factor times $a$. In the plane we only had $aB$.

The map from a digit vector to that Y number is linear and injective even
on rational coefficients. Distinct places have distinct highest degrees in
the polynomial in $Y^{-1}$. Thus this one face gives the entire vector
$(a b_j)_j$, and the other gives $(b a_i)_i$. This proves uniqueness up to
reciprocal digit scaling at **every** pair of depths in the three-direction
construction. It also works for signed coefficient vectors with nonzero
final coefficients. Adding the spare direction changes the computation.

There is a more striking distinction if one allows signed, unrestricted
input coefficients. At one term per place the four factors

$$X^{-1}+X^{-2},\quad Y^{-1}+2Y^{-2},\quad
12X^{-2}-X^{-1},\quad 11Y^{-2}-Y^{-1}$$

give two products, first pair versus last pair. After clearing $X^2Y^2$
the numerators are $(X+1)(Y+2)$ and $(12-X)(11-Y)$. Their difference
is $13(X+Y-10)=-13Z$. They coincide in the plane. In three directions
the first off-plane layer distinguishes them. This example is outside
the decimal-digit bound. The [independent check](spare.py) computes with
complete three-direction grids, including the lowest faces. There is no
native three-direction library involved.

[Back to the walk](README.md)

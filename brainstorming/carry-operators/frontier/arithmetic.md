# Is the checkerboard just base eight in disguise?

[See the board](checkerboard.html) · [Short version](README.md) · [What finite equality means](../arithmetic.md)

Put eight counters at the origin. The ordinary base-eight MDN sends **one right and one up**. The checkerboard sends **eight**. They disagree if the same cells have the same names.

But what if one step in the old grid stands for a little pattern in the new one?

## Replace a step by four dots

Take the four lower left corners of the small 2 × 2 blocks in the checkerboard. Put one dot one step **right** of each. That's the new spelling of the old right step, U. Do the same one step **up** for V.

~~~text
  U                     V
  · · · ·               ● · ● ·
  · ● · ●               · · · ·
  · · · ·               ● · ● ·
  · ● · ●               · · · ·
~~~

Each panel shows a whole four-cell pattern, with the origin at bottom left. Add them. You get exactly the eight checkerboard cells. Since the ordinary relation is $8=U+V$, the translation respects it.

Two old steps in succession mean multiply their patterns. A dot in one pattern and a dot in the other produce a dot whose coordinates are added. Combine all such dots and carry as usual. This is why **both addition and multiplication survive the translation**.

### Can we translate back?

Try writing one new right step X in the old alphabet. First try U. It gets the right cell but includes three unwanted ones, at $(3,0),(1,2),(3,2)$. Subtract $U^3+UV^2$ to remove the first two extras through layer three. Clearing them creates more work farther out.

Here are the actual ordinary base-eight digits for the single checkerboard step X. Read each layer from the U end to the V end.

| Layer | Ordinary digits |
|---|---|
| 0 | 0 |
| 1 | 10 |
| 2 | 000 |
| 3 | 7070 |
| 4 | 77770 |
| 5 | 263620 |

The 7s are what ordinary base eight leaves behind when removing a single counter. For **every specified depth** there is exactly one translation. No finite signed input in the old grid can spell this X exactly at all depths. This last statement needs a proof, since even an ordinary negative input can display infinitely many digits.

## Why finite inputs are a different question

**Proof for review.** In the checkerboard write
$$
A=(1+X^2)(1+Y^2),\qquad U=XA,\quad V=YA,\quad 8=(X+Y)A.
$$
In any one total-degree layer the leading terms of U and V are exactly X and Y. Match a target one layer at a time. Subtract the image of the already matched ordinary digits. On the next layer copy the residual digits back directly. Products of U and V have the corresponding single leading term, and every carry advances, so the correction is unique. Stop at any depth and keep the unmatched mixed boundary. This proves bijection at each cutoff. The translates are compatible when depth increases, defining a bijection on infinite forward displays as well.

Finite signed grids under the ordinary relation are integer polynomials in U after eliminating V by $V=8-U$. Suppose the entire finite checkerboard arithmetic could be represented by such polynomials with products, sums and unity preserved. X and Y would have polynomial images $p,q$ satisfying
$$
8=(p+q)(1+p^2)(1+q^2).
$$
The factors are nonzero and a product has degree equal to the sum of degrees. Both $p$ and $q$ would have to be constants. Their images cannot generate the polynomial ring. So the finite systems are not isomorphic, even after an arbitrary renaming.

For the particular translation above, if X were the image of an old finite grid, Y would be too by exchanging axes. That would make the map onto the finite arithmetic. It is injective because its window maps are injective and finite inequalities in the ordinary system are visible at some depth. For the latter fact, use the [ordinary coefficient chart](../../../research/forward_completion/README.md), or the lowest nonzero coefficient of a polynomial in U and its finite divisibility by eight. Surjectivity would contradict the degree argument. Hence the single X genuinely requires a completion of the old arithmetic.

There is special boundary information behind this distinction. The whole finite checkerboard grid admits a conserved total count. The ordinary base-eight rule consumes eight and sends two. The finite total count does not pass unchanged through the infinite translation. Neither does the physical placement of the dots. One should not transfer the heat accuracy claim to an unmodified ordinary reading.

## A general test using just the first two cells

**Claim.** In the two-axis forward model with radix $b$ and signed stencil $P$ with strictly forward shifts, write $a,c$ for its counts at X and Y. The system has a change of coordinates to the ordinary $b=U+V$ preserving the ring operations and all corresponding forward windows if and only if
$$
\gcd(a,c,b)=1.
$$

**Necessity.** At depth two the origin and first neighbours are visible. Multiplying unity by $b$ puts precisely the pair $(a,c)$ modulo $b$ on the first layer. Its additive order, the number of copies needed to sum to zero in that window, is $b/\gcd(a,c,b)$. For the ordinary pair the order is $b$. Any ring isomorphism fixes unity and therefore its multiples.

**Sufficiency.** Choose integers $i,j$ with $ic-ja\equiv1\pmod b$. Let $U=iX+jY$ and $V=P-U$. Their two first-layer coefficient rows form a matrix with determinant 1 modulo $b$. The inverse matrix also has entries modulo $b$. Substituting the two linear forms on any homogeneous layer is therefore invertible, since substituting the inverse linear forms undoes it. Higher terms in U and V and all carries only affect later layers. This gives the same layer-by-layer correction algorithm. The construction allows signed entries. It may mix the physical directions.

**Seven counters.** For $7=2X+2Y+X^2+Y^2+X^2Y^2$ one can use $U=2X+X^2$ and $V=2Y+Y^2+X^2Y^2$. On layer $n$ multiply by the inverse of $2^n$ modulo seven to recover the next correction. The first two occupied layers for X are 40 and 230. Even here finite rings differ. In any polynomial images of two nonconstant generators the term $p^2q^2$ has uniquely highest degree. If just one generator is the constant $a$, the other squared has coefficient $1+a^2$. Neither can sum to a constant. Under this translation there is no finite preimage of X because an integer polynomial in $2X+X^2$ cannot equal X. No nonzero polynomial in X alone is a multiple of the checkerboard-like seven-counter relation, which has positive degree in Y.

**What can go wrong.** In the shortest symmetric decimal examples the first layer is either empty or $(2,2)$. The multiple of unity discussed above has order 1 or 5 instead of 10. No precision-preserving translation to ordinary decimal arithmetic exists for these two. [The packet search](front.md) explains where these examples came from.

[Exact checks](translation.txt) include every two-layer window at bases 7 and 8, addition and multiplication on signed examples, and 50 positive ordinary-grid comparisons using the repository's C++ library. The mixed rules are implemented in this notebook.

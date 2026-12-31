# How many copies buy a conjugate?

[Overview](README.md) · [Exact integer checks](partners.py) · [Precision when both channels are known](windows/README.md)

Take the familiar velocity potential xy. Its Laplacian is zero. Its stream function in the convention used here is (y²−x²)/2. The two gradients are perpendicular. What happens to the half when we use integer grids?

## Try one cell

Use finite forward grids with X+Y+Z=b. Differentiate formally along X minus Z and Y minus Z, writing U=∂X−∂Z, V=∂Y−∂Z. Each operation kills the carry relation, so it works on equivalent displays. For example U(XY)=Y, V(XY)=X. The grid XY is harmonic under U²+V². Seeking its imaginary partner K asks for

    UK = −X,     VK = Y.

After eliminating Z by the carry, these are ordinary polynomial derivatives in two free symbols. A term at X² would have to contribute −1 at X, though it can only contribute an even count. No finite integer grid can do it. Nor can a binary tower, since at the required coefficient the parity is already impossible. But 2XY has partner Y²−X².

Now watch the digits in binary. Carry 2XY to X²Y+XY²+XYZ. The whole first grid is invisible through layer two. Its partner has a 1 at each of X² and Y² on layer two after settling. A carry from −1 remains for the next layer. With the constant coefficient fixed, a complete potential determines its partner when it has one, but finite precision can lose information.

## First choose a geometry

There are two independent formal directions after eliminating Z. Asking that U and V be perpendicular gives the familiar complex choice. If every axis permutation must preserve the Laplacian, the choice changes. Write

    L = U² − τUV + V².

The coefficients of the two pure squares agree by X,Y symmetry and we fixed their common scale to one. Swapping X and Z sends the two operators to −U and V−U, forcing τ=1. Equivalently the symmetric operator is half the sum of the three squared pairwise derivative differences. This coefficient identity requires no division on a grid.

We compare τ=0 and τ=1. Let λ²=τλ−1. For zero this is i. For one we use the sixth root with positive imaginary part, an Eisenstein integer. The new symbol belongs to the coefficients. No position is given a numerical value. Pack two integer grids into F=P+λH. Our definition of analytic is the exact equation VF=λUF. Both components satisfy LF=0 by differentiating again. In the symmetric case H is the second lattice coordinate, and P is the first. The actual real part in the usual complex plane would be P+H/2. This distinction affects the result.

## The exact finite multiplier

Set W=X+λY and write W^n=A_n+λB_n for n≥1. The least positive multiplier guaranteed to give **every** integer harmonic coordinate H of homogeneous degree n a finite analytic partner P is

    g_n = p^ν_p(n),     p=2 for τ=0,     p=3 for τ=1.

Here ν_p counts factors of p. Degree refers to the exact X,Y polynomial after eliminating Z. It need not be the first occupied layer. The same bound applies to the first coordinate by multiplying by λ. For instance X³Y−XY³ requires four copies in the square geometry, and X²Y+XY² needs three in the symmetric one.

**Proof, proposed.** Over the rationals A_n and B_n are independent harmonic polynomials, as seen at X^n and X^(n−1)Y. The equation L fixes all coefficients recursively from those two, so they span. A_n has coefficient one at X^n while B_n has zero there. The gcd of the coefficients of B_n is g_n. Indeed the second component of λ^k is zero for multiples of p and ±1 otherwise. Thus the gcd is that of the binomial coefficients with p not dividing k. The identity k C(n,k)=n C(n−1,k−1) supplies the stated p factor, and k=1 bounds it above. For any other prime q dividing n take k=q^ν_q(n). Its binomial coefficient is nonzero modulo q by expanding (1+t)^n as (1+t^k)^(n/k) there. This is a special case of [Hong's binomial gcd result](https://www.numdam.org/articles/10.1016/j.crma.2016.06.001/).

It follows that the integer harmonic grids of this degree are precisely

    H = u A_n + v B_n/g_n,       u,v integers.

The equation VF=λUF is differentiation in Y holding W fixed, so its solutions in this degree are (a+λc)W^n. Integer inputs force integer a,c by the pure X coefficient. Comparing the second component gives c=u and a=v/g_n−τu. Thus the exact obstruction is g_n dividing v. For a particular grid the least multiplier is g_n/gcd(v,g_n). Take the least common multiple across degrees for a polynomial. For an infinite binary tower, taking B_n/g_n at every n=2,4,8,… gives a harmonic grid that **no fixed nonzero integer multiplier** can repair. Each summand starts at its own degree and the obstruction is independent in each degree.

## How many extra layers for a genuine pair?

Fix the whole constant coefficient after eliminating Z, not just the digit at unity. Assume a partner exists. At depth d≥2, to recover P to that depth from H alone the sharp extra requirement is zero if p does not divide b, and otherwise

    ceil(floor(log_p(d−1)) / ν_p(b)).

At depth one no extra layers are needed. For a particular n<d put M=b^(d−n). In the X,Y chart all coefficients at degree n are known modulo M. Since A_n has unit X^n coefficient and B_n/g_n has coefficient gcd one, these observations are exactly u,v modulo M. Computing the missing coefficient amounts to dividing v by g_n. Knowing it modulo M b^r determines v/g_n modulo M whenever b^r contains enough factors of p, and immediately when p is coprime to b. The same argument applies to the forward completion, coefficient by coefficient. For p coprime to b every exact harmonic grid acquires its lattice partner in that completion. This need not be a finite polynomial.

For sharpness take n the largest p power below d, e=ν_p(b)>0 and r the positive number of extra layers above. Set a=(M/p)(b/p^e)^r. In a W^n the first coordinate differs visibly from zero since a is not divisible by M. The second coordinate vanishes modulo M b^(r−1) because its coefficient gcd is a g_n. Thus one fewer layer cannot suffice.

## What if the instrument mixes the two components?

An independent reviewer generalized the finite multiplier. For an observed coordinate rP+sH with coprime integers r,s, the guaranteed degree-n multiplier is

    (r²−τrs+s²) g_n.

Indeed for F=(a+λc)W^n the observation has coefficients r a+s c and s a+(τs−r)c in the A_n,B_n basis. In the integral basis A_n,B_n/g_n multiply the second coefficient by g_n. The first linear combination covers all integers. Holding it fixed, changes to (a,c) are multiples of (s,−r), which change the second coefficient by exactly the displayed multiplier per step. This proves the bound and sharpness. For τ=1, reading 2P+H instead of P produces an extra factor of three. Even when the actual real part is required to be an integer grid, multiplying its target by two leaves the same obstruction since the multiplier is odd.

This is a proposed proof for a chosen formal calculus. For the classical planar harmonic basis see [Encyclopedia of Mathematics](https://encyclopediaofmath.org/wiki/Harmonic_polynomial). The information lost at a specified carry cutoff is the grid question. Neither a physical flow field nor a scalar magnitude has been assigned to the grid.

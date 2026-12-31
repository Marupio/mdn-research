# Where the engineer's polynomials turned up

The same word count that solves [the centre problem](centre.md) leads to an exact integral. It is an integral of an auxiliary counting polynomial. No scalar is assigned to any MDN shift.

## The known part

Write
$$
 L_a(x)=\sum_{k=0}^a\binom ak\frac{(-x)^k}{k!},
 \qquad \mathcal I(g)=\int_0^\infty e^{-x}g(x)\,dx .
$$
Because $\mathcal I(x^k)=k!$, the inclusion-exclusion sum for the signed return count gives $A(\mathbf a)=\mathcal I(\prod_i L_{a_i})$. This is the classical Even–Gillis correspondence between derangements and Laguerre polynomials. See [sources](sources.md).

Put $P(x)=\sum_{a<n}L_a(x)=-L_n'(x)$, by summing the binomial coefficients. In this note $P$ is an auxiliary polynomial, distinct from the three-axis raw product $P_n$ elsewhere. Summing the return counts gives
$$
 C_d(n)=\mathcal I(P^d),\qquad F_d(n)=\mathcal I(L_n^d).
$$
The two-axis clock is also just orthogonality, since the squared norm of a sum of $n$ orthonormal Laguerre polynomials is $n$.

A small bonus. For fixed $n$, knowing the whole sequence of centre counts across dimensions is knowing the moments of $-L_n'(x)$ for an exponential random input $x$. In even dimensions the raw centre is strictly positive for every positive cutoff.

## An exact expression for every cell on the initial layer

Write the target as $(-1,\ldots,-1)+\mathbf v$ with $\sum_i v_i=0$. The word lengths are $a_i$, but now letter $i$ needs to occur $a_i+v_i$ times. Inclusion-exclusion on the forbidden positions still leaves $k_i$ unforced slots in block $i$. The total free positions are $\sum k_i$ and the multiplicity to be placed is $k_i+v_i$. Therefore the raw coefficient is $\mathcal I(\prod_i P_{v_i})$ where

$$
 P_v(x)=\sum_{k=\max(0,-v)}^{n-1}
 (-1)^k\binom n{k+1}\frac{x^{k+v}}{(k+v)!}.
$$

Each step of positive offset integrates $P$ once from zero. Each negative step differentiates it. In particular the neighbouring pair of offsets $+1,-1$ inserts $(1-L_n)P'$ in place of two copies of $P$. The [sparse sampler](read_depth.py) uses integer coefficients in the basis $x^k/k!$, where multiplication of basis terms costs a binomial coefficient.

## A closed form I did not expect

**Deduced here.** With $F=F_3$ the signed Franel number, the raw centre of three tenths is
$$
 \boxed{C_3(n)=n^2-\frac{n^2}{12}
 \big((3n+1)F(n)+(24n-16)F(n-1)\big)} .
$$
This is an integer identity for $n\ge1$. One should perform the exact division before reducing modulo ten. In particular $n^2$ is present even before the last-digit operation. The correction is typically huge in ordinary coefficient size. Its tendency to disappear in a modular reading is a different question.

I first found the coefficients by solving for a low-degree relation on a finite list. The following differential certificate makes that fit dispensable. Set $y=L_n(x)$, $z=y'$, so $xz'=(x-1)z-ny$ and $y-xz/n=L_{n-1}$. These identities follow from the displayed binomial coefficients. Put
$$
\begin{aligned}
 Q={}&n^2 y^3+\tfrac94 n(n-1)x y^2 z\\
 &+\tfrac x2 (3n-(6n-4)x) y z^2\\
 &+x\left(-\tfrac12+\tfrac{3n-2}{2}x+
             \tfrac{3n-2}{3n}x^2\right) z^3.
\end{aligned}
$$
Differentiate, eliminating $z'$ by the differential equation. Collecting the four cubic terms gives
$$
 Q-Q'=-z^3+\frac{n^2}{12}
 \left((3n+1)y^3+(24n-16)(y-xz/n)^3\right).
$$
Apply $\mathcal I$ to both sides. The left side integrates to $Q(0)=n^2$ because $e^{-x}Q$ vanishes at infinity. The right side gives the asserted formula. [The symbolic check](identities.py) performs this polynomial substitution, and [the finite calculation](check.py) compares the result to direct moments for $n=1,\ldots,80$.

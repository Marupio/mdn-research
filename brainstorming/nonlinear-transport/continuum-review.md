# Does the cubic split change diffusion?

**It changes the first correction.** On a smooth positive periodic profile the leading density still obeys the heat equation. Initially the two incoming channels agree at every site. For example, if the density at a site is 10, the two streams leaving it are 5 and 5 for every proposed cubic coefficient. At the next site a left neighbour of density 12 and right neighbour of density 8 deliver 6 and 4. The imbalance is now 2. The next split changes from 5 and 5 to $5+0.04\lambda$ and $5-0.04\lambda$. In a smooth profile the neighbour difference scales as one lattice step. Its cube accounts for why the effect enters late.

Independent derivation, internal proof, no numerical test or priority claim. This concerns the two directional counts on a **periodic** layer. No conclusion about a forward triangle with open ends follows from the periodic calculation.

## Precise version

Take $h=1/N$ on a unit period, $t_n=nh^2$ and $0\le t_n\le T$ with fixed T. Divide counts **per site** by K. Measure a channel error by $h\sum_i(|e_{a,i}|+|e_{b,i}|)$, with one term per site for density. Compare smooth functions by sampling at the same sites and times. Assume smooth periodic $u_0$ bounded below by a positive constant. Initialize $a=b=u_0/2$ up to normalized error $E_0$. Write $r=a+b$, $j=a-b$ and $F=\lambda j^3/r^2$, extended by zero at an empty site. Send $(r+F)/2$ right, $(r-F)/2$ left.

Suppose each integer update differs from that split on its current inputs by at most a constant number of units per site per output. This includes a binary residue if its effect is within that budget. For $0\le\lambda\le1/5$ the density satisfies, uniformly in n,

$$
 \|r^n-u(t_n)-h^2v(t_n)\|_{1,h}
 \le E_0+C_T\left(h^3+\frac{1}{Kh^2}\right),
$$

where $u_t=u_{xx}/2$ starts at $u_0$ and

$$
 v_t=v_{xx}/2-u_{xxxx}/12+\lambda\partial_x(u_x^3/u^2),\qquad v(0)=0.
$$

Thus $Kh^4\to\infty$ and $E_0=o(h^2)$ suffice. Independent rounding of each initial count gives $E_0=O(1/K)$. Including one stored binary residue per site in the measured density changes its error by at most $1/K$. A total budget K spread over N sites would require changing the scaling.

## Stability

With $z=j/r$ in $[-1,1]$, the two derivatives of F with respect to a and b are $\lambda(3z^2-2z^3)$ and $\lambda(-3z^2-2z^3)$. Both have absolute value at most one in the stated range. The split's Jacobian has nonnegative entries with each column summing to one. Integrate along the segment between two nonnegative inputs, using continuity at zero, to obtain contraction in the weak sense of nonexpansion. Streaming permutes the entries. The rounded update need not itself be contractive. Compare it first to the exact split on the actual input, paying $O(1/K)$, then use exact stability.

## Consistency and the first step

Let C average shifts by $+h,-h$ and S take their half-difference in that order. The next fields are $Cr-SF$ and $-Sr+CF$. Compare both channels using

$$
 R=u+h^2v,\qquad J=-hu_x+h^3w,\qquad
 w=u_{xxx}/3-v_x-\lambda q,\qquad q=u_x^3/u^2 .
$$

Smoothness on the bounded time interval and positivity of u ensure both comparison channels $(R\pm J)/2$ are positive for small h. The flux is $-h^3\lambda q+O(h^5)$ with the same bound on the remainder's spatial derivative. Thus the updated fields are

$$
 R+h^2u_{xx}/2+h^4(v_{xx}/2+u_{xxxx}/24+\lambda q_x)+O(h^6),
$$

$$
 -hu_x-h^3(v_x+u_{xxx}/6+\lambda q)+O(h^5).
$$

For the exact comparison fields at $t+h^2$, the two coefficients to match are $v_t+u_{tt}/2$ and $w-u_{xt}$. Substitution of $u_{tt}=u_{xxxx}/4$ and $u_{xt}=u_{xxx}/2$ gives precisely the displayed v equation and w. This costs $O(h^5)$ per step in channel norm.

At time zero **replace J by zero**. Comparing to the unmodified J before streaming would cost order h. Instead observe that the initial split sees the imbalance only through its cubic flux. Removing that flux costs $O(h^3)$ once. Stability then bounds the accumulated error by $E_0+O(h^3)+O(T h^{-2})(h^5+1/K)$ as claimed.

For continuous observation times one may linearly interpolate the two adjacent density samples in time. The interpolation error for the smooth comparison field is $O(h^4)$. Simply taking the previous tick while evaluating u at the requested time can introduce an order $h^2$ phase error and change the reported correction.

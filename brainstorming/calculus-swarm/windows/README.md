# When can the visible digits belong to an analytic grid?

**The first derivative can miss a defect for several layers. You can settle the question immediately by checking the coefficients of the first, second, fourth, eighth, … powers of one formal shift.** Here analytic means satisfying the stated Cauchy–Riemann equation exactly. We fix **both** visible channels and allow any continuation.

## A false pass you can see

Put a single real digit at $X^2$, two steps along X. A cell holds two signed counts, real and imaginary. Two copies in either channel carry independently to one copy at each forward neighbour, so $2=X+Y+Z$. Multiplication convolves positions with the ordinary complex sign rule.

Keep layers 0, 1, 2, where layer is the sum of the three step counts. This is depth 3. Take the derivative
$$D=(\partial_X-\partial_Z)+i(\partial_Y-\partial_Z).$$
It respects carries and lowers degree by one, so only its layers 0 and 1 are determined. We see zero there. Indeed $D(X^2)=2X$ carries to $X^2+XY+XZ$, entirely on layer 2.

Can any new digits fix that derivative? Watch **XY**. Of all layer-3 cells only $X^2Y,XY^2,XYZ$ can contribute there. With respective counts $a,b,c$, their contribution is $2a+2ib-(1+i)c$. The real and imaginary parts have equal parity. The existing 1 at XY has unequal parities. No deeper layer reaches XY. The prefix is impossible.

One test exposes the defect even before considering new digits. Give the three steps the formal increments $t,it,-(1+i)t$. These preserve the carry. Expand $(X+t)^2=X^2+2Xt+t^2$. The coefficient of $t$ passed our derivative test. The coefficient of $t^2$ is 1, already visible at the origin.

## Exact criteria and sharp delay

*Proof here, awaiting review.* Depth $n$ compares settled binary digits in both channels on layers $0,\ldots,n-1$. Equivalently discard the ideal $I^n$ for $I=(X,Y,Z)$ after imposing the carry. The forward sweep discards the residual beyond the window only for this comparison. A full display means compatible windows at every depth.

Eliminate Z by the carry and use $T=X$, $W=X+iY$. This invertible change of polynomial coordinates gives $Y=i(T-W)$ and $I=(2,T,W)$. No step receives a numerical value. The coefficient $a_{jk}$ of $T^j W^k$ for $j+k<n$ is therefore independently known modulo $2^m$, where $m=n-j-k$. Indeed the generators of $I^n$ are the products of n factors drawn from $2,T,W$. This is the [forward window calculation](../../../research/forward_completion/README.md) with two free shifts and two channels.

Since $DT=1$ and $DW=0$, the derivative sends this term to $j a_{jk} T^{j-1} W^k$. Different terms with $j>0$ have distinct targets. For a visible nonzero coefficient let $v(a)$ count common factors of 2 in both channels, so $v(a)<m$. For an integer j use the ordinary exponent of 2.

* **Extension through r extra layers.** There exists a depth $n+r$ continuation passing D at depth $n+r-1$ exactly when every nonzero visible coefficient with $j>0$ satisfies
  $$v(a_{jk})+v(j)\ge m+r.$$
  Lifting a nonzero residue cannot change its exponent. For sufficiency take any representatives of nonzero visible residues and set all other coefficients to zero.
* **Exact extension.** All coefficients with $j>0$ must vanish in the window, by letting r grow. Conversely the remaining polynomial in W already gives a finite exact solution. This concerns existence. Arbitrary further digits need not agree with it.
* **Sharp worst case.** At $n\ge2$ set $L=\lfloor\log_2(n-1)\rfloor$. A successful continuation through L extra layers guarantees the original n layers admit exact extension, since $v(j)\le L$. For $L\ge1$ take $j=2^L$ and $2^{n-1-j} X^j$. It survives $L-1$ extra layers and fails at L regardless of how one continues it. Depths 1 and 2 require no extra layers.
* **Counting.** For fixed n and r, the number of distinct depth-n prefixes admitting such a continuation is
  $$4^{\,n(n+1)/2+\sum_{j>0,\ k\ge0,\ j+k<n}\min(n-j-k,\max(0,v(j)-r))}.$$
  Each free binary place in a coefficient gives four choices across the two channels. The first term counts the W polynomial alone.

## A test that uses no extra layers

Write $H_q F$ for the coefficient of $t^q$ in $F(X+t,Y+it,Z-(1+i)t)$. This is a formal expansion with no division. Each output is known to depth $n-q$. The exact extension criterion is
$$ H_q F=0\pmod{I^{n-q}} \quad(q=1,2,4,8,\ldots<n).$$

**Proof.** W stays fixed and T becomes $T+t$. The contribution at $T^{j-q}W^k$ is $\binom{j}{q}a_{jk}$ with the original precision $2^m$. For $j>0$ choose $q=2^{v(j)}$. Modulo 2, $(1+t)^j=(1+t^q)^{j/q}$, so that binomial coefficient is odd. The test detects every nonzero residue with $j>0$. Polynomials in W pass them all. No listed test can be omitted from this family. For the omitted q use $2^{n-1-q}X^q$. All intermediate binomial coefficients are even, and higher orders vanish.

The differential change of coordinates and these coefficient operators (Hasse derivatives) are classical. The carry fixes the mixed precision, the depth lost in each observation and the sharp waiting time. No novelty claim.

## Finite check

Run `python3 brainstorming/calculus-swarm/windows/check.py` from the repository root. The [checker](check.py) joins derivative residues of all real and imaginary bit patterns, then tests the span of every possible next layer directly in cell coordinates. It separately sweeps polynomials in W. At depths 1, 2 and 3 the respective counts passing D are 4, 64 and 16,384. Of those, 4, 64 and 4,096 admit a one-layer continuation, exactly the polynomial sets. At depth 3 the direct second-coefficient test also recovers that exact set. For depths 3 through 18 the checker confirms the first failure of each **unchanged** sharpness witness. Impossibility of repairing those later failures rests on the proof.

# An exact jump criterion for a single destination layer

[Calculate 45 and 315 by hand](pairs.md) · [Checks and context](followup.md) · [Original construction](design.md)

The test for six requires a jump divisible by 5 and 9. There are two things to prove. First, why do the products of odd numbers detect every relevant divisibility constraint? Second, if all divisions work out, can we avoid negative counts? The second question matters. A set of signed weights does not automatically give a physical redistribution of counters.

**Status.** Proof proposed here, awaiting review. The argument below covers arbitrarily high even degree. It uses the explicit small cases in [the earlier note](design.md#smallest-jumps) through degree six. This is a sharpened result for one design class only.

## Statement

Let $m=2r\ge2$. Jump $k\ge1$ layers, spending $B=2^k$ counters. Use nonnegative integer weights on the $k+1$ cells with displacements $d=-k,-k+2,\ldots,k$, symmetric under $d\mapsto-d$ and summing to $B$. Ask that their averages of powers up to $m$ equal those of a centred Gaussian $Z$ of variance $k$. Explicitly the odd targets are zero and $E Z^{2j}=(2j-1)!!\,k^j$, with zeroth target 1. This normal distribution supplies a list of numbers to match. No axis is evaluated. The [heat polynomial calculation](design.md#why-this-controls-mixed-layers) transfers the matched moments to conserved sums for every translated carry, keeping all outgoing counts at a cutoff.

Put
$$
M_m=\operatorname{lcm}\{ab:\ a,b\text{ positive odd integers},\ a+b\le m\}.
$$

**Claim.** The jumps are exactly the multiples of $M_m$, except that $m=4,k=3$ fails. Every allowed jump admits strictly positive counts with both endpoint counts 1. By the [single-layer arguments](arithmetic.md), these rules terminate on finite nonnegative inputs and distinguish finite inequalities in some forward window.

## 1. What an integer row forces

If a polynomial takes integer values at integer arguments, its weighted sum over the destinations must be integral. In particular this applies to $\binom{x}{n}=x(x-1)\cdots(x-n+1)/n!$, including at negative integers. For $n\le m$ the sum would be $B E\binom{Z}{n}$. Multiplication by $B$ cannot clear an odd prime from the denominator.

The coefficients of one formal series give all these tests. Through degree $m$ use
$$
F(t)=E(1+t)^Z=\exp(k L(t)),\qquad L(t)=\tfrac12\log^2(1+t).
$$
This is simply substitution of $\log(1+t)$ in the Gaussian moment generating series. All expectations here act on polynomial coefficients. The letter $t$ records the degree of the test, not an MDN step.

Fix an odd prime $p$. Call a rational coefficient acceptable at $p$ if its reduced denominator is prime to $p$. Count factors of $p$ in $k$ and call the result $s$. We show that the first unacceptable coefficient of $F$ is exactly at degree
$$
T_{s+1},\qquad T_j=p^{\lfloor j/2\rfloor}+p^{\lceil j/2\rceil},\quad T_0=2.
$$

**First examine the exponent.** The coefficient of degree $n$ in $L$ is $(-1)^n\sum_{a+b=n}1/(2ab)$ over positive ordered pairs. To put at least $j$ factors of $p$ in $ab$ requires $a+b\ge T_j$. Indeed replacing each number by its power-of-$p$ part can only decrease the sum, and balancing the two exponents minimizes that sum at fixed total. Equality requires precisely the two balanced powers, in either order. Their contribution at $n=T_j$ has exactly $j$ factors of $p$ in its denominator, since the multiplicity is one or two and $p$ is odd. The other terms have fewer, so cannot cancel the obstruction.

It follows that the coefficients $c_n$ of $kL$ are acceptable below $T_{s+1}$, and those below $T_s$ are divisible by $p$ in the sense $c_n/p$ is acceptable. At $T_{s+1}$ the coefficient is unacceptable.

**Exponentiation leaves this first failure in place.** Factor $F$ formally as the product of $\exp(c_n t^n)$. If $c_n/p$ is acceptable then so is every $c_n^\ell/\ell!$, since $\ell!$ contains at most $\ell$ factors of $p$. For $T_s\le n<T_{s+1}$ only powers $\ell<p$ enter through degree $T_{s+1}$, because $pT_s>T_{s+1}$. No factorial in those terms causes a problem. At $T_{s+1}$ the new linear contribution is therefore the only unacceptable term. This proves the assertion.

As both balanced powers are odd, $T_j$ is also the first budget at which the odd products defining $M_m$ contain $p^j$. Hence all tests are acceptable at all odd primes exactly when $M_m\mid k$. This proves necessity and the odd-denominator part of sufficiency.

## 2. Only a few central counts need to be solved for

For $m=2$ use the binomial row. For $m=4$ the jump-3 obstruction and rows at 6 and 9, and for $m=6$ the explicit correction at 45, give all required multiples by convolution. See [the finite small cases](design.md#smallest-jumps).

From now on $r\ge4$, $M_m\mid k$. We have **$k\ge16r^2=4m^2$**. For $r=4,5$ use 315 and 1575. For $r\ge6$ the three pairwise coprime odds $2r-1,2r-3,2r-5$ divide $M_m$ by pairing with 1. Their product exceeds $16r^2$ at $r=6$ and the ratio increases thereafter.

Use the central absolute displacements $d_j=(k\bmod2)+2j$ for $0\le j\le r$. Define
$$
P_j(x)=\prod_{i\ne j}\frac{x^2-d_i^2}{d_j^2-d_i^2}.
$$
On these central positions $P_j$ is 1 at absolute displacement $d_j$ and 0 at the others. Every even polynomial through degree $m$ is a linear combination of them by interpolation in $x^2$.

**Integer repair.** Use one count per reflected pair, taking half the count at zero when present. The required weighted sums of $P_j$ on this half-row are $2^{k-1} E P_j(Z)$. These are integers.

* First $P_j$ is integer-valued on the entire displacement lattice of the selected parity. In $u$ with $x=(k\bmod2)+2u$, the central nodes and their negatives give at least $m+1$ consecutive integers where its values are 0 or 1. Finite differences extend integrality both ways.
* At any odd prime $p$, the polynomial $P_j(x)$ has acceptable coefficients in the basis $\binom{x}{n}$. To see this, for any integer $x$ choose $x'$ of the selected parity differing from $x$ by a multiple of a power of $p$ clearing the denominator of $P_j$ at $p$. Then $P_j(x)-P_j(x')$ is acceptable at $p$ by polynomial subtraction. Thus $P_j$ takes acceptable values at all integers. Its binomial-basis coefficients are successive differences at zero, also acceptable. Section 1 now gives acceptability of $E P_j(Z)$.
* At 2, the product denominator is at most $(m+1)^m<2^{k-1}$. The ordinary moments are integers. The factor $2^{k-1}$ therefore clears every power of two in the denominator.

Consequently any provisional symmetric integer row with even centre count can be corrected exactly by changing just the central $r+1$ half-counts. Add the target sum of each $P_j$ minus its provisional sum to the $j$th half-count. Interpolation makes these independent corrections. Their signs and sizes still matter.

## 3. Make the necessary corrections small

Here is an explicit bound to close the positivity gap. It is deliberately loose. Write $\phi_k(x)=e^{-x^2/(2k)}/\sqrt{2\pi k}$, and use either $P=P_j$ or $P=1$. For complex arguments $|P(z)|\le(|z|+m+1)^m$. Set $C=(4k)^m$.

**Sampling bound.** With $\epsilon=k\bmod2$,
$$
\left|2\sum_{\substack{d\equiv \epsilon\pmod 2\\ |d|\le k}}\phi_k(d)P(d)-E P(Z)\right|
\le 10 C e^{-k/2}.
$$
For $P=1$ the same estimate holds with $C=1$.

To verify this, periodize $\phi_k P$ with period 2 and evaluate its Fourier series at the selected parity. Equivalently apply Poisson summation to this rapidly decaying function. With Fourier kernel $\exp(-i\omega x)$, the full lattice error is the sum over nonzero frequencies $\omega=\pi l$, each with a phase of modulus one. Shift the integration line by $-ik\,\mathrm{sign}(l)$. The integrand is entire and the Gaussian kills the vertical sides. The modulus of each integral is at most
$$
\exp[-(\pi|l|-1/2)k]\,E(|Z|+k+m+1)^m
\le C\exp[-(\pi|l|-1/2)k].
$$
Indeed $(E|Z|^m)^{1/m}\le\sqrt{mk}$ from the even moment formula, and the triangle inequality in the $m$th mean gives the bound. The geometric sum is below $2 C e^{-k/2}$. For the omitted tails bound each side starting at $k$ by $\phi_k(x)(x+m+1)^m$ at successive integer arguments. Its logarithmic derivative is at most $-1+m/k\le-1/2$ there. Including both sides and the spacing factor 2 costs at most $4 C e^{-k/2}/[\sqrt{2\pi k}(1-e^{-1/2})]$. The stated bound follows. For $P=1$ drop the polynomial factors throughout.

**Round and repair.** Normalize the sampled weights $2\phi_k(d)$ on the finite row to sum to 1. The normalizing sum differs from 1 by at most $10e^{-k/2}$ and exceeds $1/2$. Since $|E P_j(Z)|\le C$, the error in each normalized average is at most $40 C e^{-k/2}$. Multiply by $B$, round each pair's common count to a nearest integer at least 1, round the central half-count in the same way, and put 1 at each endpoint.

In units of the full packet, rounding contributes at most $(k+2)C/2^k$. Overwriting the two endpoints costs at most another $8 C e^{-k/2}+2C/2^k$ by the Gaussian density there. Thus each provisional average differs from its target by less than $100 C e^{-k/2}$.

Changing a central pair's total fraction by the negative of this error corrects that one average exactly. Section 2 ensures the corrections are whole half-counts. To see that enough counters are available, the unrounded normalized fraction at each central cell exceeds $1/(4\sqrt{k})$ by $d_j\le m+1$, $k\ge4m^2$, $k\ge256$ and normalizing sum below 2. Even after rounding it exceeds $1/(8\sqrt{k})$. Meanwhile
$$
100(4k)^m e^{-k/2}\le100 e^{-k/4}<1/(8\sqrt{k}),
$$
because $\log(4k)\le\sqrt{k}/2$ for $k\ge256$ and $m\le\sqrt{k}/2$. The correction cannot empty a central cell. Endpoints remain untouched. All weights are now positive integers and match every required moment. This completes the proof argument.

## What the calculation buys

A previously asymptotic interpolation test becomes a single divisibility condition with one small exception. It predicts feasibility without generating a $2^k$-counter packet. The proof uses continuous analysis to choose preliminary weights. The exact answer is a finite integer stencil. It says nothing about the minimum jump when the packet size is independent of $k$, or about comparing infinite displays via sums of moments.

[Implementation and tests](followup.md) · [The lower-cost mixed-layer example](four.md)

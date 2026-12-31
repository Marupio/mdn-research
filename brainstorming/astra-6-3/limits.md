# What survives when the endpoints leave every fixed window?

**Research deduction, unreviewed.** This part is more technical than [the reader](reader.md). It describes equivalence of limiting **digit displays** of three matched tenths. It neither changes finite MDN equality nor licenses multiplication of arbitrary infinite displays. All the limits below are taken after doing the finite convolution with all endpoints retained.

## Claim

Let positive term counts $n$ tend to ordinary infinity along any sequence. Sweep the product $P_n$ forward into a fixed system of ten consecutive digits containing zero, such as $-4,\ldots,5$. Say the displays converge if every fixed cell is eventually constant.

Write $F(n)=(-1)^n\sum_k\binom nk^3$. A sequence of integers converges $p$-adically if its residues modulo every fixed power of $p$ eventually settle. There are two tests, one for $p=2$ and one for $p=5$.

1. The lengths must converge $p$-adically. Call the limit $\alpha$ at this prime.
2. If $\alpha$ is not a strictly negative ordinary integer, require convergence at this prime of **$F(n)$ and $F(n+1)$**.
3. If $\alpha=-a$ for an ordinary integer $a\ge1$, use **$F(n+a-1)$ and $F(n+a)$** instead.

These tests are necessary and sufficient. Two converging sequences give the same display exactly when the tested limits agree. Different coordinates need not be freely or independently selectable. The test characterizes sequences and distinguishes their limits. It does not enumerate the attainable tuples.

There is also a statistical result. **For each fixed finite window there is a periodic sequence of digit patterns agreeing with it at a set of term counts of natural density one.** The period can depend on the window. [No common period](reader.md) can serve all windows even in this weaker sense.

Here is the proof in stages. Parts I through III give a criterion using the full field of endpoint coefficients and the statistical result. Part IV reduces the extra field to the two Franel samples above.

## I. Isolating the three-way endpoint

Use $S=X+Y+Z$, $V=X^{-1}+Y^{-1}+Z^{-1}$, $u_i=1-S/X_i$, $f=u_Xu_Yu_Z=1-SV$ and $G_n=f^n$. These are raw Laurent polynomials. For any $t\ge1$ expand $S^{-t}$ about each of its three axes in turn. For example the X expansion is

$$
 E_X(S^{-t})=X^{-t}\sum_{\ell\ge0}(-1)^\ell
 \binom{t+\ell-1}{\ell} ((Y+Z)/X)^\ell .
$$

Write $E$ for the arithmetic mean of the three expansions. Use $E$ only on Laurent polynomials divided by powers of $S$. Each expansion commutes with formal differentiation and multiplication by Laurent polynomials, as does the mean. Individual coefficients are integers divided by three, hence integral at 2 and 5. We never multiply two bilateral coefficient arrays. The mean is chosen to preserve permutation symmetry.

Put $R_t(n)=E(G_n/S^t)$, $R_0(n)=G_n$. Then exactly
$$
 P_n=B_n-R_3(n),\qquad
 B_n=E\left(\frac{1-\sum_i u_i^n+\sum_{i<j}(u_i u_j)^n}{S^3}\right). \tag{4}
$$

**Each coefficient of $B_n$ is eventually a polynomial in $n$ over the rationals.** For a pair $i,j$ with complementary axis $k$, $u_i u_j=1+X_k S/(X_i X_j)$. Expand the $n$th power binomially. After division by $S^3$, the terms indexed by $l\ge3$ are Laurent polynomials with exponent on $X_k$ at least $l$. Only finitely many matter at a fixed cell. The first three have fixed expansion coefficients times $\binom nl$.

For the single $u_i^n/S^3$, its expansion about $i$ eventually vanishes at the given cell, since the exponent there is at most $-n-3$. The difference between any other expansion and this one depends only on
$\sum_{l=0}^2\binom nl(-1/X_i)^l S^{l-3}$. Higher terms are Laurent polynomials and agree in both. This proves the assertion. In particular $B_n$ has a definite coefficientwise limit whenever the lengths converge $p$-adically and go to ordinary infinity.

## II. Why the carry sweep loses no extra limit information here

All coefficient arrays are indexed by fixed grid positions. At either prime their coefficients live in compact $\mathbb Z_p$. We may extract joint convergent subsequences by the usual diagonal argument over countably many coordinates. Polynomial multiplication below always has at least one finite factor. Differentiation of arrays is coefficientwise, with the usual shift. Both operations pass to limits.

**Sufficiency with $G_n$.** Fix the limiting length $\alpha$ at one prime and consider two subsequential limits with the same $G$. Write $D_t$ for the difference of their $R_t$ limits. Then $D_0=0$, $S D_t=D_{t-1}$ and $D_t$ is symmetric and supported on degree $-t$. We show all $D_t=0$ for $t\le3$.

For $\delta=\partial_i-\partial_j$ we have $\delta S=0$, so $f\delta R_1=n(\delta f)R_1$. In the difference, the right side vanishes because $\delta f=-S\delta V$ and $S D_1=0$. On the left, $S\delta D_1=0$, hence $f\delta D_1=\delta D_1$. Therefore all three partial derivatives of $D_1$ agree.

Here is the small uniqueness argument this uses. The three coefficients at $-e_i$ agree by symmetry and sum to zero by $S D_1=0$. For a degree $-1$ exponent $w$ with $w_i>0$ and $w_j<0$, the derivative relation says
$$
 w_i D_1[w]=(w_j+1)D_1[w-e_i+e_j].
$$
The total of the positive exponents falls by one. Induction gives zero everywhere over the characteristic-zero field $\mathbb Q_p$. For $t=2,3$, use
$$
 f\partial_i R_{t-1}
 =n(\partial_i f)R_{t-1}-(t-1)fR_t .
$$
When $D_{t-1}=0$, this gives $fD_t=0$ and $SD_t=0$, hence $D_t=0$. Thus $G_n$ and $\alpha$ determine all the $R_t$ limits. The same argument with zero arrays shows that $G_n\to0$ forces $R_t(n)\to0$ even if the lengths need subsequences to converge.

By (4), at both primes together the raw coefficients then stabilize modulo every power of ten. A fixed digit $h$ layers above the initial layer depends on a finite backward cone of raw coefficients modulo $10^{h+1}$. At each step congruent loads give identical digits and division of their difference by ten costs just one power. This proves sufficiency.

**Necessity with $G_n$.** The [paired readings](reader.md) recover the length modulo every fixed power of ten. Suppose now that two subsequences have the same limiting digit display. Pass to joint convergent subsequences of the raw arrays, and write $\Delta P$ and $D$ for differences of the $P_n$ and $G_n$ limits at one prime. By (4), $D=-S^3\Delta P$.

If $d_j$ is the digit array on layer $j-3$ and $c_j$ its outgoing integer carry, repeated substitution into the sweep gives
$$
 S^k P_n=\sum_{j=0}^k10^j S^{k-j}d_j+10^{k+1}c_k .
$$
Thus $S^k\Delta P$ is divisible coefficientwise by $p^{k+1}$. In particular $S^jD$ is divisible by $p^{j+4}$.

One must still remove the powers of $S$. It would be unsafe to cancel $S$ on infinite arrays. Instead the exact identity $f\partial_i G_n=n(\partial_i f)G_n$ gives $f\partial_i D=\alpha(\partial_i f)D$. If $S^jD$ is divisible by $p^M$, differentiate that product and multiply by $f$ to see that $j f S^{j-1}D$ is also divisible by $p^M$. Since $f=1-SV$, the same holds for $j S^{j-1}D$. Continue down to $j!D$, retaining the scalar factors already collected. We get
$$
 v_p(D[w])\ \ge\ j+4-v_p(j!)\qquad\text{for every }j.
$$
For 5 the bound grows at least linearly. For 2 take $j=2^l-1$, when $v_2(j!)=j-l$ by summing the floors of $j/2^i$. Both estimates force $D=0$. Compactness now gives the criterion with $G_n$ in place of the Franel samples.

## III. The periodic pattern observed at density one

For either prime and any fixed $w$, $G_n[w]$ is divisible by $p^a$ for a density-one set of lengths, for every fixed $a$. Here is an elementary induction. With $q=p^k$ fixed and $n=mq+r$, $0\le r<q$, put
$$
 H=(f^q-f(X^q,Y^q,Z^q))/p .
$$
This is integral by Frobenius. Use the binomial expansion
$$
 f^n\equiv f^r\sum_{i=0}^{a-1}\binom mi p^i H^i
                 f(X^q,Y^q,Z^q)^{m-i}\pmod{p^a},
$$
omitting $i>m$. For $i\ge1$, the coefficient at $w$ uses finitely many fixed coefficients of $f^{m-i}$ at lower precision, for each fixed $q,r$. By induction they vanish at that precision outside a density-zero set of $m$. There are no such terms in the base case.

Every coordinate exponent of $f^r$ is between $-r$ and $r$. If $r+\max_j|w_j|<q$, the $i=0$ term therefore uses only the constant coefficient $F(m)$ from the high factor. For the induction at precision $a$ we need **$F(m)$ modulo $p^a$**, not merely modulo $p$. To avoid assuming the conclusion, first take $w=0$ and $q=p$. We have proved for each $r$ that
$$
 F(pm+r)\equiv F(r)F(m)\pmod{p^a}
$$
apart from a density-zero set of $m$. For $a=1$ this is exact. Iterate this congruence a fixed $L$ times. A fixed finite set of inverse images of density-zero sets under $m=\lfloor n/p^j\rfloor$ still has density zero. Among the $L$ low digits of $n$, each occurrence of 1 at $p=2$, or 2 at $p=5$, contributes at least one factor of $p$ since $F(1)=-2$ and $F(2)=10$. The fraction with fewer than $a$ such digits tends to zero as $L$ grows, by the elementary binomial count. This proves the required density result first for $F$. For general $w$, the bad residues of $r$ have proportion at most $\max_j|w_j|/q$. Let $q$ increase to conclude the induction.

Part II implies the same statistical vanishing for every fixed coefficient of $R_3(n)$. In detail, for a specified output precision some finite list of coefficients and precisions of $G_n$ being zero suffices, for all sufficiently large $n$. Otherwise a diagonal sequence of counterexamples with $G_n\to0$ would contradict the uniqueness argument. Apply the density result to this finite list.

It remains to use (4). For a fixed window only finitely many raw coefficients and a fixed precision are needed. At each such coefficient $B_n$ eventually agrees with a rational polynomial. Its values have denominators dividing three, so reduction modulo powers of ten is defined. A period for the reductions is obtained by multiplying the requested modulus by a common denominator of the polynomial coefficients and using the binomial theorem. Propagate those residues through the finite cones. This gives the periodic comparison on that window.

## IV. Replacing the endpoint field by two numbers

The remaining task is to show exactly how much of $G_n$ one needs. The constant term of $f^j G_n$ is $F(n+j)$ for $j\ge0$. Hence the proposed samples are necessary. We now show they suffice at a fixed prime.

### The shifts

The classical Franel recurrence, with our alternating sign, reads
$$
 (m+1)^2F(m+1)+(7m^2+7m+2)F(m)-8m^2 F(m-1)=0. \tag{5}
$$
See [sources](sources.md). Work on subsequential limits in $\mathbb Q_p$, so nonzero factors can be divided out even if they are divisible by $p$. For a limiting length other than a negative integer, $F(n),F(n+1)$ determine every fixed forward shift by applying (5) at $m=n+1,n+2,\ldots$. At $\alpha=-a$ start instead with the pair at $n+a-1,n+a$. Step forward from limiting index 0 and backward from limiting index −1. The required coefficients never vanish in those directions. This gives every forward shift and, in this exceptional case, any fixed backward shift as well.

### Reduction of a symmetric coefficient

Write $\langle g\rangle_m=\operatorname{ct}(g f^m)$ for the constant term. To extract a coefficient, multiply by the inverse monomial of that cell. For degree-zero tests we can impose $XYZ=1$ by writing $Z=(XY)^{-1}$, since only equal exponents then contribute to the constant term and their sum must be zero. This is an extraction device on raw polynomials. It imposes no extra equation on the MDN.

Put
$$
 s=X+Y+Z,\quad v=X^{-1}+Y^{-1}+Z^{-1},\quad
 A=sv=1-f,\quad B=s^3+v^3.
$$
The endpoint polynomial is symmetric under all axis permutations and simultaneous inversion. Average the test monomial under these symmetries. The result is a polynomial in $A,B$ over the rationals. Indeed, after multiplying by a suitable power of $XYZ$ to clear negative exponents, the symmetric polynomial theorem leaves powers $s^a v^b$ with $a-b$ a multiple of three by homogeneity. Inversion exchanges $s$ and $v$. The sums $s^{3l}+v^{3l}$ are generated recursively by $B$ and $A^3$. Only the averages have been rewritten, so this still determines each individual coefficient.

### Reducing high powers of B

On the two free variables write $D_X=X\partial_X$, $D_Y=Y\partial_Y$ (including the dependence of $Z$), and $\{g,h\}=D_Xg D_Yh-D_Yg D_Xh$. A bracket has zero constant term, by the product rule and commutation of the derivatives. Put $J=\{s,v\}$ and $K=\{A,B\}$. Direct differentiation gives $J=(X-Y)(X-Z)(Y-Z)$ when $XYZ=1$, and
$$
 J^2=D=A^2+18A-27-4B,\qquad
 K^2=W=9(B^2-4A^3)D .
$$
These are also the cubic discriminant and the change-of-variables identity. Here $D$ is local notation for the discriminant. For $j\ge0$ take the constant term of $\{A,K B^j f^m\}$. Using $2\{A,K\}=W_B$ gives
$$
 0=\left\langle \tfrac12 W_B B^j+jW B^{j-1}\right\rangle_m .
$$
The second term is zero at $j=0$. The leading coefficient on $B^{j+2}$ is $-36(j+3/2)$. This reduces all powers to degree at most one in $B$, with polynomial coefficients in $A=1-f$. It suffices to know $F(n+j)$ and $M(n+j)=\langle B\rangle_{n+j}$ for fixed $j\ge0$.

### The one remaining moment and its exceptional index

Use the three unconstrained Euler derivatives $X_i\partial_i$ before imposing $XYZ=1$. In these expressions $B$ in degree zero means $S^3/(XYZ)+XYZ\,V^3$. Their squared sum as a Laplacian applied to $A$ is $2(A-3)$, and the sum of the squares of the first derivatives of $A$ is $2(A^2-3A-B)$. Taking the constant term of the Laplacian of $f^{m+2}$ gives
$$
 (m+1) M(m)=
 \left\langle (m+1)(A^2-3A)-(A-3)f\right\rangle_m . \tag{6}
$$
This determines the moment unless the limiting index $m$ equals −1.

For that one case use the bracket $\{J s f^{l+1},v\}$ on $XYZ=1$. The constant term is zero. Use $2\{J,v\}=\partial_s D$ with $v$ fixed, and average $s^3$ with $v^3$. This gives
$$
 0=\left\langle
 (f-(l+1)A)(A^2+18A-27-4B)
       + f(A^2+9A-3B)
 \right\rangle_l . \tag{7}
$$
The terms with $B$ are $4(l+1)M(l)-(4l+11)M(l+1)$. Use $l=m-1$ with limiting index −2. The coefficient of $M(l+1)$ tends to −3, and $M(l)$ is available from (6). The necessary backward Franel shift is available from (5). This handles the exceptional index without division by a vanishing factor.

Thus every coefficient of the endpoint field has the same limit on any two convergent subsequences sharing the stated data. Compactness of the coefficient arrays finishes the proof.

## Limits of this argument

The sampling here follows a **single** common cutoff. The shifts and symmetry used above would need reconsideration for unmatched cutoffs. The equivalence uses all fixed positions and all fixed forward layers. Reading a finite window gives finite information. Nothing in the proof says a limit contains enough information to multiply it safely by every other boundary family.

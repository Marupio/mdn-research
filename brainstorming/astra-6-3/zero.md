# How much can a vanishing cutoff remember?

A cutoff can tend to infinity in the ordinary sense and to zero in the last-digit sense. Take longer and longer multiples of higher and higher powers of ten. The [reader](reader.md) then reports zeros at every fixed precision. What might still be visible?

**Deduced here.** Even with those zeros prescribed, **every infinite stream of base-five digits** can be written into the limiting display of the same product of three directional tenths. Different streams give different displays. All the displays constructed below have the same centre digit, zero. One can read any finite prefix of the hidden stream from a fixed finite patch. The complete display cannot be blank in any limit of three matched tenths.

Here "written" means selecting a sequence of finite matched term counts. This is an existence construction. The term counts grow extravagantly. I would not propose it as a storage device.

## The measuring instrument

Continue to use $S=X+Y+Z$, $f=1-S(X^{-1}+Y^{-1}+Z^{-1})$, $F(n)=[1]f^n$, and the raw product $P_n$. Let $d_j$ be the array of final digits on the total-degree layer $j-3$. For $h\ge3$ form the one integer

$$
 U_h=[X^{h-3}Y^0Z^0]\sum_{j=0}^h10^j S^{h-j}d_j .
$$

The exponents count paths, so this can be measured from a finite backward cone. By undoing $h$ stages of the sweep modulo $10^{h+1}$,

$$
 U_h\equiv [X^{h-3}]S^hP_n\pmod{10^{h+1}},
$$

where omitted exponents are zero. Suppose $n\to0$ in the last-digit sense and $n\to\infty$ ordinarily. For each $p=2,5$ and fixed precision $a$,

$$
 f(X,Y,Z)^{p^K}\equiv
 f(X^{p^{K-a+1}},Y^{p^{K-a+1}},Z^{p^{K-a+1}})^{p^{a-1}}\pmod{p^a},
 \qquad K\ge a-1. \tag{8}
$$

Apply Frobenius modulo $p$ at the inner scale, then raise to $p^{a-1}$. Each raising to $p$ gains at least one power of precision by the binomial theorem. The same applies to any integral Laurent polynomial. If $p^K\mid n$, the exponents of $f^n$ are therefore supported on that coarse lattice modulo $p^a$. On any fixed patch only its constant term can remain.

In $S^3P_n=1-\sum_i u_i^n+\sum_{i<j}(u_i u_j)^n-f^n$, the singles leave by position. The three pair terms each leave a 1 at the origin at fixed precision, by (8) and the binomial factorization in [the reader](reader.md). Thus at fixed $h$ and all sufficiently late terms,

$$
 \boxed{U_h\equiv4-F(n)\pmod {10^{h+1}}.} \tag{9}
$$

Indeed $S^{h-3}$ has coefficient 1 at the indicated pure power. This local reading recovers the two prime components of the endpoint count to any fixed precision. The constant 4 comes from one empty subset and three pairs.

## How to choose an arbitrary five-adic message

The aim is to arrange $F(n)\to z$ modulo ever larger powers of five, for any chosen $z\in\mathbb Z_5$, while forcing $F(n)\to0$ at the prime two. There are two simple tools.

**Separate blocks multiply.** If $0\le A<p^{K-a+1}$, then
$$
 F(A+p^K B)\equiv F(A)F(p^K B)\pmod{p^a}. \tag{10}
$$
All exponents of $f^A$ have absolute value at most $A$ in each coordinate. Only the origin can meet the coarse lattice of the other factor and return to the origin. Thus isolated digits far enough apart contribute independently.

**Moving one digit higher eventually preserves its weight.** Frobenius gives
$F(p^K b)\equiv F(p^{K-1}b)\bmod p^K$ for $K\ge1$ by comparing $f^p$ with $f(X^p,Y^p,Z^p)$ and raising to $b p^{K-1}$. Denote the limiting weight by $\lambda_p(b)$. To precision $p^a$ it suffices to start at position $a-1$.

For five we need just three small calculations,
$$
 \lambda_5(1),\lambda_5(2),\lambda_5(3)
 \equiv F(5),F(10),F(15)\equiv23,10,19\pmod{25}.
$$

Use two types of widely spaced digits. The order below specifies the digit values, not adjacent positions.

| Digits placed | Product of weights modulo 25 | Use |
|---|---:|---|
| 1 and 3 | $23\cdot19\equiv12$ | a generator of the units |
| 1, 1 and 2 | $23^2\cdot10\equiv15$ | exactly one factor of five |

Call the limiting weights $g$ and $t$. Modulo five, $g$ has order four. Since $g^4\equiv11\bmod25$, the binomial theorem gives $v_5(g^{4\cdot5^l}-1)=l+1$. Consequently $g$ generates every unit group modulo $5^a$. To write any specified residue $z\bmod5^a$, concatenate the required number of $t$ groups to give its valuation and a power of $g$ to give the remaining unit. For zero take $a$ valuation groups. A whole period of $g$ can always be added to keep at least one group.

Here is the part I initially worried would spoil the construction. The chosen sum of powers of five also has to satisfy conditions in base two. In **each** group reserve one digit 1 for adjustment. Place the others at arbitrarily high exponents with $5^j\equiv1\bmod 2^M$ for a chosen large $M$. Their sum in each group is 3 modulo $2^M$. The powers of five run through all residues congruent to 1 modulo 4 in this modulus. Indeed $v_2(5^{2^l}-1)=l+2$, by squaring. Hence the adjustable digit can make its group equal to **any** prescribed multiple of four modulo $2^M$, since that multiple minus 3 is 1 modulo 4. All exponents can be as large and as far apart as needed, by adding full periods. Start at positions at least $a$ and leave gaps of at least $a+1$ for (10).

For example, at precision $a$ put $b_j=j(a+2)$ for $1\le j\le a$ and take $M=b_a+a+2$. Specify the total binary residue
$$
 n\equiv\sum_{j=1}^a 2^{b_j}\pmod{2^M}.
$$
Assign this residue to one group and zero to all others. Now $10^a\mid n$. The $a$ separated binary ones each have an even weight by (8) at precision one, since $F(1)=-2$. Formula (10), including the unspecified high binary block, gives $F(n)\equiv0\bmod2^a$. The five-adic encoding is undisturbed.

Taking $a$ successively larger gives the promised family. The finite displays have cellwise convergent subsequences by diagonal extraction over a finite alphabet. Equation (9) already proves that **any** such limits from different messages disagree. In fact the whole sequence converges, as shown next. The centre itself reads zero throughout since $10\mid n$.

## A picture of the entire limit

In the notation of [Parts I and II of the limit argument](limits.md), let $z_*=(0,z)\in\mathbb Z_2\times\mathbb Z_5$ and let $E$ average the three directional expansions. The raw array converges coefficientwise in last digits to
$$
 \boxed{(4-z_*)\,E(1/S^3).} \tag{11}
$$
This is three copies of the third-place cascade, one on each axis, with the same weight $(4-z_*)/3$ per copy. The reciprocal of 3 is well defined modulo every power of ten. These are raw coefficients. Apply the same finite-cone sweep to obtain the displayed digits.

To justify (11), the pair terms divided by $S^3$ tend to $E(1/S^3)$ by the binomial expansion in Part I at limiting length 0. The single term $u_i^n/S^3$ vanishes in its own expansion. In expansion $j$ its limit is $(E_j-E_i)(1/S^3)$ by keeping the first three binomial terms. These differences sum to zero upon averaging and summing over $i$. Finally $G_n=f^n\to z_*$ coefficientwise by (8). The uniqueness argument of Part II for $R_t$ applies also to the candidate $z_*E(1/S^t)$ at $\alpha=0$. It satisfies all the differential relations there. This proves (11) and hence convergence of the carried displays. More generally (11) holds with the actual pair of limiting weights whenever both exist and $n$ tends to zero in last digits.

## Could all of it vanish?

There is an asymmetry between the primes. Here is a short obstruction to a blank limit. The reader would force $n\to0$ in last digits. Then (9) would require $F(n)\to4$ at the prime two. That last condition is impossible along such a sequence.

Write $s_2(n)$ for the number of binary ones. The elementary Strehl identity is
$$
 (-1)^n F(n)=\sum_j\binom nj^2\binom{2j}{n}
 =\sum_j\binom nj\binom j{n-j}\binom{2j}j .
$$
For the first equality expand $\binom{2j}n=\sum_k\binom jk\binom j{n-k}$, absorb the two $\binom nj$ factors and use Vandermonde's convolution on the sum over $j$. The second equality follows by factorials. Legendre's valuation formula gives $v_2\binom{2j}j=s_2(j)$ and $v_2\binom{j}{n-j}\ge s_2(n-j)-s_2(j)$ on nonzero terms. Thus every term has valuation at least $\max(s_2(j),s_2(n-j))\ge s_2(n)/2$.

Convergence to 4 forces valuation two eventually, hence at most four binary ones. Extract a subsequence with a fixed number of ones. Each successive gap can be made constant or tending to infinity by further extraction. Group together bits at fixed gaps. Each group has the form $m 2^K$ with a fixed positive odd $m$, $K\to\infty$. There must be at least two groups because one such group has bounded five-adic valuation. By (10) the limiting two-adic weight is the product of the $\lambda_2(m)$ of the groups.

Every group weight is even, and it is divisible by four if $m$ has two or more ones. For the latter claim, pair the cube terms at $j$ and $N-j$ in the Franel sum for $N=m2^K$ with $K>0$. The central binomial coefficient is even. Exactly $2^{s_2(m)}$ binomial coefficients are odd by the binary digit expansion of $(1+x)^N$ modulo two. With two or more ones the odd pairs make a multiple of four, as do the even cubes.

So there must be exactly two groups and both must have $m=1$. But $\lambda_2(1)\equiv F(32)\equiv26\bmod64$. Its square is **36 modulo 64**, whereas 4 is required. This contradiction excludes a completely blank limit. It also implies that some finite fixed window must retain at least one nonzero digit for all sufficiently large counts. This compactness argument does not locate the smallest such window.

The same sparse-bit argument shows that, over length zero, the possible two-adic weights form at most a countable set. Any nonzero limit bounds the number of binary ones and hence comes from finitely many fixed groups. The five-adic projection contains every five-adic integer. The simultaneous constraints on the two weights away from the family $(0,z)$ remain open here.

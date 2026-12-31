# No finite list of powers is enough

This is the result I would most want checked by another mathematician. It grew out of [the failure of squaring](square.md). **Deduced here, unreviewed.** The proof is constructive but the lengths in it can be huge.

For every prime $L\ge7$ there are two sequences of matched cutoff lengths, both tending to zero in last decimal digits and to infinity ordinarily, with the following properties.

- For every $r=1,\ldots,L-1$ the canonical digit displays of $P_n^r$ settle cell by cell to the **same** limit in both sequences.
- At power $L$ a single specified digit, $(-3L,0,0)$, settles to **different** values. One can also take subsequences on which all powers have limits.

In particular one cannot make arbitrary future multiplication well defined merely by saving the limiting grids of some fixed finite list of positive powers, even with the limiting last digits of the length too. This does not rule out a different encoding, or an arithmetic retaining the finite families. The operands here are all copies of one and the same finite $P_n$, with all products taken before limits.

## 1. Reduce to simultaneous counts of letters

Use $Q_n=S^3 P_n=\prod_i(1-u_i^n)$ and $K_r(n)=[1]Q_n^r$ as in [the lemma on powers](square.md). That lemma makes the display limit at trailing-zero lengths a function of $K_r(n)$ in last digits. In particular, the raw digit on $(-3r,0,0)$ is eventually $K_r(n)/3$ modulo ten. Division by three is legal modulo ten.

Write $A(a,b,c)=[1]u_X^a u_Y^b u_Z^c$ for the signed balanced word count. Write $F(m)=A(m,m,m)$. On expanding the three binomials,
$$
 K_r(n)=3\binom{2r}{r}-2+
 \sum_{i,j,k=1}^r (-1)^{i+j+k}\binom ri\binom rj\binom rk A(in,jn,kn). \tag{13}
$$
Indices with a zero contribute only the empty choice and the three ways to choose two equal positive indices. Summing their squared binomials gives the initial constant.

The plan is to send **every** positive-triple count with $1\le i,j,k\le L$ to zero at both primes, with the single exception $(L,L,L)$ at five. We can change its residue while leaving all the lower powers untouched.

Two observations, both valid for signed counts, make this possible.

- By [digit separation](centre.md) modulo five, finding **one digit** of the three arguments where one digit exceeds the sum of the other two, or the triple equals $(2,2,2)$, makes the full count zero modulo five. The first case cannot balance. The second has signed count 10. At the same time $F(b)$ is nonzero modulo five exactly when $b$ has no base-five 2.
- For fixed $i,j,k$, $A(in,jn,kn)$ is the constant term of $g^n$ for $g=u_X^i u_Y^j u_Z^k$. Each exponent of $g$ lies between $-3L$ and $3L$. The [separated-block proof](zero.md) applies to this $g$. Explicitly, at precision $p^a$, if $n=N+p^B m$ and $3L N<p^{B-a+1}$, the constant term for $n$ is the product of the two constant terms for $N$ and $p^B m$ modulo $p^a$. This follows from (8) there. Positions $B$ can be made arbitrarily large. Hence any finite list of positive integer blocks can be separated sufficiently for all the finitely many triples at once, even with a further congruence constraint on each position modulo a fixed integer.

Consequently a block $m$ for which $A(im,jm,km)$ vanishes modulo five can be repeated $a$ times at separated positions to force divisibility by $5^a$. Frobenius preserves the single-block residue under shifting. We must choose blocks with $F(Lm)\ne0\bmod5$.

## 2. The crucial block lemma

**Claim.** For each triple in $\{1,\ldots,L\}^3$ other than $(L,L,L)$ there is a positive integer $m$ such that
$$
 A(im,jm,km)\equiv0\pmod5,\qquad F(Lm)\not\equiv0\pmod5.
$$

Here is a way to place a chosen digit in a product of integers. Let $\delta$ be 0 or 1 and let $t$ be any residue modulo $L$. We can make $Lm$ free of base-five 2s while simultaneously giving the numbers $xm$ for $x=i,j,k$ the following digits at a common position:
$$
 \left\lfloor\frac{x(5t+\delta)}{L}\right\rfloor\bmod 5. \tag{14}
$$
Choose $T\equiv t\bmod L$ with only zeros and ones in base five. This is possible by summing distinct powers of five with exponents divisible by the order of five modulo $L$. Take $D=5T+\delta>0$. Choose $B$ large and divisible by that order. Put $Lm=5^B D+d$, where $d\equiv-D\bmod L$ also uses only zeros and ones. Since $d$ can be chosen before $B$, require $d/5^B<1/L$. Then adding $xd/(L5^B)$ cannot change $\lfloor xD/L\rfloor$ for $x\le L$. The base-five digit at $B$ is precisely (14). The two parts of $Lm$ have disjoint digits and avoid 2.

It remains to choose $t,\delta$ producing a forbidden digit triple. For $\delta=0$, write
$$
 b(x)=\lfloor 5(x\bmod L)/L\rfloor,
 \qquad h=\lfloor L/5\rfloor
$$
using residues $0,\ldots,L-1$. The three digits are $b(ti),b(tj),b(tk)$. In particular the residues from 0 through $h$ are exactly those with digit zero.

**All three indices below $L$.** Suppose that for every $t$ the digits avoid the two forbidden conditions. Normalize one index to 1 by multiplying all indices by its inverse modulo $L$ and varying $t$ as before. Call the other normalized indices $y,z$. For $t=1,\ldots,h$ the first digit is zero, so $b(ty)=b(tz)$. Otherwise the larger digit exceeds the sum of the others. In particular the least absolute residue of $t(y-z)$ has magnitude at most $h$ for every such $t$.

This forces $y-z=0,\pm1\bmod L$. Indeed let the magnitude at $t=1$ be $d\ge2$. Then $d\le h$ and $t=\lfloor h/d\rfloor+1\le h$ gives $h<td\le2h<L/2$, a contradiction. If $h=1$ the conclusion already follows at $t=1$.

Apply this after normalizing each index in turn.

- Three distinct indices would require each of the three to be the difference of the other two up to sign. Equivalently at least two different indices would each equal the sum of the other two modulo $L$, forcing twice a nonzero index to vanish. Impossible.
- For two equal indices normalization gives $(1,1,2)$ up to permutation, since the distinct one can be neither 0 nor 1. At $t=h$ the first two digits are zero and the last positive because $2h>h$ and $2h<L$.
- For three equal indices normalize to $(1,1,1)$. Taking $t=(L-1)/2$ gives $(2,2,2)$ for $L\ge7$.

**At least one index equals $L$.** If two do, their two digits are zero at $\delta=0$, and the third can be made nonzero. If just one does, write the other two as $j,k<L$. To avoid a forbidden triple would require $b(tj)=b(tk)$ for every $t$. Multiplication by $kj^{-1}$ would then permute $\{1,\ldots,h\}$ modulo $L$. Its sum $h(h+1)/2$ is nonzero modulo the prime $L$, so the multiplier is 1 and $j=k$.

Finally for $(L,j,j)$ take $\delta=1$. Choose $t$ so $j(5t+1)\equiv j\bmod5$ has representative $j\bmod5$ modulo $5L$. More explicitly solve $jt\equiv-\lfloor j/5\rfloor\bmod L$. Formula (14) now gives $(1,0,0)$, since the representative is at most 4 and $L\ge7$. This proves the claim.

## 3. Construct the two sequences

Work at stage $a\ge1$. Choose one block per triple by the claim. At separated base-five positions use **$4a$ copies** of each. This forces every unwanted positive triple to vanish modulo $5^a$, while $F(Ln)\equiv1\bmod5$ by Fermat's theorem.

Include four more copies of the odd block
$$
 m_o=\frac1L\sum_{s=1}^L 5^{s e},\qquad e=\operatorname{ord}_L(5).
$$
It is an integer and odd, and $F(Lm_o)\equiv3^L\ne0\bmod5$. The four copies preserve the top residue. In the second family only, add the block
$$
 m_*=\frac1L\sum_{s=1}^L(5^{2se}+3\cdot5^{(2s+1)e}).
$$
This integer is divisible by four. Its top weight is $(3\cdot4)^L\equiv2^L\ne1\bmod5$. All positions can start at or above $a$ so that $5^a\mid n$.

**A binary constraint, without disturbing the five-adic one.** Choose $2^{d-1}>L$ and use the binary block $m_b=2^d-1$. For any $1\le i\le L$, $i m_b=(i-1)2^d+(2^d-i)$ has bit $d-1$ set. Thus every triple of positive indices has the digit $(1,1,1)$ there, whose signed count is −2. Prescribe the low binary digits of $n$ to be $a$ widely separated copies of $m_b$, all starting at positions at least $a$, followed by enough zeros that any unspecified higher part is separated as well. Call the prescribed residue $R\bmod2^M$, making $R$ divisible by four. The block product argument forces every positive-triple count, including the top one, to vanish modulo $2^a$.

To meet this constraint, leave one copy of $m_o$ adjustable. Put every other base-five block at an arbitrarily high, sufficiently separated position divisible by the order of five modulo $2^M$. The sum of their values is $-m_o\bmod4$. Hence the remaining block needs a multiplier congruent to 1 modulo four, after division by the odd $m_o$. Powers of five exhaust all such residues modulo $2^M$ by $v_2(5^{2^l}-1)=l+2$. Its position can be taken still farther out. This imposes the binary constraint exactly.

We have obtained $10^a\mid n$. For every $r<L$ equation (13) gives $K_r(n)\equiv3\binom{2r}r-2\bmod10^a$ in **both** sequences. At power $L$ the only surviving extra term modulo five is $(-1)^{3L}F(Ln)$, with respective weights 1 and $2^L$. The two origin counts remain even. The lemma in [the square experiment](square.md) now gives distinct eventual digits at $(-3L,0,0)$ and identical limits of all the lower powers, as asserted. Diagonal subsequences may be taken over the countable list of powers and cells to get convergence for all powers.

## A finite check at seven

For $L=7$ one need not build the blocks by the proof of the claim. The following six suffice. The last column counts the other positive sorted triples still nonzero modulo five at **every** multiplier tried so far. [Direct word counts](blocks.py) use the binomial sum for the three words, independently of (14).

| $m$ | $F(7m)\bmod5$ | Remaining from 83 |
|---:|---:|---:|
| 3 | 3 | 31 |
| 4 | 2 | 16 |
| 7 | 3 | 6 |
| 12 | 2 | 4 |
| 13 | 3 | 2 |
| 17 | 4 | 0 |

One may use an existing odd block for adjustment and 4 as $m_*$. With that choice the two top weights are 1 and 2. The predicted seventh-power digits are 6 and 4 in residue notation, or −4 and 4 in the signed convention. The finite test checked this block table and the digit step for every prime from 7 through 41. It did **not** materialize the very long sequences of MDN grids in the construction.

The result answers the question at the end of the square experiment. [The next experiment](coupling.md) tests agreement of all separate powers. It leaves a different one. What infinite data would be sufficient for *all* future multiplication, including mixing with another family? Recovering the entire list of separate powers only tests one operand at a time.

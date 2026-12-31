# Reading a distant cutoff without looking at the edge

**Deduced here.** Take one decimal tenth along each of X, Y and Z with a common term count $n$. A few small triangles of displayed digits let you read the final $k$ decimal places of $n$, for **every** $n>3\cdot5^{k-1}$. The sample locations depend on $k$ alone. Nothing at the moving boundary needs to be located. This is a theorem about the [finite product](../../research/carry_geometry/triple_fractions.md) and the forward sweep, independent of the choice of digit representatives modulo ten.

This was my favourite reversal. I had been trying to calculate the effect of the three endpoints more and more accurately. Eventually I realized I could make the grid subtract it for me.

## Lay down a triangle

Take a point $w$ on the total-degree layer zero. Walk **back** three single steps, each chosen from X, Y and Z. Sum the digit you land on over all 27 ordered paths. The ten possible destinations have weights

~~~text
              1
            3   3
          3   6   3
        1   3   3   1
~~~

Call the sum $T(w)$. More precisely the digit at $w-(i,j,k)$ has weight $3!/(i!j!k!)$ for $i+j+k=3$. Every digit used lies on the original product layer $x+y+z=-3$.

Now put down **the same triangle** under the opposite point $-w$ and subtract. The anchor points are opposite. Both triangles walk backwards.

For positive integers $a,b$ with $a+b<n$, the reading is

$$
\boxed{D(a,b)=T(-a,-b,a+b)-T(a,b,-a-b)
\equiv \binom na\binom nb\pmod {10}.} \tag{1}
$$

## A worked reading

![The two paired measurements on a seven-term product](reader.png)

The following data are from a seven-term product. For checking by hand, rows list increasing $i$ from 0 to 3, and columns increasing $j$ from 0 to $3-i$. I used residues 0 through 9. Replacing a 9 by −1 changes a sum by a multiple of ten.

~~~text
   Weights      T(−1,−1,2)    T(1,1,−2)     T(−1,−2,3)    T(1,2,−3)
   1 3 3 1        3 2 6 1       0 8 6 9       2 6 1 2       2 0 8 6
   3 6 3          2 9 1         8 0 2         9 1 4         1 8 0
   3 3            6 1           6 2           1 5           1 6
   1              1             9             4             1
                sum 113       sum 114       sum 92        sum 105
~~~

The first difference is $-1\equiv9$, the second $-13\equiv7$. These are the last digits of $7^2$ and $7\binom72=147$. Here is how to read the unknown length back.

1. Its square is odd, so the length is odd.
2. Modulo five the readings are 4 and 2. Their ratio $2/4$ is $3\bmod 5$, because $4\cdot3\equiv2$. That ratio is $(n-1)/2$. Thus $n\equiv 1+2\cdot3\equiv2\pmod5$.
3. The only odd last digit congruent to 2 modulo five is **7**.

The centre of this very product shows 3. Both 27 and 127 terms also give centre digit 3. The paired readings at larger spacings distinguish them.

## Why it works

Let $P_n=H_X(n)H_Y(n)H_Z(n)$ be the raw finite product in the notation of [the centre calculation](centre.md). To count three backward steps, take the coefficient of $X^{w_x}Y^{w_y}Z^{w_z}$ in $S^3P_n$ with $S=X+Y+Z$. Modulo ten the digits give exactly this coefficient because nothing carries into layer $-3$. We extract coefficients **before** imposing any scalar substitution for $S$. Treating $S^3$ as a scalar during this operation would destroy the measurement.

Use the three exact endpoint identities $S H_i=1-u_i^n$, $u_X=-(Y+Z)/X$ and cyclically. Multiplying gives

$$
 S^3P_n=1-\sum_i u_i^n+\sum_{i<j}(u_i u_j)^n-f^n,\qquad
 f=u_Xu_Yu_Z=1-(X+Y+Z)(X^{-1}+Y^{-1}+Z^{-1}).
$$

Look at $(-a,-b,a+b)$ and its opposite.

- The 1 misses both. Each single endpoint has one exponent $-n$, so it too misses both.
- A pair of endpoints lies in a sector with at most one positive coordinate. Only the XY pair can reach the first point. Its factorization is
  $$
  (u_Xu_Y)^n=(1+Z/X)^n(1+Z/Y)^n .
  $$
  The coefficient is exactly the product of binomials in (1). No pair can reach the opposite point.
- Simultaneously reversing all three shifts exchanges the two parentheses in the expression for $f$. **The entire three-way term is identical at opposite points**, even when the individual coefficients are enormous. Subtraction cancels it over the integers.

That proves (1). It also explains both restrictions. With a zero offset the two points are related by permutation and give the same sum. At $a+b=n$ a single endpoint can intrude. With $a=1,b=2,n=3$ the observed difference is 6, while using (1) out of range would predict 9.

## Read as many places as you like

For a prime $p$, write $n=\sum c_jp^j$. In arithmetic modulo $p$,
$(1+t)^n=\prod_j(1+t^{p^j})^{c_j}$. Comparing coefficients gives the needed cases of Lucas's theorem.

- With $h=2^j$, $D(h,h)\bmod2$ is $c_j^2=c_j$ in base two.
- With $h=5^j$, put $A=D(h,h)$ and $B=D(h,2h)$ modulo five. They are $c_j^2$ and $c_j\binom{c_j}{2}$. If $A=0$, the digit is zero. Otherwise $c_j=1+2B/A\bmod5$.

Read the first $k$ digits in both bases and combine the two remainders by the Chinese remainder theorem to get $n\bmod 10^k$. This takes at most $60k$ cell visits before overlaps, at distances of order $5^{k-1}$ from the origin. It needs a growing field of view to read more places. Each *fixed* precision fits in one fixed window. No assumption about random depths, typical behaviour, or a special subsequence is involved.

If a single period $L$ worked eventually on **every** fixed window, then $10^k$ would divide $L$ for every $k$. This is impossible, even if each window may have its own density-zero exceptional set. For a given $k$, compare two sufficiently large counts $n,n+L$ outside the union of the finitely many exceptional sets and their translates. The same argument using only $2^j$ recovers a bit whenever $n>2^{j+1}$.

## What the reading misses

Knowing every fixed precision of the length in a limit still does not determine the limiting display. Here are two sequences with the same limiting final decimal digits. For $k\ge1$ put $L=2^k$ and

$$
 n_A=2+5^k(5^L-1),\qquad n_B=2+5^k(5^L-1)/2.
$$

Both are $2\bmod10^k$. Repeated squaring gives $2^{k+2}\mid 5^{2^k}-1$. The nonzero high block in base five comprises $L$ fours in A and $L$ twos in B. The [centre rule](centre.md) gives weight 1 for A and 0 for B. Their centres read **2 and 4 respectively**, for every $k$. Already $k=1$ gives 122 and 62. Taking cellwise convergent subsequences preserves the disagreement. The [limit calculation](limits.md) identifies what else has to be recorded.

## Checks

[The decoder](read_depth.py) gets a callable supplying one digit at a time. It receives no length or endpoint positions. The first check uses the existing three-direction finite convolution and then the signed digit convention. The larger examples use a separate coefficient formula from [the moment calculation](laguerre.md). The decoder itself is identical in both cases. The bound on $n$ is a hypothesis, so the test harness supplies the requested precision.

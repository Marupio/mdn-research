# One more bit changes who can tell

Take the four new binary inputs on the last source row and call them
$A,B,C,D$. Suppose everyone knows all the earlier pulses. Subtract that
known part of the snapshot, then remove the common factor of eight from
the integer numerators. At step seven the coefficients from that last
row are the convolution with $[1,4,6,4,1]$. Site 3 alone reads

$$4A+6B+4C+D.$$

* With one low bit you see $D$.
* With two you see $D$ and $B$.
* With three, subtract $6B+D$ and you see $A+C$ modulo two. You know
  whether the four inputs have odd or even sum, even though you may
  never know which of $A,C$ was one.

Choose one of the eight even rows uniformly, or one of the eight odd
rows uniformly. In the first two observations the two distributions
are identical. In the third their supports are disjoint. That sharp
change caught my attention.

This is an abstract [secret-sharing](sources.md) experiment. It needs
genuine random choices and a precisely specified view. At one bit the
mechanism is just XOR sharing with repeated shares. There is no new
cipher here. The interesting part is which observations of the **same
physical splitting rule** destroy the privacy property.

## Two different thresholds

**Deduced here, unreviewed.** Take $k=2^a\ge8$ binary inputs in the last
source row, $N=Mk$ terminal sites with $M$ a power of two at least two.
Earlier rows are known. Encode the secret bit by drawing the last row
uniformly from words of the prescribed parity. Scale the snapshot as
[before](snapshot.md). Subtract the known part and divide by $2^{k-1}$.
Give each observer the lowest $r$ bits of a single resulting integer.
Equivalently supply the bottom $k-1+r$ bits of that site's scaled reading.

| Bits $r$ after subtraction | Fewest sites that can learn anything about parity | Fewest that can always recover parity |
|---:|---:|---:|
| 1 | $k$ | $k$ |
| 2 | $k/2$ | $k/2$ |
| 3 | $k/4$ | $k/4$ |
| 4 | $k/8$ | $k/4$ |

These are **best placements**. Learning something means that the two
probability distributions differ. Always recovering means that their
supports are disjoint. At four bits those questions have different
answers. For $k=4$ the first three lines apply.

### Why there is no leakage below the first threshold

Write $d=N-k=(M-1)k$. Source $j$ contributes $\binom{d}{i-j}$ at site
$i$, counted as zero out of range. For $0<l\le d$,

$$\binom dl=\frac{d}{l}\binom{d-1}{l-1}.$$

The power of two dividing $d$ is exactly $2^a$. Hence a nonzero tap
modulo $2^r$ must have index divisible by
$h=2^{\max(a+1-r,0)}$. Each site sees only sources in its residue class
modulo $h$. If one class is missing, flipping a single unseen input
pairs the two parity populations without changing any observation.
This proves equality of the **whole joint distributions**.

### Which sites first learn something?

For $1\le r\le a+1$ take sites $k-h,\ldots,k-1$. Each covers its own
group of $2^{r-1}$ inputs. All its coefficients within that group are
nonzero modulo $2^r$. Indeed the taps are $l=0,h,2h,\ldots,k-h$.
For $0<l<k$, $\binom{d-1}{l-1}$ is odd. In binary,
$(1+z)^{d-1}=(1+z^k)^{M-2}(1+z)^{k-1}$ and the first $k$
coefficients are all one. Thus the power of two dividing $\binom dl$
is exactly $2^{a-v_2(l)}$ in this range, where $v_2$ counts factors of two.

For a direct way to witness unequal probabilities, set $w$ to a primitive
$2^r$-th root of unity and give each input the coefficient $c_j$ of the
selected sensor that sees it. Subtract the sum of $w$ raised to the
combined reading over all odd words from the corresponding sum over all
even words. The result factors as

$$\sum_{x\in\{0,1\}^k}(-1)^{\sum_jx_j}w^{\sum_j c_j x_j}
=\prod_j(1-w^{c_j})\ne0.$$

Equal observation counts would have given zero. This proves the first
threshold for **every** $r$ (for larger $r$, keep the lower bits).
It says nothing about the size of a small statistical advantage.

### Why the first three levels give certainty

At one bit we obtain one input per site. At two the two tap coefficients
in each group are $1,2$ modulo four. Thus $k/2$ sensors recover the
**whole** final row. At three bits the four coefficients are
$1,4,c,4$ modulo eight, with $c=2$ or $6$. Recover the inputs attached
to 1 and $c$ by reducing modulo four. Subtract those contributions.
The remaining bit gives the parity of the other two. Combine groups.

### Why the fourth level stops helping with certainty

Now $h=k/8$. Consider one sensor in one class modulo $h$. It sees eight
potential inputs. If any coefficient vanishes modulo 16, flipping that
input suffices to make the parity ambiguous. Otherwise the tap indices
divided by $h$ are eight consecutive integers. All four odd ones must
lie in the same block $8q,\ldots,8q+7$ with $q$ even.

To check that last step, write $l=qk+u$ with $0<u<k$. The parity of
$\binom{d-1}{l-1}$ is the parity of $\binom{M-2}{q}$ by the binary
factorization above. For $0\le q\le M-2$ this is odd exactly for
even $q$, because $M-2$ has every binary digit set except the lowest
within its $\log_2 M$ places. At an odd multiple of $h$ we already
have a factor of eight from $d/l$, so odd $q$ would give zero modulo
16. Two adjacent blocks cannot both have even $q$.

The four odd positions have weight 8 modulo 16. Between them are two
positions at offsets 2 and 6 in the block, both with weights in
$\{4,12\}$. If those weights are equal their sum is 8 modulo 16.
If they are different their difference is 8. Either way we can change
both associated input bits and compensate by flipping one weight-8 bit.
Three flips change parity and keep the reading.

Consequently a group with a single site cannot always determine parity.
The groups are disjoint, so at least two sites per class are needed.
The three-bit construction already works with that many. This proves
the fourth line.

### How much does the fourth bit actually reveal?

Take an unbiased secret, so **all** binary last rows are equally likely.
For 16 sources and 32 terminal sites, one sensor cannot beat a coin toss.
Two well-chosen sensors predict parity correctly $5/8$ of the time, three
reach $3/4$, and four are always right. [Direct enumeration](advantage.py)
checked every one of the 65,536 rows using sites ending at 15.

Here is the exact optimal prediction rate for $s$ sensors chosen in advance
at four residual bits. Keep $h=k/8$.

$$
P_{\rm correct}(s)=
\begin{cases}
1/2 & s<h,\\
(1+2^{s-2h})/2 & h\le s\le 2h,\\
1 & s\ge2h.
\end{cases}
$$

To see why, look at one fully supported group of eight. Its coefficients
modulo 16 consist of one odd weight, one weight equal to twice an odd
number, two at four times odd numbers and four at 8. The first two inputs
are read exactly using the bottom two bits. Subtract them and divide by
four. What remains modulo four has the form

$$\alpha U+\beta V+2W,\qquad \alpha,\beta\in\{1,3\},$$

where $W$ is the parity of four independent bits. We see the parity of
$U,V$ immediately. For one of the two equiprobable parities of $U,V$,
the two possible assignments give the same weighted sum modulo four.
Then $W$ is known. For the other parity, the two sums differ by two,
so either value of $W$ is equally likely. If $\alpha=\beta$ it is the
odd case that determines $W$. Otherwise it is the even case. Thus
a single fully supported sensor either settles its group's parity or
leaves it perfectly fair, with probability one half each. A missing tap
only makes the prediction worse.

Different groups use independent input bits. If all $h$ groups are
represented with $s$ sensors, at least $2h-s$ groups have just one sensor.
All their parities must be settled to beat a fair guess on the whole
word. The probability they all settle is at most $2^{s-2h}$. This gives
the upper bound. It is attained by using sites $k-h,\ldots,k-1$ and
adding the preceding $s-h$ sites. Every doubled group gets the two
three-bit measurements that already determine its parity. All remaining
groups have one fully supported sensor each.

For $k=64$ there are eight groups. The first eight observers to gain
anything, optimally placed, have accuracy $257/512$, about 50.20%.
The distinction between a detectable dependence and a useful prediction
is substantial here.

### Even exact measurements can leave ambiguity

For eight inputs and 16 terminal sites, the only sites that can see every
input are 7 and 8. At either one, $\binom83=56=\binom82+\binom86$.
One pulse and two pulses can therefore give exactly the same reading.
Yet zero at site 7 forces the all-zero row, so a single exact reading
can still reveal something.

[parity.py](parity.py) checks all 256 observer subsets in the first
eight-site example, the threshold constructions, missing-class cases,
and the nonzero four-bit patterns for several sizes. No production
security or novelty claim follows from these examples.

[Back to the walk](README.md)

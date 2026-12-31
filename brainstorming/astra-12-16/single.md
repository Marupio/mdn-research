# How long until one sensor knows everything?

Try only three rows of binary injections. At time seven, site 2 has
a numerator over 128 given by the sum of the weights at the sites where
you injected.

~~~text
               21
            30    12
         40    20     4
~~~

Every one of the 64 subset sums is different. For instance, a single
pulse at the top has reading $21/128$. A single one at the centre of the
bottom row gives $20/128$. The two histories have the same total mass.
This is already a warning about precision.

Here are the first times for which *some* single site recovers everything.
I found each by exhaustive integer subset-sum tests, including all
earlier sites and times. Powers of two minus one look enticing until
the last line.

| Source rows $k$ | Injections possible | Histories | Earliest step $T$ | One site | Closest separation there |
|---:|---:|---:|---:|---:|---:|
| 2 | 3 | 8 | 3 | 1 | $1/8$ |
| 3 | 6 | 64 | 7 | 2 | $1/128$ |
| 4 | 10 | 1,024 | 15 | 4 | $2/32768$ |
| 5 | 15 | 32,768 | 27 | 4 | $2/2^{27}$ |

[Bounded search and constructive check](one_sensor.py). We assume exact
binary splitting. At the four-row site the two numerators 4488 and 4490
both occur. Arbitrary measurement errors of $1/32768$ of a unit pulse
can make those cases indistinguishable.

## One sensor eventually suffices, with an exponential wait

**Deduced here, unreviewed.** In this specific split process the least
time for one exact point sensor to resolve all binary source histories is
$2^{\Theta(k)}$ as a function of the number $k$ of input rows. The upper
and lower bounds below are deliberately loose. The measurement time can
be chosen, the site is fixed before observing, and the output is an exact
rational number.

**Construction.** Let $F_0,\ldots,F_{k-1}$ be the integer numerators at
time $k-1$. Each is between zero and $M=k2^{k-1}$ since a row of bounded
inputs adds at most one at any receiving site under averaging. Wait
$D=(M+2)(k-1)$ additional steps. At site $k-1$ the new numerator is

$$\sum_{j=0}^{k-1} F_j \binom{D}{k-1-j}.$$

For $1\le r\le k-1$, the ratio of consecutive weights
$(D-r+1)/r$ exceeds $M+1$. Even with all coefficients at their largest,
the smaller weights together contribute less than the next weight.
Successive integer divisions therefore recover every $F_j$.
[The snapshot inverse](snapshot.md) gives the history. The one-row
case is immediate.

**Obstruction.** A tempting estimate would count all binary places in
a numerator of size $2^T$. At a fixed site the weights share so much
structure that this greatly overcounts the readings.

Let $(a)_s=a(a-1)\cdots(a-s+1)$, with $(a)_0=1$. Multiply the integer
numerator at site $i$ by the common positive factor
$(T)_{k-1}/\binom Ti$. Each source weight becomes

$$
  2^t\binom{T-t}{i-j}\frac{(T)_{k-1}}{\binom Ti}
  =2^t(i)_j(T-i)_{t-j}(T-t)_{k-1-t}.
$$

This is a nonnegative integer even for sources out of reach, which give
zero. For each $t$, the sum over $j$ of the original binomials is at
most $\binom Ti$ by the binomial convolution with the additional weights
$\binom tj\ge1$. Thus the entire rescaled reading has at most
$1+(2^k-1)(T)_{k-1}$ possibilities. In particular for $k\ge2$,

$$
  2^{k(k+1)/2}\le 1+(2^k-1)T^{k-1}
  \quad\Longrightarrow\quad T\ge 2^{k/2}.
$$

For the last implication, $(2^{k(k+1)/2}-1)/(2^k-1)$ is at least
$2^{k(k-1)/2}$. This proves the exponential lower bound despite allowing
infinite measurement precision.

The same count at $s$ fixed sites gives the necessary bound
$[1+(2^k-1)(T)_{k-1}]^s\ge 2^{k(k+1)/2}$. If $T$ grows only polynomially
in $k$, at least order $k/\log k$ exact point readings are necessary.

## Precision is a separate limit

The unscaled field at one site lies in $[0,k]$. If every history gives
a different reading, some pair must be within
$k/(2^{k(k+1)/2}-1)$ of each other. Even a miraculous improvement in
the observation time would leave this limitation. With $k$ exact sensors
a related packing argument still forces some pair within order
$k2^{-(k+1)/2}$ in maximum norm. Partition each coordinate into
$\lceil 2^{(k+1)/2}\rceil-1$ intervals and count boxes.

This is why I would start with a digital field. For the selected-bit
experiment one may propagate the scaled integers modulo $2^k$ throughout.
An analog instrument has to resolve the relevant bits of the physical
field before extracting them. The bit count in the saved file is no
promise about the instrument's required precision.

[Back to the walk](README.md)

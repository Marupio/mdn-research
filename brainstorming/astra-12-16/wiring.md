# Can the sensors choose their bits ahead of time?

Four source rows, eight terminal sites. Keep only the indicated bits at
each terminal site. Bit zero is the least significant. The site numbers
stay fixed while the reader moves.

~~~text
 site       0  1  2  3    4  5  6  7
 bit 0      ■  ·  ·  ·    ■  ·  ·  ·
 bit 1      ■  ■  ·  ·    ■  ■  ·  ·
 bit 2      ■  ■  ■  ·    ■  ■  ■  ·
 bit 3      ■  ■  ■  ■    ■  ■  ■  ■
~~~

For the example in [the snapshot experiment](snapshot.md), these are
the eight recorded strings, most significant retained bit first.

~~~text
          0101  100  11  1     0111  001  01  1
~~~

Each consecutive group of four sensors gives exactly ten bits. We can
start at site 2 and use the strings 11, 1, 0111 and 001. We can even
take any one sensor from each residue class modulo four. The two blocks
look different, yet they tell us exactly the same history.

Try **three** rows with the same eight sensors. Each individual strip of
three sensors can report all six injections in six bits. Can you wire the
sensors **once** so that all six possible strips work like that? No.
[Exhausting the six-bit choices](masks.py) found 6, 6, 7, 7, 6, 6 valid
masks for the respective strips. None agree on every overlap.

## The fixed-selection theorem

**Deduced here, unreviewed.** Let $N$ be a power of two, $N\ge2k$.
There are $k$ rows of binary injections. Each sensor at time $N-1$ keeps
a fixed subset of the low $k$ bits of its scaled reading. Require that row
$t$ be recoverable by the time bit levels 0 through $t$ have been read. Each consecutive
length-$k$ strip must recover **every** history, using precisely
$k(k+1)/2$ bits in that strip. This is possible if and only if $k$ is a
power of two.

The restriction to individual bit selections matters. No nonlinear local
encoder, extra bits or adaptive readout is included in the impossibility.

### Sufficiency and correction

If $k$ is a power of two, at site $i$ keep all bits from $i\bmod k$
through $k-1$. At layer $t$ subtract the predicted earlier contributions
as [before](snapshot.md). Write the unknown layer as $D_t(z)$. In binary
the residual polynomial at bit $t$ is

$$
 (1+z)^{N-1-t}D_t(z)
 =
 \underbrace{(1+z^k+z^{2k}+\cdots+z^{N-k})}_{N/k\text{ copies}}
 (1+z)^{k-1-t}D_t(z) \pmod2.
$$

Indeed $(1+z)^k=1+z^k$ by repeated squaring and similarly for $N$.
The small block on the right has degree below $k$. Its first $t+1$
coefficients determine $D_t$ by triangular substitution because the
multiplier has constant coefficient one. Every length-$k$ strip gives
one copy of each required coefficient, in a known order. This proves
recovery. The record has exactly as many bits as the history, so it is
also a bijection on every strip.

Let $M=N/k$. At each residue class we have $M$ copies of the required
**residual bit** once earlier layers are known. Hence a majority vote
corrects $e$ bad sensors and $r$ known missing ones in that class if
$2e+r<M$. Induct on layers. If one whole class is missing, toggle the
corresponding source on the very last row. Only that class changes.
Consequently the minimum distance, counting a changed sensor as one,
is exactly $M$. At equality in the error bound an adversary can erase
some differing sites and split the others equally between the two answers.

[masks.py](masks.py) implements this with variable-length records.
[snapshot.py](snapshot.py) also gives the simpler full-low-bits version.
Neither decoder can certify arbitrary corruption outside its stated bound.

### Necessity

In any strip the total number of input and recorded bits is equal.
Therefore all recorded patterns occur. Through bit $t$ the output depends
only on the first $t+1$ rows. By the decoding deadline those bits must
recover all these rows. Thus the number recorded up to that point is
exactly the number of inputs up to that point. Taking differences forces
exactly $t+1$ selections at bit $t$ in every strip.

Suppose $k$ is not a power of two. Write $k=2^a u$ for odd $u\ge3$
and put $h=2^{a+1}<k$. At bit $h-1$, given all earlier rows, the
residual is copies of the $h$ inputs by the same repeated-squaring
argument as before. Each strip must sample each residue modulo $h$
exactly once at that bit. In the first strip some selected site $i<k$
exists. Slide the strip from start $i$ to $i+1$. This is permitted by
$N\ge 2k$. Site $i$ leaves and $i+k$ must replace it. Their residues
modulo $h$ differ. That breaks the required coverage.

### Why the deadline is explicit

Without the deadline the counting argument fails. For three source rows
and eight sites, sensors 2, 3 and 4 can **all omit bit zero** and keep
bits 1 and 2. All 64 histories are still distinct. Specifically, the
time-zero counts at sites 2 and 4 are 21 and 35. Their bit 1 values differ
while the time-one contributions at these sites are identical modulo two
after the factor of two is removed. The two bit-1 readings together give
the time-zero input. This trick works for that strip. The six-strip
exhaustion above still rules out any single fixed choice for the entire
row, even without a deadline. Whether the general necessity extends to
joint decoding is open here.

## What a storage engineer should compare it with

Plainly repeating $k$ packets of lengths $k,k-1,\ldots,1$ would give the
same rate, residue-class erasure guarantee and distance. It would need
less computation. If the purpose is simply to store arbitrary files,
there is no advantage shown here. The appealing case is one where the
field already exists, perhaps as an integer stencil computation. Then the
terminal state itself can serve as an exact record of bounded injections
without a separate copy of every intermediate state. That proposed use
still needs a real workload and a cost comparison.

### A distance result without any preselection

Keep the low $k$ bits at **every** one of the $N=2^m$ sites. For any
$1\le k\le N$, the minimum number of sites on which distinct records
differ is

$$d=\frac{N}{2^{\lfloor\log_2 k\rfloor}}.$$

At the first differing source row $t$, the differing bit pattern is
$(1+z)^{N-1-t}E(z)$ modulo two with $\deg E\le t$. All such nonzero
patterns lie in the binary subspace of multiples of $(1+z)^{N-k}$ of
degree below $N$. Conversely every pattern in that subspace can be made
the only differing bit plane by varying just the last row.

If $k\le N/2$ every such pattern consists of two copies of the
corresponding length-$N/2$ pattern, since
$(1+z)^{N/2}=1+z^{N/2}$ in binary. Distance doubles. If $N/2<k<N$ the
weight is even and weight two occurs via $1+z^{N/2}$. At $k=N$ the
distance is one. These cases give the formula. This last binary
distance calculation is an instance of [classical repeated-root
coding theory](sources.md). Here it applies to sensor words with carries
between bit levels.

[Back to the walk](README.md)

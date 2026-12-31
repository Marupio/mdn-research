# A film from one frame

Suppose a unit pulse splits in half at each step, one half to each child.
New pulses can enter at the first four times. Each site can get zero or
one new pulse, even if some of an earlier pulse is passing through.
Here is a complete injection history.

~~~text
             1
           0   1
         1   1   0
       0   1   0   1
~~~

After the first split and injection the field is $[1,3]/2$. The next row
is $[5,8,3]/4$, then $[5,21,11,11]/8$. Four more splits, with no new
sources, give the single snapshot

$$[5,41,125,201,199,131,55,11]/128.$$

The numerator sums to $768=6\times128$ because there were six pulses.
Knowing only that total leaves $\binom{10}{6}=210$ possible histories.
Take sites 2 through 5, counting from zero. Look at the binary digits of
their numerators. Keep just the triangle.

~~~text
                125    201    199    131
 bit 0            1      ·      ·      ·
 bit 1            0      0      ·      ·
 bit 2            1      0      1      ·
 bit 3            1      1      0      0
~~~

**All ten injections are determined.** Any ten-bit sequence in those
positions comes from exactly one history. Move the group of four sensors
anywhere on that row and the statement still holds. This is a calculation
with exact splitting and known injection times and sites. It makes no
assumption that the inputs are sparse. [Try the experiment](lab.html).

## Do the first two steps backwards

The pulse at time zero can reach site 2 by $\binom72=21$ paths. That is odd.
All later sources contribute even integers to the displayed numerators.
The observed low bit of 1 therefore forces the first injection to be 1.

Its contribution to sites 2 and 3 is 21 and 35. Their bit-1 readings are
0 and 1. Subtract these from the second observed row modulo two. This gives
0 and 1. The two new sources have path counts

$$\begin{pmatrix}15&6\\20&15\end{pmatrix}
\equiv\begin{pmatrix}1&0\\0&1\end{pmatrix}\pmod2.$$

So the new injections were 0 and 1. We did not need the missing low bit of
site 3. Our prediction already fixes everything below bit 1.

Continuing, the two known rows contribute 33, 65, 75 to the next three
sensors. After removing their bit 2 the right side is $(1,0,1)$. The
path matrix modulo two has rows 011, 001, 100. This gives injections 110.
For the last four sensors the prediction is 93, 145, 135, 75. Subtract
its bit 3 to get 0101. The matrix rows are 0010, 0001, 1000, 0100,
so the final injections were 0101. [Executable inverse](snapshot.py).

## What the carry has to do with this

Two pulses here at one instant give the very same later field as a unit at
each child one step later. This is precisely a binary carry. Rotate the
grid so that time is $t=x+y$ and site is $i=x$ (physical horizontal
displacement $2i-t$). This only changes how we look at the grid.

For general radix $b$ define a model that sends $1/b$ to each of the two
children. Binary conserves the total. For $b>2$ the model loses a fixed
fraction at each step. Let $N=T+1$ be the number of sites at observation
time $T$. Let $k\le N$ be the number of input rows, at $t=0,\ldots,k-1$.
Use a formal marker $z$ for the **site on a row**. Write
$D_t(z)=\sum_{j=0}^t d_{t,j}z^j$. Scale the physical row by $b^T$.

$$
R_N(D;z)=\sum_{t=0}^{k-1} b^t(1+z)^{N-1-t}D_t(z). \tag{1}
$$

Every coefficient is an integer. Every carry within the horizon preserves
(1). It records the whole terminal row, with both ends kept. No numerical
value has been chosen for either shift. The program advances by local
addition and separately evaluates the binomial formula.

**An exact row is faithful on this finite cone.** For arbitrary signed
loads with support through time $T$, equal exact rows imply carry equality.
To see it, subtract two inputs and suppose the resulting row vanishes.
Reduce modulo $b$. The first source row must vanish modulo $b$, because
multiplication by the monic polynomial $(1+z)^T$ is injective even over a
composite modulus. Carry all of that source row forward, divide the
remaining identity by $b$, and repeat. At the terminal row the remaining
load is zero. The converse is carry invariance. For digit inputs
$0,\ldots,b-1$ the histories themselves are unique. Allowing two units in
a binary source cell destroys physical history uniqueness immediately.

Further, on the [forward window](../../research/forward_completion/README.md)
through $k$ rows, $R_N\bmod b^k$ is already a faithful additive record.
Later layers are invisible to this reading because of their factors $b^t$.
Carry the lower layers and retain their overflow separately in the complete
calculation. The same induction applies to equality of the records. The
snapshot of a product has a simple law

$$R_{N+M-1}(AB;z)=R_N(A;z)R_M(B;z).$$

It follows term by term by adding the grid exponents. It also holds after
reduction modulo $b^k$ with $N,M\ge k$ for forward windows. One can
convolve two such records and multiply by $1+z$ to advance one step. Two
records of width $N$ then give a product record of width $2N$. This is one
way to keep the sampling geometry below available through multiplications.

## Three different questions about the same sensors

1. **Exact rational readings.** At any time $T\ge k-1$, *any* $k$ distinct
   sites suffice. The whole field is the first $k$-site field convolved with
   the binomial row of order $N-k$. The corresponding $k$ by $k$ submatrix
   has entries $\binom{N-k}{i-j}$ for chosen sensors $i$ and $0\le j<k$.
   A binomial outside its natural range means zero. Its determinant never
   vanishes over the rationals, as shown below. Solve for that first field
   and recover the sources by (1).
2. **Low $k$ base-$b$ digits at each site.** A set of $k$ sites suffices
   precisely when that same determinant is coprime to $b$. In particular
   there is an exact test for when *every* consecutive strip works at a
   specified time. This costs $k^2$ recorded digits.
3. **Just $k(k+1)/2$ selected digits.** At width $N$ a power of two in
   binary, keep bit $t$ at the first $t+1$ sensors in a chosen strip.
   Every consecutive strip of $k$ sensors works. Requiring the sensors
   to have their bits preselected before knowing the start of the strip
   makes a different problem. [It has a sharp obstruction](wiring.md).

These are sufficiency statements for the stated readouts. The first
does not assert that $k$ exact sensors are necessary. [One can sometimes
do it with a single sensor](single.md).

## Why the determinant tests work

Put $D=N-k$. We observe coefficients of $F(z)=(1+z)^D Q(z)$, $\deg Q<k$.
Specifying $k$ coefficients leaves $D$ unknowns at omitted sites
$u_0<\cdots<u_{D-1}$. The first $D$ coefficients of $F(w-1)$ must vanish.
Their matrix on the omitted sites is $(-1)^{u_i-j}\binom{u_i}{j}$,
$0\le j<D$. Apart from signs its determinant equals

$$\Delta=\frac{\prod_{i<l}(u_l-u_i)}{\prod_{j=0}^{D-1}j!}.$$

Indeed $\binom{x}{j}$ has degree $j$ and leading coefficient $1/j!$,
so this is a Vandermonde determinant. Empty determinants are one.
Distinct omitted sites make it nonzero over the rationals.

Over a prime field the same two tests for invertibility are equivalent.
A kernel vector in the original test would be a nonzero polynomial
supported on the omissions and divisible by $(1+z)^D$, exactly a kernel
vector in the second test. If a prime $p\mid b$ divides $\Delta$,
choose such a failing input in the last source row modulo $p$ and multiply
its entries by $b/p$. Compared with a zero input it is invisible modulo
$b^k$. Conversely, if all tests pass, the last row map is invertible modulo
$b$. Each earlier row map is also injective there, because its polynomial
first multiplies by $(1+z)^{k-1-t}$ and then uses the same last row map.
Decode rows in order, subtracting predictions and dividing by $b$.
This proves the second claim, including necessity.

For each power $m=p^a$ the numerator of $\Delta$ counts a factor of $p$
for each pair of omissions in the same residue class modulo $m$. Sum this
count over $a\ge1$. The denominator gives precisely the same count for
$0,1,\ldots,D-1$. For a fixed total the sum of the within-class pair
counts is least when class sizes differ by at most one. So $p\nmid\Delta$
exactly when the omissions are this evenly spread at **every** power of
$p$. This counting argument has a close precedent in
[universal sampling sets](sources.md).

### Which times work for every placement?

Here is a shortcut for consecutive sensors. For each prime $p\mid b$
let $P$ be the smallest positive power of $p$ dividing **neither** $k$
**nor** $N$. Then every strip works for the low $k$ digits if and only if

$$\left\lfloor\frac{k}{P}\right\rfloor=
  \left\lfloor\frac{N}{P}\right\rfloor
\quad\text{for each such prime.} \tag{2}$$

For example, binary with $k=4$ works at widths 6, 7 and 8, fails at 9
for some placements, then works again at 16. This test concerns the
$k^2$-digit readout. In [test_walk.py](test_walk.py) independent modular
elimination checked the test over four primes at all widths through 24.

**Proof.** For any start $s$ the omitted sites are $[0,s)$ and
$[s+k,N)$. Modulo $m=p^a$ dividing $k$ this is equivalent to taking $D$
consecutive sites. If $m$ divides $N$, subtracting the balanced observed
strip from a uniform total works too. Otherwise let $r=k\bmod m$ and
$R=D\bmod m$. Shifting the strip one place adds residue $s$ and removes
residue $s+r$ from the omissions.

If $D\ge m$ and $R=0$, this move breaks exact uniformity. If $D\ge m$
and $R>0$, at start zero the $R$ extra residues are the interval of length
$R$ starting at $r$, cyclically. If $r+R>m$, zero is already extra.
If $r+R<m$, after $R$ shifts the extras are $0,\ldots,R-1$ and the next
shift removes a nonextra while adding a different nonextra. Either way
some placement fails. Equality would mean $m\mid N$, already excluded.

For $D<m$ all omissions must be distinct modulo $m$. This holds for every
placement precisely when $r+D\le m$. If $r+D>m$, the initial interval of
omissions wraps through zero and the first shift duplicates zero.
Thus for an $m$ dividing neither endpoint, some strip fails exactly when
there is a multiple of $m$ strictly between $k$ and $N$. Multiples of every
larger power are already multiples of $P$. This proves (2).

### Why ten bits can suffice

For a chosen start $s$, record digit $t$ at positions $s,\ldots,s+t$.
Once earlier rows are known, subtract **digit $t$ of the predicted sum**
modulo $b$. All new contributions are multiples of $b^t$, so there is no
unaccounted borrow from the lower digits. The remaining vector is the row
$t$ map at $t+1$ consecutive sensors, modulo $b$. When $N$ is a power of
two and $b=2$, (2) holds for every $t+1$. This proves the triangular
bijection. The argument also works for a prime-power radix with $N$ a
power of that same prime. At width eight in binary, the tempting choice of
the bottom 1, 2, 3 and 4 bits respectively instead gives only 64 distinct
records among 1,024 histories at each position.

[Back to the walk](README.md)

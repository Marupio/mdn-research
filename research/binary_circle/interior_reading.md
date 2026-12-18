# Can one distance tell the time?

Take the [XY experiment](interior.md). Somebody secretly fills the
first three time layers. That is six freely chosen digits, hence 64
times. They show us only the first eight layers of a squared distance
from the resulting 110 point. Can we tell which time they used?

* Measure from **one 110 press** and there are 20 possible answers.
  For instance +X and +Y give the same answer even at infinite depth.
* Move only the measuring point to **one 011 press**. Now there are
  **64 answers**. Six well-chosen bits recover all six input digits.
* There is an even earlier reading available if we can use **north**,
  the point $(0,1)$. Six layers of its squared distance suffice.

The first two references are in the same [compass group](rotations.md)
as the moving point. North is in a different one. These are three
experiments on the same trajectory. None changes the rotation rate.
What we read is a grid, so recovering many bits from a single measurement
is quite possible.

## Why two distances agree

Write $D(P,Q)=(A_P-A_Q)^2+(B_P-B_Q)^2$ for the MDN squared chord.
For any three unit points $P,U,Q$, with multiplication meaning composition
of turns,

$$
\boxed{(D(P,Q)-D(U,Q))^2=D(P,U)\,D(PU,Q^2).}
$$

Here is a direct proof. Rotate Q back to home, taking P and U to
$(a,b)$ and $(c,d)$. The left side becomes $4(a-c)^2$. The right side is

$$4(1-ac-bd)(1-ac+bd)=4((1-ac)^2-b^2d^2)=4(a-c)^2.$$

This is elementary circle algebra. Its useful consequence here depends
on **where the first digit of a product lands after a binary carry**.

Let $v(H)$ be the first occupied layer in a settled grid H, with
$v(0)=\infty$. Write $H_d$ for the polynomial of its digits at layer d.
First layers multiply and their indices add. The reason is that
multiplication at the first possible layer is polynomial multiplication
modulo 2, with all carries going outwards. A product of two nonzero
leading polynomials cannot vanish. In particular 2 begins on layer 1
with pattern $S=X+Y$. When two displays first differ, the leading
polynomial of their difference is exactly their changed positions (XOR)
there. On later layers subtraction has to account for carries.

Let $P(T)$ be the turn with half-angle $\Omega T$ and keep $\Omega$
fixed and nonzero with $r=v(\Omega)\ge1$. For the 110 rate, $r=1$ and
$\Omega_1=X$. The [half-angle law](rotations.md) says that a nonzero
half-angle G beginning at layer g gives B beginning at $g+1$ with
pattern $SG_g$. The A change begins at $2g+1$. Thus the squared
distance from home starts at $2g+2$ with pattern $(SG_g)^2$.

For the reference $P(a)$ put $F_a(T)=D(P(T),P(a))$. Set
$d=v(T-U)$ and $e=v(T+U-2a)$. Applying the boxed identity gives

$$
v(F_a(T)-F_a(U))=2r+2+d+e.
$$

If both are finite, the first changed positions have polynomial

$$
S^2\Omega_r^2 (T-U)_d (T+U-2a)_e.
$$

Indeed, squaring this polynomial gives the leading polynomial on
the right of the box, and squaring is injective over the binary
polynomial ring. The two ways a complete reading can coincide are
$T=U$ and $T+U=2a$. Both need testing at finite resolution.

## What a mirror does

Let $T^\top$ swap X and Y **in time alone**, at fixed rate. For a
finite walk taking k steps, record the part of $T-k$ unchanged by
the swap as E and the sign-changing part as $JO$. Equivalently, sort
the even and odd powers of J and put $J^2=1-L$, where $L=XY$.

$$
T=k+E(L)+JO(L),\qquad T^\top=k+E(L)-JO(L).
$$

These are integer polynomials in L. Taking the difference of
$2-2A(E+JO)$ and $2-2A(E-JO)$ gives the signed measurement

$$F_k(T)-F_k(T^\top)=4B(E)B(JO).$$

Thus a common shift and an opposite shift must **both** be present
to split the readings. The readings tie if the points coincide ($O=0$)
or are inverse turns from the ordinary reference ($E=0$). Both hold
when the two clocks reach the reference itself. In all other cases
the first different layer is

$$2r+4+v(E)+v(O).$$

One can also calculate it directly from the time digits by adding
$2r+2$ to the first mismatch of $T,T^\top$ and the first mismatch of
$T+T^\top,2k$. This avoids taking any halves of a grid.

For a finite integer polynomial $C(L)=\sum c_jL^j$,

$$v(C)=\min_{c_j\ne0}\big(2j+v_2(c_j)\big),$$

where $v_2(c)$ counts the factors of 2 in a nonzero signed integer.
If several terms tie, the smallest j contributes the unique term
with the fewest Y factors, since its leader is $S^{v_2(c_j)}X^jY^j$.
The minimum therefore survives. E and O are finite in this calculation.
No convergence of an arbitrary series in J has been assumed.

For $m$ repetitions of X followed by XY, $k=2m$, $E=-mJ^2$ and $O=m$.
Since J has a unity digit, both orders are $v_2(m)$. We get the
layer $6+2v_2(m)$ at 110, with mask $S^{4+2v_2(m)}X^2$. For $m=1$
this is exactly the two flips in **1000100**.

## Reading time diagonals

On layer d write the time digits in X-first order. Suppose we know
all layers below d. Set the unobserved layers to zero and predict the
squared chord to the chosen reference. For $d\ge2$ in the three cases
below, the first change is the unknown word multiplied by a known
polynomial over the binary field. This is a convolution of bits.
The 011 reference has a special rule for the first two time layers.
For a convolution, cancel a shifted
copy of its pattern at every leading 1, proceeding from one end of the
word. Then compute the next predicted reading from scratch, **including
the earlier carries**. This last step matters.

### One ordinary tick and an empty unity cell

Take $a=1$ and two times sharing their first two layers, with unity
digit zero. For a difference on layer $d\ge2$,

$$T+U-2=(T-U)+2(U-1)$$

begins on layer 1 with S. At 110 the first mismatch of the readings
is on layer $d+5$, with mask $S^3 X^2(T-U)_d$. The four digits of
$S^3$ are **1111**. A single cell $X^iY^j$ gives $j$ zeros, four
ones and $i+2$ zeros. The factor $X^2$ accounts for the last two.
Several simultaneous changes combine by XOR on this layer. For
instance the two shifts from $X^2+XY$ overlap in three places and
give **10001000**.

Take just the first $d+1$ digits on layer $d+5$ for each $d\ge2$.
The first coefficient of 1111 is 1, so left-to-right cancellation
recovers every time digit from these readings and the known prefix.
For six time layers with the first two fixed this uses 18 bits.
Without that prefix there is a genuine ambiguity owing to $T\mapsto2-T$.

### North and an arbitrary time

North gives $N(T)=2-2B(T)$. The leading change in B for an additional
time $\delta$ is the same as at home. Indeed

$$
B(U+\delta)-B(U)=A(U)B(\delta)+B(U)(A(\delta)-1)
$$

and $A(U)$ has unity digit 1. Thus the new layer is $d+r+2$ with
mask $S^2\Omega_r\delta_d$. At 110 use the first $d+1$ digits on
layer $d+3$ and cancel **101**. This works right from $d=0$.

It is impossible for any fixed unit reference to respond earlier.
Its squared distance is 2 minus twice the dot product, and neither
coordinate of the moving point changes before $d+r+1$. North attains
that bound at every step.

### One 011 press and an arbitrary time

Let the measuring point have half-angle G with leading layer
$G_1=Y$. This includes the 011 button. The moving half-angle rate
still has $\Omega_1=X$. The second factor in the boxed identity is
now controlled by $\Omega(T+U)-2G$.

* For $d=0$ this begins with X on layer 1. The pure X bit on distance
  layer 4 gives the time unity digit $t$ (it is zero at time 0).
* For $d\ge1$ it begins on layer 2. The pure $Y^2$ from $SY$ cannot
  cancel against anything with an X factor. The distance changes on
  layer $d+5$. Read the $d+1$ digits nearest the Y end **excluding**
  the pure Y bit, in order of increasing X power.
* For $d=1$ and unknown layer $aX+bY$, the first two changes at
  that end are $b$ and $a+bt$ modulo 2. To see this, multiply
  $S^2X(aX+bY)$ by $X(aX+bY+tS)+SY$ and read off $XY^5,X^2Y^4$.
  For example, starting at time zero, X and Y give the layer-6
  masks **1101100** and **0001010**. These are different patterns,
  so shifting a single pattern would fail.
* For $d\ge2$ the mask is $S^3X(Y+tX)(T-U)_d$. Reading from the
  indicated end, cancel **1111** for $t=0$ and **10001** for $t=1$.

All three decoders require only one observed bit per unknown time
bit. Since all input words are possible, a fixed selection of fewer
bits cannot suffice. The rate, reference, cutoff and any stipulated
prefix are known in advance. These statements do not allow simultaneous
recovery of an unknown rate and time, or recovery of the order in
which the cells were added.

## How many answers can one 110 press give?

Here is the finite version of the reflection ambiguity. It explains
the 20 versus 64 in the opening example. Write $n$ for the number of
visible distance layers, $m=n-2r-2>0$ and $c=\lceil m/2\rceil$.
Fix T and write $h=v(T-a)$. A match to U means $d+e\ge m$. The two
arguments whose orders are d and e sum to $2(T-a)$ of order $h+1$.
Consequently, when one order is below $h+1$ the other is equal to it.
When one is above $h+1$ the other equals $h+1$.

* If $m\le2(h+1)$, matching means agreement with T in the first c layers.
* Otherwise it means agreement with T **or** with $2a-T$ in the
  first $m-h-1$ layers. Those two sets are disjoint.

All words with $h\ge c$ share the zero answer. For $h<c$ use
$p=\max(c,m-h-1)$. Put $b(j)=j(j+1)/2$. There are
$2^{b(p)-b(h)}-2^{b(p)-b(h+1)}$ possible prefixes with this h. Pair
them off whenever $p>h+1$. These counts hold when the time depth
is at least $\max(c,m-1)$ so that all needed prefixes occur.

With $n=8,r=1$, the case $h=0$ gives 32 prefixes paired into 16
answers, $h=1$ gives 3 answers and $h\ge2$ gives one. At the 011
reference every one of the 64 prefixes is distinguished. For the
full six-layer test see [the census and reproduction steps](interior_checks.md).

The identities are algebraic consequences of the chosen additive
half-angle model and binary forward carry. They give no preference
for either axis or a physical arrow of time. External review is open.

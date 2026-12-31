# How slowly does an exploding front leave a face?

[Two-minute explanation](planes.md) · [Exact data](planes.txt) · [Planar growth](size.md) · [Prior face-retreat note](../../../research/carry_geometry/face_retreat.md)

**Proposed answer to the open constant question.** In three-axis forward binary carrying, put 12 at the origin. On layer $n=x+y+z$ let $h(n)$ be the smallest $z$ with a positive arrival, measured **before** carrying that layer. Then

$$
h(n)=\frac{\log\log n}{\log(5/3)}+O(1)
=1.35691544\ldots\,\log_2(\log n)+O(1).
$$

The same formula holds for every exponentially growing finite nonnegative input, along each coordinate. This sharpens the earlier bounds with coefficients 1 and 2 in the base-two convention. The argument is new to this notebook and needs independent review. I have left the earlier proof and manuscript untouched.

What sets the constant? The binary move in a plane consumes two and sends one right, one up **and one into the next plane**. Ignore the last destination for a moment. The first two are exactly the conservative binary plane. The next plane receives as many units as the entire current plane performs pair moves. That count grows like the input to the power $5/3$ when the input is concentrated enough. The proof has to handle a different input pattern in every plane.

## A. A planar estimate with a spread-out input

Here is a self-contained binary proof. No assumption about a limiting shape, regularity of parity patterns, or random remainders is needed.

Consider a finite nonnegative input on $x,y\ge0$ with total $B>0$, supported on layers $t=x+y\le N_0$ and $|d|=|x-y|\le W_0$. Individual injections at different times are allowed. Place each at its own cell before sweeping. Later cells cannot feed earlier ones. Write $r=\lceil B^{1/3}\rceil$. Let $D$ be the last local layer receiving any count, $W$ the largest absolute displacement reached, and $Q$ the total number of individual pairs carried.

We shall use
$$
D\le 2N_0+3r^2,\qquad W\le W_0+2r,\qquad 2Q\le BD.
\tag{1}
$$

At a site with external input $u(x,y)$ the number of pair moves is
$$
q(x,y)=\left\lfloor [u(x,y)+q(x-1,y)+q(x,y-1)]/2\right\rfloor .
$$
Outside the quadrant use zero. Dropping floors bounds $q$ by the linear superposition of each injected counter's contribution. A counter contributes at most $\tfrac12\,2^{-a}\binom{a}{j}$ at a descendant $a$ layers later with $j$ of the steps to the right. The binomial mass is at most $1/\sqrt{a+1}$. At even $a$ this follows by induction from the central coefficient ratio $(a+1)/(a+2)$ between $a$ and $a+2$; at odd $a$ the maximum equals the maximum at the next even layer.

**Depth.** Set $T=N_0+r^2$. On layer $T$, $q\le B/(2r)\le r^2/2$. Let $K=\lfloor r^2/2\rfloor$. On this layer $q$ is bounded by $(T+K-x)_+$, with $(a)_+=\max(0,a)$. At every later site one parent has exactly this bound and the other at most one more. Averaging and taking the floor keeps the same bound. Repeat with $y$. Thus every later firing has $x,y\le T+K-1$, and even its last child has layer at most $2T+2K$. This establishes termination and the depth bound including earlier arrivals.

**Width.** At sideways displacement $j$ from an injection the binomial mass is at most $1/(|j|+1)$. Indeed there are $|j|+1$ parity-compatible positions between $-|j|$ and $|j|$ inclusive, all at least as likely. On the line $d=W_0+r$, $q\le B/[2(r+1)]\le r^2/2$. For $d\ge W_0+r$ set $s=(W_0+2r-d)_+$ and use the barrier $s(s+1)/2$. It dominates on the initial line. Beyond that line there are no injections, and the two parent displacements are $d-1,d+1$. The sum of their barriers exceeds twice the current barrier by at most one, including at the corner where it becomes zero. The floor of the average is therefore no larger than the barrier. Induct on layer. There are no firings at $d\ge W_0+2r$ and none at $d\le-W_0-2r$ by reflection. Allowing the last children proves (1).

**Work.** Every pair increases the sum of local layer labels by two. If $a(x,y)$ is the final digit, then
$$
2Q=\sum_{x,y}(x+y)[a(x,y)-u(x,y)].
\tag{2}
$$
There are exactly $B$ ones. This proves the last upper bound in (1). Formula (2) is valid during a partial sweep on including the entire outgoing boundary on the output side.

## B. A condition that passes to the next plane

For this paragraph let $R=B^{1/3}$ without rounding and suppose
$$
R\ge1000,\qquad N_0\le R^2/100,\qquad W_0\le R.
\tag{3}
$$
By (1), $D\le4R^2$ and $W\le4R$. On any one layer there are at most $W+1\le5R$ possible occupied cells because the sideways labels differ by two. Hence the first $\lfloor R^2/10\rfloor$ layers hold at most $B/2$ ones. The mean output layer is at least $\tfrac12\lfloor R^2/10\rfloor\ge0.045R^2$. The input mean is at most $0.01R^2$. Formula (2) now gives, with room to spare,
$$
 B^{5/3}/100\le Q\le 2B^{5/3},\qquad
 0.045R^2\le D\le4R^2 .
\tag{4}
$$
In the three-dimensional process the new plane's input is exactly $q(x,y)$, with no shift of $x,y$. Thus $B'=Q$, $N'_0\le D$, $W'_0\le W$. The next scale $R'=(B')^{1/3}\ge R^{5/3}/5\ge20R$. It follows that $D\le (R')^2/100$ and $W\le R'$. This proves that condition (3) propagates indefinitely.

For 12 at the origin the [exact data](planes.txt) give $B_6=2,085,864,292$, $N_{0,6}\le11472-5=11467$, $W_{0,6}\le128$. These satisfy (3) directly. The asymptotic proof also works without this computation by the large-pile argument in section D.

## C. From plane budgets to the front

Let $B_k$ count input from below into plane $z=k$, with $B_0$ the starting pile. Write $D_k$ for the last local $x+y$ there and
$$T_k=\max_{j\le k}(j+D_j)$$
for the last global layer reached anywhere in the slab $z\le k$. Skip empty planes when taking the maximum. Planes are finite successively by (1).

Once (3) holds put $\alpha=5/3$. By (4)
$$
\log B_{k+1}=\alpha\log B_k+e_k,\qquad -\log100\le e_k\le\log2 .
$$
Therefore $\alpha^{-k}\log B_k$ tends to a limit $\lambda$ by an absolutely summable series. The omitted tail after scaling back is bounded uniformly. The lower recurrence and $B_k\ge10^9$ at the start of (3) ensure $\lambda>0$, since $\log B_k>\log100/(\alpha-1)$. Hence
$$
\log B_k=\lambda\alpha^k+O(1),\qquad
\log T_k=\tfrac23\lambda\alpha^k+O(1).
\tag{5}
$$
Indeed $D_k$ is between fixed multiples of $B_k^{2/3}$ and eventually dominates all previous last layers and the height offset $k$.

No arrivals in the slab on one layer means none thereafter, once external inputs are over. Nothing can come back down. For sufficiently large $n$, $T_{h(n)-1}<n\le T_{h(n)}$. Taking logs twice in (5) gives the claimed coefficient. The same reasoning predicts a staircase. With $C=2\lambda/3$, the difference $h(n)-\log_\alpha\log n$ has lower limit $-\log_\alpha C$ at the last layer of each long step and upper limit $1-\log_\alpha C$ just after it. The leading coefficient has a limit, the centred difference does not.

## D. Why every exploding finite input qualifies

Translate the finitely many inputs into the nonnegative octant if necessary. This changes the layer and height origins by fixed amounts. Beyond the last external injection into any plane, every further input grid is the preceding quotient grid. If arrivals grow exponentially in total, some single site eventually receives at least $10^9$ counters because each global layer has only quadratically many cells. The future dominates a translated isolated pile of this size by monotonicity of the floor recurrence. The isolated pile satisfies (3) in coordinates relative to its location. It follows from (4) that $\log B_k\ge c\alpha^k$ for all sufficiently large $k$ in the actual run. This comparison is with arrivals and quotients, never with the possibly nonmonotone remainders.

For completeness one can obtain (5) for the actual spread-out inputs as well. Put
$$
S_k=\max(2,B_k^{2/3},N_{0,k},W_{0,k}^2).
$$
At sufficiently high planes $B_k>0$. Equations (1) imply $D_k+W_k^2=O(S_k)$ and $B_{k+1}\le C S_k^{5/2}$. Hence $S_{k+1}\le C' S_k^\alpha$ with $C'\ge1$. The sequence
$$
\alpha^{-k}\left(\log S_k+\frac{\log C'}{\alpha-1}\right)
$$
is nonincreasing and bounded away from zero by the isolated-pile comparison. Thus $\log S_k\sim c'\alpha^k$ for some $c'>0$. In particular $S_{k-1}=o(S_k)$. The input depth and squared width at level $k$ are at most $O(S_{k-1})$, so eventually $S_k=B_k^{2/3}$ and (3) holds. This proves the assertion for arbitrary finite exponentially growing seeds. Permuting axes gives the same coefficient on the other faces.

For the origin seed 12, exponential growth is already established in the [existing note](../../../research/carry_geometry/face_retreat.md). The needed large cell can alternatively be obtained by iterating the nine-step observation that 12 delivers 27 to $(3,3,3)$, using monotonicity and superadditivity.

## E. What can be certified about the next slab?

[Two independent sweeps](checks.md) give the exact upward transmission from plane 6. Thus plane 7 has $B=1,197,872,431,915,739$, $N_0\le2,276,481$ and $W_0\le1,806$. The following calculation bounds its lifetime without normalizing that many counters.

For the lower bound, the sum of $d^2-t$ is preserved by each planar pair. If all final digits are within local layer $T$, then
$$
 (T-W_0^2) B
 \le \sum_{\text{ones}}(T+t-d^2)
 \le \sum_{0\le t\le T,\ |d|\le t,\ d\equiv t\bmod2}(T+t-d^2)_+.
$$
For $T=9,750,000,000$ the left side is 11,675,349,187,331,111,326,710,996. The right side is only 11,656,603,701,977,586,554,308,640. To check it, sum arithmetic progressions in $t$ at each $|d|\le\sqrt{2T}$. It cannot all fit.

For the upper bound use $j=\lceil(2B/5)^{1/3}\rceil$. At $T=N_0+j^2$ every quotient is at most $K=\lfloor 2B/(5j)\rfloor$. Indeed the maximum binomial probability after $a\ge1$ steps is at most $\sqrt{2/(\pi a)}<4/(5\sqrt a)$. For even $a$ integrate $\tfrac2\pi\cos^a u$ over $[0,\pi/2]$ and use $\cos u\le\exp(-u^2/2)$, which follows by integrating $-\tan u\le-u$. For odd $a$ use the next even layer. At layer $T$ either coordinate is at most $(T+W_0+2r)/2$ by the width bound. Using the two barriers from section A with this tighter starting coordinate gives
$$
D\le N_0+j^2+W_0+2r+2K.
$$
Add 7 to recover the global layer. The result, including [integer certificates](horizon.py), is
$$
\boxed{9,750,000,008\le T_7\le18,372,172,312.}
$$
This is an interval, not a simulation of plane 7. The proof of the asymptotic coefficient does not rely on the interval.

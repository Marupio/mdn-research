# Does the next plane remember where its input came from?

[Back to the research review](README.md) · [The previous plane argument](../../brainstorming/carry-operators/frontier/retreat.md) · [Exact comparison](compare_planes.py)

**A new argument for scrutiny, 30 December 2026.** I get a quantitative comparison between two finite experiments. It links the three-direction front to the planar scaling paper. It uses the finite support bounds in the earlier notebook, independently of the proposed continuum proof. AI-developed and checked internally. External review and prior work remain open.

## Four at unity

Stack planes of constant z. In any one plane, two units at a site send one right and one up within the plane. They also deliver one to the next plane, at exactly the same x and y. Thus the complete grid of counts of pair exchanges in a plane **is** the input grid for the next one, once there are no other injections. Keeping that whole grid lets us finish one plane at a time because nothing comes back down.

Start with four at unity. Two pairs move there, one pair moves at each neighbour and one more moves at their common child. The two grids below show different things. Each row is a fixed y, increasing upwards. Each column is a fixed x, increasing to the right.

~~~text
Final digits in z = 0        Delivered input to z = 1
    1  1  .                      .  .  .
    .  .  1                      1  1  .
    .  .  1                      2  1  .
~~~

Five units arrive upstairs. The pair at the origin joins the two neighbouring ones to make a pair at each neighbour. Their common child now has three, so it sends one more pair. **Four** pairs move on this plane. If the same five had been piled at unity, **five** pairs would have moved. Total input alone does not predict finite work.

## Compare like with like

Now start with twelve. For each plane, keep its actual input and also run a separate planar calculation with the same number of units at unity. Count every pair once. The comparison pile never feeds the original calculation. The last column divides the work difference by the single pile's work.

| Plane | Units received | Pairs moved with actual input | Pairs moved with one pile | Difference |
|---:|---:|---:|---:|---:|
| 0 | 12 | 28 | 28 | 0% |
| 1 | 28 | 84 | 110 | −23.64% |
| 2 | 84 | 405 | 639 | −36.62% |
| 3 | 405 | 6,453 | 8,426 | −23.42% |
| 4 | 6,453 | 736,826 | 796,720 | −7.52% |
| 5 | 736,826 | 2,085,864,292 | 2,126,996,488 | −1.93% |

These are exact integer totals with rounded percentages. The gap initially grows. The data alone give no asymptotic result. Run `python3 -B research/math_review_2026-12-30/compare_planes.py` from the project root. It checks conservation in each planar sweep, the change in the sum of layer indices, and the six actual totals against [the earlier sweep](../../brainstorming/carry-operators/frontier/planes.txt). The last plane is swept to extinction. Only its total upward delivery is needed.

## Proposed comparison

In a nonnegative quadrant put finitely many nonnegative integer inputs of total $B$ on local rows $t=x+y\le N$ and displacements $|d|=|x-y|\le W$. No exterior inflow. Let $Q$ be the number of planar pair exchanges to extinction and $Q_0(B)$ the answer for a pile at unity. Write

$$H=B^{1/3},\qquad A=1+W+\sqrt N.$$

For a family with $B\to\infty$ and $A=o(H)$ I obtain

$$
|Q-Q_0(B)|=O\!\left(B^{5/3}\sqrt{A/H}\right).
$$

The scale has a simple interpretation. The arriving pattern occupies a vanishing fraction of the usual sideways scale $H$ and of the row scale $H^2$. Give it a short time to spread. By then both inputs look similar under ordinary averaging and there has been too little time for rounding to do much damage. From then on the integer evolution cannot increase the largest absolute difference in firing counts on a row.

### 1. Compare without rounding

Write $u_t(d)$ for the external input and $q_t(d)$ for the number of pairs moved, extending by zero off the quadrant and starting with row $-1$ zero. On sites with $d\equiv t\pmod 2$,

$$
q_t(d)=\left\lfloor\frac{u_t(d)+q_{t-1}(d-1)+q_{t-1}(d+1)}2\right\rfloor.
$$

Removing the floors gives a linear field $v$. At every site $0\le v_t-q_t\le(t+1)/2$ by induction, since a floor loses at most half on integer inputs. Define the same two fields for the single pile.

Let $P_l(a)$ be the probability of displacement $a$ after $l$ independent fair steps of size one. An input of size $b$ at $(t,d)$ contributes $(b/2)P_{m-t}(j-d)$ to $v_m(j)$ for $m\ge t$. We need a bound for shifts by **two**. Expanding $\cos^l\theta$ and extracting a coefficient gives

$$
 |P_l(a+2)-P_l(a)|\le
 \frac{1}{2\pi}\int_{-\pi}^{\pi}2|\sin\theta|\,|\cos\theta|^l\,d\theta
 =\frac{4}{\pi(l+1)}.
$$

Condition the walk from unity on its displacement $D_t$ after $t$ steps. Then $P_m(j)=E[P_{m-t}(j-D_t)]$. Both $D_t$ and $d$ have parity $t$, and $E|D_t|\le\sqrt t$. Telescoping the two-step bound therefore costs at most $2(W+\sqrt N)/(\pi(m-N+1))$ per unit of kernel. Summing the input weights gives a uniform gap $O(BA/m)$ for $m\ge2N$, $m\ge1$.

### 2. Put rounding back

Choose $m=\lceil\sqrt{BA}\rceil$. Then $m/H^2\sim\sqrt{A/H}\to0$ and $N/m\le(A/H)^{3/2}\to0$. The rounded fields at row $m$ differ by at most $O(BA/m+m)=O(m)$ in maximum norm. On subsequent rows both external inputs are zero. If the integer gap is at most $K$, raising both parents by $K$ raises their rounded mean by exactly $K$. Monotonicity in both parents propagates the same bound in both directions.

Before row $m$, at most $B/2$ pairs can move on any row in either experiment by planar conservation. That costs $O(Bm)$ in the comparison. [Section A of the retreat note](../../brainstorming/carry-operators/frontier/retreat.md) bounds the last arrival row by $2N+3\lceil H\rceil^2$ and the greatest displacement by $W+2\lceil H\rceil$. These bounds apply also to the single pile. Their combined support has $O(H^3)=O(B)$ sites. The later work difference is consequently $O(Bm)$ too. Substitution gives the claim.

### 3. What this would buy for the front

For an exponentially growing finite nonnegative seed, [sections B–D](../../brainstorming/carry-operators/frontier/retreat.md) argue that eventually the preceding plane, of mass $C$, has width $O(C^{1/3})$, depth $O(C^{2/3})$ and $B=\Theta(C^{5/3})$ upward deliveries. For seed twelve section B can be entered directly using the archived plane-six data. Thus $A=O(B^{1/5})$ on the new plane. Since $Q_0(B)=\Theta(B^{5/3})$, the comparison predicts

$$
\frac{B_{k+1}}{Q_0(B_k)}=1+O(B_k^{-1/15})
$$

for the total input $B_k$ of a high plane. If [the planar scaling proof](../manuscript/chip_firing/scaling/README.md) holds with work coefficient $c$, then $B_{k+1}/B_k^{5/3}\to c$ as well. This last conclusion depends on convergence for all integer pile sizes. The comparison itself needs no continuum uniqueness.

The estimate gives no rate to $c$, no sign, no monotonicity and no agreement of individual final digits. Inputs spread over the full natural width are outside the argument. The most useful further test would put two piles a distance proportional to $H$ apart and ask how the normalized work depends on that separation.

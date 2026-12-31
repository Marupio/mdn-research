# How much must one cell hold back?

One unsent unit suffices through strength $1/5$, provided a cell knows
when both input streams have ended. Above that strength there are prefixes
where every correct sender must hold a positive fraction of all arrivals.
We can calculate that fraction to within a constant number of units.

Consider one binary cell. Each incoming unit bears a direction label.
The cell may send a unit onward in either direction and cannot take it
back. At closure it must leave the parity digit and send the two prescribed
integer totals. For example, at strength $1/5$,

| Arrival counts | Ideal sends | Required sends if closed | Sent while waiting |
|---|---|---|---|
| (6,0) | (3.6, 2.4) | (4,2) | (3,2) |
| (6,1) | (184/49, 159/49) | (3,3) | (3,3) |

After six units one remains in hand. If the cell closes, send it in
direction one. If the next arrival has the second label, send a unit in
direction two. One unit remains again, this time the digit if closed.
Sending the first closed pair immediately would have overshot.

**Scope.** Storage here counts received units minus sent units after each
atomic arrival and its resulting emissions, including any eventual digit.
Counters for labels and sends are free. No limit on the number of future
arrivals is announced. A separate end signal permits final emissions.
This is a local result for the specified transport rule. In a finite
forward grid, supply the prescribed incoming boundary streams, close a cell
only after all its sources finish, and keep every outgoing edge crossing
the cutoff as a separate boundary stream. Induction in forward order then
gives the same closed digits and edge totals as batch processing. No
claim about simultaneous total grid storage, queue capacity, or how large
a prefix can be generated from a restricted boundary is needed.

## Proof for the proposed rule

Write $s=a+b$ and $z=(a-b)/s$ when $s>0$. The ideals are
$F=s(1+\lambda z^3)/2$ and $G=s-F$, both zero at the origin.
On even totals round to nearest with the half-unit going to the larger
input. On odd totals floor both, reducing the larger output by one if
both ideals are integral. Call the closed pair $C$. Each component
differs from its ideal by at most one and exceeds it by at most $1/2$.

The partial derivatives are

$$
 F_a=\tfrac12(1+\lambda z^2(3-2z)),\qquad
 F_b=\tfrac12(1-\lambda z^2(3+2z)).
$$

Swap labels for $G$. The largest value of $z^2(3+2z)$ on
$[-1,1]$ is 5, attained only at 1. Thus for
$0\le\lambda\le1/5$ each ideal strictly increases along every positive
single-input increment. At equality a zero derivative can occur only at
the starting endpoint of such an increment. From the origin use the
formula directly.

While waiting, send cumulative floors, applying the odd integral
correction immediately. A new floor never falls. A corrected integral
output is still at least the preceding floor by strict increase. The two
sends sum to either $s$ or $s-1$ and never exceed closure targets.
At closure send any missing unit and retain the digit. A single arrival
forces one unit in hand, proving sharpness.

For the ideal pair, coordinate monotonicity and conservation imply
nonexpansion in the sum of absolute differences. Change one input
coordinate at a time. Both outputs move in the same sense and their total
change equals the input change. Conversely, a drop in one output on
increasing one input forces expansion because the other must compensate.
For $\lambda>1/5$, $F_b(1,0)<0$ gives such a drop, also realizable
at integer inputs by choosing a sufficiently small positive rational
increment and scaling both states. This argument concerns **ideal**
outputs only. The table already disproves nonexpansion for the closed pair.

## The sharp leading coefficient above the threshold

Let $B(s)$ be the minimum possible worst storage over all prefixes of
length $s$ among senders correct for every finite continuation. For
$1/5<\lambda\le1$, define $t\in(0,1)$ by
$\lambda t^2(3+2t)=1$, with a unique solution by strict increase.
Put $q=(1-t)/(1+t)$. Then

$$
 \delta s-2\le B(s)\le\delta s+2,\qquad
 \delta=\frac{1+\lambda}{2}-\frac{1+\lambda t^3}{1+t}
       =\frac{\lambda}{2}(1-t)^2(1+2t).
$$

For the upper bound, consider the smallest *real* ideal output over
the whole future quadrant of counts, including the present. Since $F$
increases in its first argument, minimize with that argument fixed.
The derivative in the second argument switches from negative to positive
at $qa$, giving
$L_F(a,b)=F(a,\max(b,qa))$. The other minimum is
$L_G(a,b)=L_F(b,a)$. Both minima can only increase as the future
quadrant shrinks. At most one ideal drops to its minimum, because
$q<1$. If $b<qa$, then
$F(a,b)-L_F(a,b)\le F(a,0)-F(a,qa)=\delta a$
by homogeneity. The same bound with labels exchanged applies at the other
end. Hence the total drop is at most $\delta s$.

Send cumulative totals $\max(0,\lceil L_F\rceil-1)$ and likewise for
$G$. These are monotone and safe even for the odd integral correction
because any closed integer output is at least its ideal minus one. Each
send loses at most one additional unit from the corresponding minimum.
This proves the upper bound with a single policy for all prefix lengths.

For the lower bound take prefix $(s,0)$. The second send cannot exceed
$G(s,0)+1/2$, since the cell could close now. The first cannot exceed
$F(s,m)+1/2$, since $m$ arrivals of the second label could follow,
where $m$ is a nearest integer to $qs$. As $|F_b|\le2$,
$F(s,m)\le F(s,qs)+1$. Subtract both caps from $s$.

At strength 1 the fraction is $1/4$. A prefix $(12,0)$ could close
with sends $(12,0)$, or continue to $(12,4)$ with sends $(9,7)$.
At least three units must wait. Multiplying the counts by any positive
integer preserves both splits exactly.

## Independent finite check

Run `python3 brainstorming/nonlinear-transport/review/check.py` from
the repository root, with assertions enabled. The script uses exact
fractions and a separate backwards calculation. At each input pair take
the componentwise minimum of the closure and both successor bounds,
using just closure on the final layer. These caps are attainable together
since they increase along every edge and already satisfy the total budget.
They describe a sender allowed to know a finite upper horizon, distinct
from the unbounded continuation in the proof.

With total horizon 160, all 13,041 count pairs per strength passed.
The maximum storage was 1 at strengths 0, 1/7 and 1/5. At strength 1,
the maximum was 31 over all layers and 30 specifically at prefix length
120. These are finite checks. The arguments above are proofs proposed
for review. No priority claim is made.

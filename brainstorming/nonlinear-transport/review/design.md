# Designing the split from a flux

A smooth positive solution on a fixed periodic interval can be tracked
even from equal initial channels. The trick is to follow the imbalance as
it develops. For a hand check take $D(p)=p/2$. Then $q=p$, the outgoing
split is equal, and the next total is the average of the two neighbouring
totals. Its change divided by $h^2$ tends to $u_{xx}/2$.

**Proposed proof, including a stronger density estimate.** On a circle of
length one let $1/h$ be integral and stream the first channel right by one
site and the second left by one site each time step $h^2$. This is a finite
periodic transport experiment. The digit at each step stays behind and
does not re-enter the streams. Assume $u_t=\partial_x D(u_x)$ has a smooth
strictly positive periodic solution up to fixed time $T$, and $D$ is smooth
odd with $D'>0$. Start each channel within $1/K$ of $u(x,0)/2$.
Write $s=a+b$, $j=a-b$ in density units, one unit of count being $1/K$.
The claim at all sampled times through $T$ is

$$
 h\sum_x |s_n(x)-u(x,nh^2)|=O(h^2+1/(Kh^2)).
$$

Here $s_n$ counts just the two incoming streams. The statement does not
estimate the digits individually. Constants can depend on the solution,
flux and time interval.

## Stability, rounding and storage

The function $q(p)=p/2+D(p)$ is strictly increasing onto the real line.
Define $f(q(p))=D(p)-p/2$. Then $f$ is odd and
$f'(q(p))=(D'(p)-1/2)/(D'(p)+1/2)$ lies strictly between $-1$ and $1$.
Consequently both outputs $(s\pm h f(j/h))/2$ strictly increase in each
input. Their sum is conserved, so varying one input at a time proves
nonexpansion in the sum of absolute channel differences. Streaming is
a permutation on this finite grid.

In count units both ideals are strictly positive at nonzero inputs.
At even totals round nearest, assigning an exact half-tie to either
channel by a fixed rule. At odd totals floor both and, if both are
integers, decrement either one. This is safe even if the larger input has
the smaller ideal. Equal inputs never trigger the two exceptions.
Choosing by larger input preserves exchange symmetry. For example,
$D(p)=p/4$ gives $f(q)=-q/3$. Input counts $(4,1)$ give ideals
$(2,3)$. Decrementing the channel of the larger input gives $(1,3)$,
whereas decrementing the larger ideal gives $(2,2)$. Specify which
convention to use for reproducible digits downstream.
Each channel error is at most $1/K$ in density units.

Before the end signal emit cumulative floors with the odd integral
correction. Strict increase ensures a newly decremented integral ideal
is at least the preceding floor. Closure can flush the missing unit.
Exactly one unit is necessary in the worst case because the very first
arrival could be the last. This measures post-processing inventory
including the digit, with counters free.

## Why the estimate holds

Write $p=u_x$, $Q=q(p)$ and $F=f(Q)$. Then $Q=p+F$ and
$u_t=p_x/2+F_x$. A reference imbalance $-hQ$ gives residuals
$O(h^4)$ in the total and $O(h^3)$ in the imbalance by centred Taylor
expansion below. Equal starting channels have $O(h)$ mismatch.
Summing over $O(h^{-2})$ steps already proves the requested first-order
estimate. The following adjustment improves the total estimate.

At each *fixed* space-time point define smooth functions
$r_0=0$, $r_{n+1}=p+f(r_n)$. These are auxiliary functions and use
the same $p$ throughout the recursion. Write

$$
 Z=\frac{Q_t-p_{xx}/6-F_{xx}/2}{1-f'(Q)},\qquad
 s_n^*=u,\quad j_n^*=-h r_n+h^3Z.
$$

Evaluate these at $t=nh^2$. The two reference channels are nonnegative
for sufficiently small $h$. Indeed $|r_n-Q|\le |Q|$ by induction, so
all arguments stay in a compact interval. There $|f'|\le\rho<1$.
The errors $r_n-Q$ and their derivatives through order two are
$O(\theta^n)$ for some $\rho<\theta<1$. To see this, differentiate
the recursion. At each derivative order the highest derivative error
is multiplied by $f'(r_n)$ and the remaining terms are bounded by a
constant times lower errors, by smoothness on the compact interval.
Induction and the geometric sum give the stated estimate. The same
argument gives uniform bounds for all higher derivatives needed below.

Let $F_n=f(r_n)$. Applying ideal collision and streaming to the reference
at time $t$ gives, with all right sides evaluated at $(x,t)$,

$$
 \begin{aligned}
 s'&=u+h^2(p_x/2+(F_n)_x)+O(h^4),\\
 j'&=-h(p+F_n)+h^3[-p_{xx}/6-(F_n)_{xx}/2+f'(r_n)Z]+O(h^5).
 \end{aligned}
$$

Indeed the post-collision imbalance is $-h F_n+h^3 f'(r_n)Z+O(h^5)$.
Streaming takes the centred average of each field plus the left-minus-right
half-difference of the other. Taylor expansion of the next reference gives
$u+h^2u_t+O(h^4)$ and
$-h r_{n+1}+h^3[Z-(r_{n+1})_t]+O(h^5)$.
The order-$h$ terms agree exactly. The definition of $Z$ cancels the
limiting cubic discrepancy. The residuals are therefore
$O(h^4+h^2\theta^n)$ and $O(h^5+h^3\theta^n)$ respectively.

Initially the normalized channel error against this reference is
$O(1/K+h^3)$. At each step stability adds at most the sum of these
residual bounds plus $2/K$ for binary closure. Summing the geometric
and uniform terms yields the displayed density estimate. This proof
uses no stability of the rounded map itself. It assumes exact comparison
of the real ideals when implementing the prescribed tie rules.

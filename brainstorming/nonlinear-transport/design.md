# From a diffusion equation to a carry

[Try the wave](walk.html) · [The framework](README.md) · [Detailed stability and error argument](review/design.md) · [Reproduce](design.py)

Suppose a material conducts more strongly when its temperature profile is steep. Given a conduction law, can we build a two-way integer carry that produces the corresponding diffusion equation at large scales?

**Proposed result, internally checked.** Yes for the class below, with increasingly many units per site. The two incoming counts carry a memory of the slope. The cell never asks its neighbours for temperature gradients. It only sees how many copies arrived through each of its two ports. A copy is a unit of count without persistent identity.

## One cell by hand

Put eight copies in the X input and none in Y. Ordinary binary carrying sends four each way. Our example sends six and two. Here is the recipe, with one adjustable count scale L set to 4.

1. Find the excess of the larger input over the smaller. Here it is 8.
2. Find t such that $t+t^3/L^2$ equals this excess. Try 4. It gives $4+64/16=8$.
3. Transfer $t/2=2$ from the larger stream to the smaller one. Both results are integers already.

With 40 copies the answer is $t=8$ since $8+512/16=40$. We send 36 and 4. Five times the first response would have sent 30 and 10. A larger imbalance changes the fraction routed across. This is a symmetric, count-conserving failure of superposition.

The cell may send earlier units as new counts arrive, but closes only once. Five successive batches of eight before the **same** closure produce precisely the forty-unit answer.

## Step 1. Where the two spatial directions went

Take grid position $(i,j)$. On the next layer $i+j+1$, the transverse index $i-j$ increases by one for X and decreases by one for Y. Use $x=h(i-j)$ as the coordinate **of a measurement along a layer** and advance model time by $h^2$ per layer. Neither shift has been assigned a scalar value in the arithmetic.

Use a laterally repeated strip, period one, with $h=1/N$ and N even. One parity of transverse indices is present on each layer, giving N/2 sites spaced $2h$ apart. The next layer uses the other parity. Equivalently, run both parities independently on the full periodic lattice and sample one. The two-channel streaming map is a permutation between these alternating layers. On a finite forward quadrant one can seed a sufficiently wide part of a diagonal with repeated inputs, keep the full outward boundary, and restrict to the central period whose backwards paths stay inside the seed. A free edge will not in general have the same behaviour.

Let K be the number of copies per density unit **per site**. Denote incoming counts divided by K by $a,b$, their sum by $s=a+b$, and their difference by $j=a-b$ in the remaining formulas. Here j is a channel imbalance, no longer a grid index. The two outgoing ideal densities are $(s+B)/2$ and $(s-B)/2$. The new total at x combines the right-moving output from $x-h$ with the left-moving output from $x+h$.

Write C for averaging those two spatial shifts and S for half the value at $x+h$ minus half the value at $x-h$. Before integer rounding this gives the exact update

$$
 s'=Cs-SB,\qquad j'=-Ss+CB.
$$

This is where the geometry enters. In particular an equal split has B=0, so the next total is a neighbour average. The Taylor expansion gives linear heat diffusion with coefficient 1/2.

## Step 2. Which law should the cell use?

Prescribe a smooth odd function D with strictly positive derivative. It specifies the **negative** of the physical flux as a function of slope p. We want

$$
 u_t=\partial_x D(u_x).
$$

Try a rule $B=h f(j/h)$, where f is odd. To work out f, suppose the measured total is a smooth profile u, with slope $p=u_x$, and the incoming imbalance is $-h q$ to first order. The outgoing imbalance is then $-h f(q)$. The streaming identities above tell us two things.

* The next imbalance is $-h[p+f(q)]$ at leading order. For consistency we need $q=p+f(q)$.
* The total changes by $h^2[u_{xx}/2+\partial_x f(q)]$ at leading order. Matching the PDE needs $D(p)=p/2+f(q)$.

Together they prescribe the rule:

$$
 \boxed{q=p/2+D(p),\qquad f(q)=D(p)-p/2.}
$$

The cell knows its incoming imbalance, so it can invert the first relation to compute the second. It need never be given p. The first relation is strictly increasing and onto. This is a change of variables on the graph of the desired flux. In operator language it is related to the reflected resolvent of a monotone operator, up to sign and scale.

For ordinary heat, $D(p)=p/2$ gives f identically zero. For our experiment $D(p)=p/2+p^3$, so $q=p+p^3$ and $f(q)=p^3$. If X is the larger input, $q=(a-b)/h$ in the local calculation. Multiply by $L=Kh$ and set $t=Lp$. Then $t+t^3/L^2$ is exactly the excess count, and the outgoing imbalance is the old excess minus t. This recovers the opening recipe. The linear test and the nonlinear test differ only in the cell law.

## Step 3. Why it is stable and what rounds off

The derivative of f at q is

$$
 f'(q)=\frac{D'(p)-1/2}{D'(p)+1/2}.
$$

It lies strictly between −1 and 1. Hence the two outputs are nonnegative and strictly increasing in either input. They conserve the total. The sum of absolute channel differences cannot grow under the ideal update. This is stability for the measured streams, with no norm placed on a whole MDN.

In count units keep the parity digit. At an even total round outputs to nearest, awarding a half-tie to the larger input. At an odd total floor both, subtracting one from the channel of the larger input if both ideals happen to be integers. Every error is at most one copy per output. Keep stationary digits on their layer. Binary closure is essential for the experiment and rounding can break exact nonexpansion. The [review](review/design.md) explains why this still suffices for convergence. Before closure the cumulative floors with the odd correction never decrease, so at most one unit need wait. Free counters and a signal that both inputs have finished are assumed.

For a fixed time interval with a smooth strictly positive periodic solution, equal starting channels to within one count of half the prescribed density, and sampled times $nh^2$, the proposed bound on the **mean absolute moving-density error** is

$$
 O(h^2+1/(Kh^2)).
$$

The [detailed derivation](review/design.md) gives the estimate on a full lattice. The same proof on the alternating lattice uses weight $2h$ for each active site. The first term includes the short adjustment from equal channels. The second pessimistically adds rounding errors over every step. Thus $Kh^2\to\infty$ suffices for convergence. The experiment uses $K=N^4$. This is a family of rules under refinement with a specified scaling, not a claim for fixed counts, individual digits, arbitrary initial imbalance or discontinuous solutions.

## A diagnostic that distinguishes the two PDEs

Take $u(x,0)=1+\cos(2\pi x)/8$. In linear heat diffusion its only varying component decays exponentially. In our test let $A=1/8$ and $k=2\pi$. At time zero the additional term is

$$
 \partial_x(u_x^3)=\tfrac34 A^3 k^4[\cos(3kx)-\cos(kx)].
$$

So there should be a third cosine even in the continuum limit. A fixed integer cutoff can make spurious harmonics. Compare a refinement series with an independent discretization of the PDE.

At time $1/128$, [design.py](design.py) gave the following. N counts slots per period before alternating parity. Errors compare the incoming density with a 512-site finite-volume calculation sampled at the same positions.

| N | Layers | Mean absolute difference | Third cosine |
|---:|---:|---:|---:|
| 32 | 8 | 0.00063662 | 0.00386986 |
| 64 | 32 | 0.00011125 | 0.00341884 |
| 128 | 128 | 0.00002592 | 0.00333682 |
| 256 | 512 | 0.00000635 | 0.00331831 |
| 512 | 2048 | 0.00000156 | 0.00331379 |

The finite-volume reference takes differences at faces, evaluates $p/2+p^3$ there, then differences the face fluxes with explicit step $h^2/8$. Its third cosine was 0.00331306 at 256 sites and 0.00331248 at 512. The two references differed by 0.000000366 in sampled mean absolute density. Neither reference is exact. The wave initialization, projection and reference solve use floating point. The carry itself compares integer cubics at rounding thresholds, including ties. The code preserves all deposit rows and both final streams and verifies their sum against all injected copies. At N=512, K is 68,719,476,736. Counts are processed in bulk. No efficiency claim follows.

## One waiting copy still needs memory

Fix a positive L in the cubic example. For d consecutive X arrivals the closed Y count grows like $(L^2d)^{1/3}/2$ with bounded rounding error to this asymptotic expression. No deterministic finite-state processor can achieve this exactly for unbounded inputs. Repeated X must eventually cycle, giving either bounded output or linear growth. Its closing adjustment can only depend on the state. An external clock or a readable output tally would count as extra memory.

In fact the worst-case control memory for inputs of length at most M is of order log M bits for fixed L. Two counters give the upper bound. If fewer than M/8 states sufficed, the pure-X path would cycle before M/8 with period less than M/8. Choose an integer multiple l of the period between M/4 and 3M/8. At lengths $n=\lfloor M/4\rfloor,n+l,n+2l$ the closed Y outputs would form an arithmetic progression. The second difference of the leading cube-root expression is negative with magnitude at least a constant times $M^{1/3}$ by strict concavity on this fixed scaled interval. Bounded rounding cannot hide it for large M. The one-copy inventory result therefore coexists with a growing information requirement.

The design is a discrete kinetic model inspired by MDN carrying. Its two directed streams are extra information. Pooling or ordinary carrying the input first can change the result. It does not give an operation on ordinary MDN equivalence classes. See the [framework and prior work](README.md#prior-work-and-status).

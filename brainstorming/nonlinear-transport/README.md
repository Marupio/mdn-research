# Can we design a carry from a differential equation?

[Start with the wave experiment](walk.html) · [Build the carry by hand](design.md) · [Proof and assumptions](review/design.md)

Ordinary heat diffusion makes a single cosine wave flatter. Its wavelength stays the same. Suppose the material conducts disproportionately well where the temperature profile is steep. Can we make that change show up by changing only how a cell routes its carries?

**We found a way to go from a family of nonlinear diffusion equations to two-direction integer carries.** The inputs remember which way they arrived. Each cell keeps a binary digit. In the model studied here the smooth, large-count limit of the moving streams obeys the prescribed diffusion equation. This is a proposed mathematical result under explicit assumptions, with a derivation, internal review and finite tests.

## One cell, two ways to send eight copies

Put eight copies through the X input of a cell. Ordinary binary settlement sends four copies one step along X, four one step along Y. Our example sends six and two. Nothing remains. Now scale the input by five.

| Arrivals X, Y | Ordinary outputs | Designed outputs | Copies retained |
|---|---|---|---:|
| 8, 0 | 4, 4 | 6, 2 | 0 |
| 40, 0 | 20, 20 | 36, 4 | 0 |
| 4, 4 | 4, 4 | 4, 4 | 0 |

In the second row five repeats of the first response would have given 30 and 10. The stronger imbalance sends a larger **fraction** straight through. The third row tests what the direction labels contribute. Identical unlabelled piles of eight have different effects.

For this table find t from $t+t^3/16$ equal to the excess of one input count over the other. Move $t/2$ copies from the larger stream to the smaller before rounding. Eight gives t=4 and forty gives t=8. The 16 comes from a chosen measurement scale. The [derivation](design.md) explains how the cubic got there.

**What changed.** The forward grid, binary residue and two outgoing directions remain. We added directional information and an end signal, then allowed the two outputs to differ. Two copies arriving together down one port need not be equivalent to the two ordinary children of their parent. We are studying transport built out of MDN carrying. It is a different model from arithmetic on ordinary MDN equivalence classes. For nonlinear operations preserving that equality, see the [earlier parity interaction](../nonlinear-swarm/README.md).

## How a wave fits on a digit grid

One cell has position (i,j). Read the whole layer with i+j fixed. Across that layer, i−j labels position. One X step takes a unit to the next layer and one slot right. A Y step takes it to the next layer and one slot left. We can **choose** to read the succession of layers as time. Position and time are coordinates of this experiment. The shift symbols X and Y have no scalar values.

Each cell receives a stream from each side. Add their counts and divide by K, the number of copies per unit density at a site. That reading is one dot on the wave. The difference of the streams carries information about the slope. After the cell closes it has sent all but the parity digit onward. The stationary digits record where counts were deposited. They are excluded from the plotted moving density. Both streams and the deposits are accounted for.

Try **Start at zero**, then advance to the final layer. Both waves flatten. Subtract each wave's own mean and first cosine. The designed wave has grown a much smaller three-cycle component. The linear reference is nearly flat after subtraction. That is the signature we predicted from the PDE before comparing the numbers.

The test uses one laterally repeated period. At a fixed model time, refining the slot spacing from 1/32 to 1/512 took the measured third cosine from 0.003870 to 0.003314. An independent finite-volume calculation gave 0.003312 at 512 sites. The latter is a numerical reference. [Table, harmonics and limitations](design.md#a-diagnostic-that-distinguishes-the-two-pdes)

## A framework for going up a level

A PDE specifies geometry, balance and a constitutive law. Here we can write down their discrete counterparts separately. The choices matter even when the displayed digits look identical.

| Object | What needs specifying | This experiment |
|---|---|---|
| Geometry | Sites, directed edges and boundaries | Forward layers, two labelled ports, repeated transverse period |
| State | What survives between arrivals | Two counts, cumulative sends and any unsent units |
| Balance | What cannot be lost | Arrivals = sends + retained digit at closure |
| Local law | How to divide the sends | An imbalance response chosen from a flux curve |
| Composition | Which schedules represent the same experiment | Count totals, irrevocable sends, one end signal per cell |
| Observation | What can be read | Moving counts, stationary binary digits and outgoing port totals |
| Scaling | What stays fixed as the grid is refined | Slot step h, time step h², count scale K per site |

For a complete finite sweep in a triangle or rectangle, prescribe all external injections and all incoming edges, taking omitted inputs to be zero. Retain every outgoing boundary edge separately. For a whole vector of incoming counts n, write C(n) for the specified closed output vector and r(n) for retained units. If arrival labels and totals alone determine C and r, induction up the layers gives a unique final grid and boundary. Additional internal state must be specified if later batches can continue the experiment. A periodic transverse strip is still forward in the layer index. Cycles back to a previous layer would require a separate termination argument.

### A design rule for monotone diffusion

Write p for the gradient of the observed density. Specify the negative of the desired flux by a smooth odd curve D with positive derivative. In one space dimension the equation is

$$
 u_t=\partial_x D(u_x).
$$

Build a graph of the local response f by tracing the following pair as p varies:

$$
 q=D(p)+p/2,\qquad f(q)=D(p)-p/2.
$$

The cell uses the measured incoming imbalance divided by h as its argument q. Its outgoing imbalance in density units is $h f(q)$. Along a smooth solution with rightward X steps, incoming imbalance divided by h approaches **minus** the first expression at slope $u_x$ after the initial adjustment. Oddness handles the sign. The sum of outputs follows from conservation, so this prescribes both ports. At integer closure round as in the [design note](design.md#step-3-why-it-is-stable-and-what-rounds-off).

The two half-slope terms are determined by the two neighbouring shifts and the time scaling. Choosing $D(p)=p/2$ restores ordinary splitting. Choosing $D(p)=p/2+p^3$ gives the hand example. In the latter the local rule changes with the resolution through Kh. The proposed mean absolute error for moving density is $O(h^2+1/(Kh^2))$ on smooth strictly positive periodic solutions at sampled times. This describes a family of scalar, one-dimensional problems. We have no derivation here of incompressibility, momentum balance or a Navier–Stokes limit.

### How much must a cell keep in hand?

Imagine a cell that has received twelve X units. It might hear “finished” now. Or four Y units might still arrive. In one of our other rules those futures require (12,0) and (9,7). To remain correct either way, it can have sent at most nine X and zero Y. At least three units must wait, even though the final digit will be zero in both cases.

Here is a general answer for irreversible sends of indistinguishable units that may be directed to any port. Assume the cell may receive arbitrary further inputs, all counters are available, there is no upper limit on how much it can send at one event, and closure can release held units. For each output port e set

$$
 L_e(n)=\min_{m\ge n} C_e(m).
$$

The inequality on count vectors is component by component. The minimum includes stopping now. **The minimum possible inventory at this prefix is exactly the number received minus the sum of those minima.** Sending more on any edge risks a retraction. Conversely the set of possible futures shrinks on every arrival, so every minimum is nondecreasing. Send the increases as they occur and flush the differences at closure. The minima are simultaneously affordable since each is bounded by the current closed target. This proves the assertion without assuming that the minima occur in the same future. It is an existence argument, with no claim of an efficient minimization algorithm for arbitrary laws.

For a nonnegative real conservative flux map F, here is the large-count version. Assume continuous, homogeneous of degree one and closed integer outputs within a fixed constant of F in each port. Then a bounded inventory independent of the input size is possible **exactly when every output is nondecreasing in every input**. If monotone, the minima lie within the rounding bound of the current ideals. If some output decreases between two ordered input vectors, continuity gives a rational example, and scaling gives integer prefixes with a linearly growing drop. Every other minimum is bounded by its own present closure, so this drop forces linearly growing inventory along those prefixes. The same monotonicity is equivalent to ideal nonexpansion in the sum of absolute differences. An increase in one input cannot amplify differences if every output moves the same way and the sum is conserved. A single output moving backwards gives strict amplification. This last connection is classical.

The inverse-designed law is not homogeneous at fixed Kh. Its ideal map is strictly monotone, which still suffices, and its rounding rule requires just **one unsent unit** with unbounded counters. For fixed positive Kh, the example needs order log M bits of control for up to M arrivals. [Why these costs differ](design.md#one-waiting-copy-still-needs-memory)

### A revealing failure on the way to the PDE

My first cubic choice sent an ideal imbalance $\lambda(a-b)^3/(a+b)^2$ from counts a,b. That is a different rule. Its strength parameter has an exact threshold.

* Up to and including 1/5, one waiting unit suffices and the ideal map does not amplify input differences in the sum of absolute values.
* Above 1/5, some inputs require storage proportional to their size. At strength one the worst fraction tends to a quarter. The twelve-unit example above scales to arbitrarily large witnesses. [Proof and slope of that growth](review/README.md)

Yet in a smooth density field the two channels differ by order h. Cubing that difference at fixed density makes the response too small to survive in the leading PDE. **The leading law is ordinary heat diffusion.** The nonlinear correction does survive after division by h². The [independent expansion](continuum-review.md) gives its PDE. The [numerical check](heat.py) uses period $2\pi$, K equal to N⁶, final time $\pi^2/16$, and initial density $2+\cos x$. The predicted first-cosine correction relative to ordinary splitting was −0.01407887 by quadrature. At N=256 we measured −0.01407553. This failure motivated putting the resolution into the inverse design.

## Two other paths through the swarm

* **[A collision leaves two stationary digits](rays/README.md).** Six X units meet four Y units. An asymmetric decision at a mixed pair gives outgoing counts seven and three. At the next two sites the odd counts leave one digit each, restoring six along X and reducing Y to two. Several well-separated crossings can stop the weaker beam. Adjacent crossings break that prediction. This law achieves the general minimum with a two-unit reserve.
* **[A grid that reads order](wild/README.md).** A binary rectangle programs a network of turns and comparators. Feed a pair into every row. Count pairs exiting the top to recover the longest chain of marks that can be visited strictly upward and rightward. Two grids with identical ordinary carry exits now report different answers. The classical sequence-comparison algorithm is doing real work here. Pair encoding itself is dispensable.

## Prior work and status

* [Bond and Levine, Abelian Networks I](https://arxiv.org/abs/1309.3445) and [Holroyd, Levine and Winkler, Abelian Logic Gates](https://arxiv.org/abs/1511.00422) give the broader order-independent network and finite-state framework. The unbounded counters and terminal flush here matter.
* [Crandall and Tartar's conservation and monotonicity principle, stated in Tadmor's lectures](https://www.math.umd.edu/~tadmor/conf/CIME%20Lectures%201997%20Tadmor.pdf#page=15) explains the ideal stability criterion. The graph transformation uses the familiar [reflected resolvent](https://arxiv.org/pdf/1108.4404#page=7). In that notation $f(q)=-R_{2D}(2q)/2$.
* [Two-velocity lattice Boltzmann schemes](https://www.aimsciences.org/data/article/export-pdf?id=6430075a7aed032bb9d4028e) are close in geometry, collision and streaming. That reference treats a different conservation law. [Tiskin's semi-local string comparison](https://arxiv.org/abs/0707.3619) is the closest comparator for the marked rectangle.

These precedents do not establish the particular claims here or establish priority. The contribution under study is the combination of binary closure, sharp local inventory, direction-labelled carry geometry, and the derivation and integer implementation for a prescribed diffusion law. The result belongs to the chosen observation. The binary deposits become a small error in the smooth high-count limit. Whether a limit with **non-negligible deposits** has a useful closed macroscopic description is open.

I [recorded the inventory prediction](prediction.md) before the two exploratory results. Two independent scouts developed the beam and ordering rules. A third agent attacked the storage threshold and inverse design and sharpened both estimates. The ordering scout separately checked the first cubic expansion. I developed the framework, inverse design, integer and finite-volume solvers, and independent checks. These are internal arguments. No external review, speedup, industrial validation or novelty claim. Three agents and small local runs, about ten minutes elapsed. Per-agent tokens and charges unavailable.

## Reproduce

From the repository root with Python 3, NumPy and assertions enabled, run

~~~sh
dir=brainstorming/nonlinear-transport
python3 -B "$dir/design.py"
python3 -B "$dir/heat.py"
python3 -B "$dir/audit.py"
python3 -B "$dir/review/check.py"
python3 -B "$dir/rays/check.py"
python3 -B "$dir/wild/check.py" build/nonlinear-swarm/native
~~~

The native adapter is optional. Omit its path or [build it as before](../nonlinear-swarm/README.md#reproduce). It checks the two ordinary boundary reconstructions. The existing C++ library has no directional version of these new carry rules.

The independent audit compares integer rounding, symmetry and live inventory on 130,410 cases, 1,600 mixed-prefix minima for the beam law and both edges of 4,096 marked boards against dynamic programming. The scout tests include 200 pairs of random schedules, 120 beam arrays, 8,256 rectangles, and all input counts through total 160 for four cubic strengths. The browser experiment ran at widths 360 and 1080 and reproduced the Python third cosine at all three displayed resolutions. It uses the same integer threshold method as the Python carry solver.

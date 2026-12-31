# How slowly an exploding carry front leaves a face

Consider the three-dimensional binary forward carry starting from 12 at unity. Let \(h(n)\) be the smallest \(z\) among cells receiving a positive amount on layer \(x+y+z=n\). The face is \(z=0\). Write \(\log\) for the natural logarithm.

**Theorem.** For all sufficiently large \(n\),

\[
 \log_2(\log n)-O(1)\ \leq\ h(n)\ \leq\
 2\log_2(\log n)+O(1).
\]

In particular \(h(n)=\Theta(\log\log n)\). The same bounds, with seed-dependent additive constants, hold along each coordinate for every exponentially growing finite nonnegative input in three dimensions. Whether \(h(n)/\log\log n\) has a limit is open here.

## Why every shallow slab eventually empties

Start with any finite pile \(N>0\) at unity. Let \(B_k\) count all units entering the plane \(z=k\) **from below** over its entire history, with \(B_0=N\). Let \(T_k\) be the last layer on which the slab \(z\leq k\) has an arrival. We first prove inductively that these quantities are finite and bound them. Within its own plane a firing spends two units and sends two forward. Thus the active mass in the plane is at most \(B_k\) at every time.

After the final injection into any plane with input budget \(B\geq1\), put \(\ell=\lceil\log_2(B+1)\rceil\). While the plane stays active it must settle at least one unit in any block of \(\ell\) steps. Otherwise all amounts on all those layers are even. Follow the occupied cell of largest \(x\) along its \(x\)-child. While all arrivals are even this remains the rightmost occupied cell, and its amount halves each step, since the other possible in-plane parent lies beyond the right edge. Its positive starting amount would have to be divisible by \(2^\ell>B\). Each lost unit reduces active mass, so the plane empties within \(B\ell\) steps. This quantifies the leading-edge termination argument for conservative planar chip-firing. [Inagaki, Khovanova and Luo, Lemma 2.2](https://arxiv.org/html/2601.09125v2#S2.SS2)

This proves finiteness for plane zero. Each firing in plane \(k\) also injects one unit into plane \(k+1\). Hence \(B_{k+1}\leq (T_k+1)B_k\), and the final injection there is no later than \(T_k+1\). For a plane receiving any input,

\[
 T_{k+1}\leq T_k+1+B_{k+1}\lceil\log_2(B_{k+1}+1)\rceil.
\]

An empty plane adds no lifetime. Set \(S_k=\max(2,B_k,T_k+1)\). The estimates give \(S_{k+1}\leq C S_k^2\log(2S_k)\) for an absolute \(C\). For clarity, let \(u_k=\log S_k\). First \(u_{k+1}\leq 3u_k+C_1\), so \(u_k=O(3^k)\). Substitution in the sharper inequality gives \(u_{k+1}\leq 2u_k+O(k+1)\). Dividing by \(2^{k+1}\) and summing proves \(u_k=O(2^k)\). Thus

\[
 T_k+1\leq\exp(C_N 2^k).
\]

## How a large pile keeps activity near a face

Start an isolated pile of size \(B\) and count heights relative to its site. Compare integer carrying with a divisible rule that sends exactly half to each child. On the plane two steps above the pile, take \(x=\lfloor(t-2)/2\rfloor,\ y=t-2-x\). The divisible arrival after \(t\) steps is

\[
 B\,\frac{\binom{t}{2}}{4}\,
       \frac{\binom{t-2}{x}}{2^{t-2}}
 \ \geq\ c B t^{3/2}\qquad(t\geq 4).
\]

The two upward steps can be placed anywhere on a route. The remaining steps follow the central binomial coefficient, whose normalized value is bounded below by a constant times \(t^{-1/2}\).

Let \(E_j(t)\) be the maximum per-cell shortfall from the divisible rule on plane \(j\). It starts at zero. The two in-plane parents give \(E_0(t+1)\leq E_0(t)+1\). With an additional parent below, for \(j=1,2\),

\[
 E_j(t+1)\leq E_j(t)+\tfrac12E_{j-1}(t)+\tfrac32 .
\]

Consequently \(E_0(t)\leq t,\ E_1(t)=O((t+1)^2),\ E_2(t)=O((t+1)^3)\), uniformly in \(B\). Choose \(t=\lfloor\epsilon B^{2/3}\rfloor\). The divisible arrival is at least a constant times \(\epsilon^{3/2} B^2\) and the shortfall is at most a constant times \(\epsilon^3 B^2\), for all sufficiently large \(B\). Fix a small positive \(\epsilon\). A single site two planes farther in then receives at least \(aB^2\) for some fixed \(a>0\).

The required large starting pile exists in the actual run. After nine steps, 12 at unity delivers 27 to \((3,3,3)\). If \(T\) denotes one step, it is monotone and \(T^s(m A)\ge m T^s(A)\) for integers \(m\ge1\), directly from the floor. Thus 12 delivers at least \(12\cdot 2^j\) to \((3j,3j,3j)\) for every \(j\). Choose \(m\) so that \(b_0=12\cdot 2^m\) is above the block threshold and \(ab_0>1\). Then fix \(z_0=3m\); the pile at \((3m,3m,3m)\) dominates \(b_0\).

Use the two-plane construction repeatedly, discarding other positive arrivals for the lower bound. At height \(z_0+2j\) we obtain a pile of size \(b_j\), with \(a b_j\ge(a b_0)^{2^j}\). Even the last block leading to that site takes \(\lfloor\epsilon b_{j-1}^{2/3}\rfloor\) steps. Hence \(T_{z_0+2j}\ge\exp(c_1 2^j)\) for all sufficiently large \(j\). Monotonicity in \(k\) gives \(T_k\ge \exp(c_2 2^{k/2})\) after adjusting constants for the offset and for odd heights.

For an origin seed, the first empty layer of a slab stays empty forever because no carry moves downward. Thus \(h(n)\le k\) exactly when \(n\le T_k\). Applying the lifetime upper bound at \(k=h(n)\) and the lifetime lower bound at \(k=h(n)-1\) gives the asserted inequalities.

## Other growing finite inputs

After its last injection any finite nonnegative input is a single-layer front. Its future support has at most \(O(n^2)\) sites per layer. If its mass grows exponentially, some cell must eventually receive at least 12. Its future dominates the translated seed-12 evolution, giving the upper bound on its minimum height.

For the opposite inequality, fit the front inside the forward cone of its componentwise lower corner. All its sites are at one fixed layer distance \(r\) from that corner. If \(K\) is the maximum entry, a pile \(2^r K\) at the corner dominates the front after \(r\) steps: all divisions through those steps are exact and each reachable site receives at least \(K\). The slab-lifetime upper bound applies to this single pile. The finite time and height offsets change the bounds by additive constants. Permuting axes proves the other two coordinate statements.

## Exact checks and precedent

For the seed 12, the last occupied layers of \(z\leq k\) for \(k=0,1,2,3,4,5\) are \(7,14,29,84,505,11472\). The [finite calculation](check_face_retreat.py) discards only cells above the chosen slab and compares every retained cell with the full 3D prototype through layer 32. It also checks the nine-step diagonal bootstrap and rational rounding bounds for isolated piles. The asymptotic conclusion follows from the inequalities above.

Bramson proved that the minimum in a critical **random branching walk** is asymptotic to \(\log\log n/\log 2\) under his hypotheses. The divisible carry comparison has mean growth \(3/2\) and two of three directions stay in the current plane, giving the same critical product \((3/2)(2/3)=1\). Integer carrying pairs the arrivals at a common site and has no independent random branching assumption. Bramson's constant lies at the lower endpoint of our bounds. Whether these deterministic dynamics attain it remains open. [Bramson (1978)](https://doi.org/10.1007/BF00715186) · [Dekking and Host (1991)](https://doi.org/10.1007/BF01193752)

# When does moving piles apart save work?

[Programme](README.md) · [Experiment](piles.py) · [Earlier staircase proof](../manuscript/chip_firing/staircase.tex)

Start with four units at each of $(0,k),(k,0)$ on an otherwise empty binary quadrant. Each pair sends one unit right and one up. Count pairs moved anywhere, all the way to extinction. When $k=0$ both piles are at unity. Separately each costs five. At gaps 0, 1, 2, 3 and 4 the joint costs are **15, 11, 14, 10, 10**. Increasing a gap can increase work. This example is already implicit in the staircase paper. Its sharp cutoff for *any* extra work leaves open the amount of work when the separation is comparable with the width.

## Experiment

Let each pile have $H^3$ units. Subtract twice the cost of one pile. The table records exact extra pair counts. The common start layer is $k$. Every sweep retains the entire next row. The program checks mass and twice the work against the total rise in layer number. For a limiting comparison divide the entries by $H^5$.

| H | $k/H=0$ | 1/2 | 1 | 5/4 | 3/2 | 2 |
|---:|---:|---:|---:|---:|---:|---:|
|4|443|426|125|129|104|0|
|8|12790|12017|2650|2471|172|0|
|16|425864|373759|79950|57768|0|0|
|32|14128441|11623383|2516235|1702079|0|0|
|64|449172292|368785865|78856196|53833404|0|0|

At scaled gap 1 the last two normalized costs are approximately 0.0750 and 0.0734. That suggests leading-order interaction there. It does not prove it. Run `python3 -B research/programme_2026-12-30/piles.py`.

## A useful intermediate result

**Draft argument from an independent reader, checked here.** On every fixed interval $0\le k/H\le R$ the linearly interpolated normalized excess curves are bounded and uniformly Hölder continuous of exponent $1/2$. In particular some subsequences converge uniformly. This leaves uniqueness open.

Use local time $t=x+y-k$ and horizontal coordinate $i=x$. Thus the piles start at $i=0,k$. The number fired is the floor of the mean of the two parents at $i-1,i$ after the initial halving. Comparing gaps $k,l$ aligns the left piles automatically. Write $B=2H^3,\ \delta=|k-l|\ge1$. Ignoring floors gives at time $t$ two translated binomial kernels each weighted by $B/4$. Adjacent binomial probabilities differ by at most $4/(\pi(t+1))$ by the [two-step displacement estimate](../math_review_2026-12-30/planes.md), since one index step here is two in displacement. The linear gap is $O(B\delta/(t+1))$. Each rounded field differs from its linear version by at most $(t+1)/2$.

Take $t=\lceil\sqrt{B\delta}\rceil$. The maximum gap is then $O(t)$ and remains so because the integer mean with flooring is monotone and commutes with adding a constant integer to both parents. Up to that row the work difference is at most $Bt$. The [finite support bounds in §A](../../brainstorming/carry-operators/frontier/retreat.md) give $O_R(H^2)$ rows of width $O_R(H)$ per experiment. Hence the later cost difference is also $O_R(Bt)$. Divide by $H^5$ to obtain $O_R(\sqrt{\delta/H})$. Linear interpolation preserves this type of bound by treating two partial mesh intervals and their intervening full interval separately. Uniform boundedness follows from the row count and mass. Apply Arzelà–Ascoli. Subtracting the single-pile baseline changes no difference.

The [scaling paper](../manuscript/chip_firing/scaling/README.md) concerns a single injection. A proof that two point sources select a unique limiting profile, with controlled singular initial data, would change this line of work. Repeating simulations alone cannot do so.

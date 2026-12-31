# Why the last triangle starts at full width

Put 16 counters at the origin. Every pair sends one counter to each forward neighbour, leaving a single digit if the count was odd. Draw a dot wherever a counter **arrives**, even if every counter there will move on. On each diagonal count the dots. The list is

    1  2  3  4  5  4  |  5  4  3  2

The first shrinkage was temporary. The last uninterrupted descent starts at 5, the widest row ever reached. Why could the final descent never start from a narrower row?

[Inagaki, Khovanova and Luo, §7, Conjecture 7.3](https://arxiv.org/pdf/2601.09125v2#page=15) ask this for a power of two at the origin, starting with two counters. The following is my reconstruction and check of the argument from Astra explorer 03. It appears to settle the conjecture for **every integer pile of at least two counters**. Treat it as a proposed proof pending independent specialist review. I have not established priority.

## Count the cells sending pairs instead

In the example the numbers of cells **sending** at least one pair were

    1  2  3  4  3  |  4  3  2  1  0

A contiguous row of w sending cells feeds w+1 cells on the next diagonal. So it suffices to prove that if the widest sending row has W cells, the last W sending rows have widths W, W−1, …, 1. The last W receiving rows then have widths W+1, W, …, 2. No earlier row can extend that run because W+1 is the maximum. The number of rows in the terminal triangle is therefore the maximum receiving width minus one, exactly as required.

## Proof for review

Write t=x+y for the diagonal, d=x−y for sideways position, and q(t,d) for the number of **pairs** sent there. Only d of the same parity as t occurs. Extend by zero outside the quadrant. At t=0 only d=0 is positive, with q equal to half the pile rounded down. Thereafter

    q(t+1,d) = floor((q(t,d−1) + q(t,d+1))/2).

Keep all incoming counts. Each layer loses to settled digits the number of odd arrivals. A nonzero constant total cannot persist forever, since without odd arrivals the support gains at least one site per step. Thus the process stops. Call the first row with no pairs L.

**Shape of a row.** The positive sites form a symmetric contiguous interval on the parity lattice. Moving out from the centre on either side, positive q values decrease strictly. To see the induction, two consecutive outward averages on one side use a triple a,b,c of successive parent values. If the outer average stays positive, either a>b>c≥0, or c=0 with a>b≥2. The two numerators differ by at least two, so rounding preserves strict decrease. At a central pair b,b the new centre is b and the next rounded average is strictly less. From a single centre the next two central values agree by symmetry. Two positive parents produce a positive child so no interior gaps form. This includes the possible death of a singleton.

Consequently width drops by at most one per step. The last positive row has a single central site and L is odd. At every t<L its width is ≤L−t.

**A lower bound at the centre.** At even t<L put m=q(t,0), K=t/2+m. Strict outward decrease gives q≤max(K−x,0) at each site of that row, since one move along the row increases x by one. This upper bound propagates. At a new cell with x<K the two parental bounds are K−x and K−x+1. Rounding their mean down gives K−x. At x=K the bounds are 0 and 1, again giving zero, and farther out both are zero. Apply this to the last positive centre x=(L−1)/2. Hence L≤t+2m−1.

**Why an edge reached once can still be reached when needed.** Let D=W−1 be the furthest sideways position ever sending pairs, and let s be its first visit. The case D=0 is immediate. The row at s has width D+1, so

    D ≤ s ≤ τ = L−D−1.

Both s and τ have parity D. At every even t up to τ−D, the centre bound gives q(t,0)≥D+1. Compare q with the ramp g(d)=D+1−d on 0≤d≤D+1. Its slope makes it unchanged by the rounded mean at interior sites. Thus q−g itself evolves by the same rounded average there.

Up to time τ consider only compatible sites in

    max(0,t−(τ−D)) ≤ d ≤ D.

This is the part of the half-grid that can still affect the final site (τ,D). At d=0 the difference is nonnegative whenever that boundary is needed. At d=D+1 it is always zero by maximality of D. Through and including the first visit to D, the differences within the interval form a nonnegative prefix and a strictly negative suffix, either possibly empty. At t=0 this follows from the lone pile, including the zero extension. For the induction, among adjacent parent pairs only one can straddle this sign change. Two nonnegative parents keep the sign, as do two negative parents. An exterior zero paired with a negative integer still gives a negative rounded average. The moving lower endpoint simply discards sites. Whenever the new site is not the centre both parents are retained or on the exterior boundary.

At time s the rightmost difference is nonnegative, since g(D)=1. The sign order forces the entire retained interval to be nonnegative. Nonnegativity now propagates up to τ. Hence q(τ,D)≥1. At τ the width is W with exactly W steps until the first zero row. The only possible ending is W, W−1, …, 1, 0. This proves the claim.

## Tests and limits

[Direct arrival calculation](arrivals.py) · [Recorded results](arrivals.txt). Run `python3 arrivals.py`. The verifier follows arrivals, counts the longest decreasing suffix directly, and separately checks the translation by one cell. It passed 144,176 rows across 545 pile sizes, including every power of two from 2 through 1,048,576. The incoming total includes every cell before settlement and stops when no further counter travels. No infinite boundary is assumed.

The proof requires a single initial pile. The induction uses strict outward decrease. A symmetric starting row with a plateau can fail. No claim about the related binomial line input follows from this argument.

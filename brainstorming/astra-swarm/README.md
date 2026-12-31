# One overlapping digit can start a square of carries

Two identical piles on the same starting diagonal may be far enough apart to settle separately. How far is enough? The answer comes from watching a **single** pile. Count how many cells on each diagonal receive anything, even if they finish empty. The longest such row tells us exactly how many steps apart the piles have to start.

[Review and failure cases](review.md) · [The proof by differences](#why-the-widest-row-comes-back) · [A second proof by a ramp](countdown.md) · [A switch that a detector cannot see](detector.md)

## Four counters in each pile

Put four counters at the origin. Each pair sends one right and one up. One unpaired counter stays. Nothing enters the quadrant from outside. Each diagonal is a layer t=x+y. A cell inside it is labelled by its signed sideways position d=x−y. Moving one place along a row changes d by two. The rows below include the full incoming counts before any pairs on that row move.

| Layer | Arrivals | Pairs sent per cell | Digits left |
|---|---|---|---|
| 0 | 4 | 2 | 0 |
| 1 | 2 2 | 1 1 | 0 0 |
| 2 | 1 2 1 | 0 1 0 | 1 0 1 |
| 3 | 1 1 | 0 0 | 1 1 |

Now put copies at (0,2) and (2,0). The gap is two steps along their common starting diagonal. Slide the two settled grids into place. They share a single 1 at (2,2).

1. That pair fires, sending one to (3,2) and one to (2,3).
2. Each of these cells already had a 1 from the final row of one copy. Both fire.
3. Their shared child (3,3) gets two and fires too.

Those four extra firings fill a two by two square. At gap one the hole in 1 0 1 postpones contact until the last row. At gap three there is no contact at all. This is the first safe gap, exactly the length of the widest arrival row.

For a less obvious example, start with 16 counters. The receiving widths are

    1  2  3  4  5  4  5  4  3  2

The first dip reverses. The last descent starts at five, the full width. **Why does the final countdown always start at full width?**

## Why the widest row comes back

This section restates the argument developed by explorer 13 on 20 December 2026. Explorer 03 found a [different argument](countdown.md) while studying the spread of (1+X) raised to a power. Both are proposed proofs awaiting specialist review. The single-pile claim includes [Inagaki, Khovanova and Luo, Conjecture 7.3](https://arxiv.org/pdf/2601.09125v2#page=15), which asks about powers of two. Neither novelty nor priority has been established here.

**Claim.** Start with any integer pile M≥2. If the widest receiving row has W+1 cells, the last W nonempty receiving rows have widths W+1, W, …, 2. All earlier occurrences of full width are followed by another one two layers later.

Count pairs sent at each cell. Write q(t,d) for this count. The starting row has floor(M/2) at the centre and zero elsewhere. From then on,

    q(t+1,d) = floor((q(t,d−1)+q(t,d+1))/2).

Use zeros outside the support and keep only positions d with the same parity as t in row t. At any cutoff the settled digits plus all arrivals still waiting contain M counters. The process stops. Otherwise after the last retained 1 there would be a nonzero constant arrival total, all counts even, and the rightmost positive arrival would halve at each step forever.

### Take differences across the row

Read one half of each symmetric row, starting at the centre or just to its right. For each d≥0 let

    p(t,d) = q(t,d) − q(t,d+2).

At layer 3 of the 16-pile the arrivals are 2, 6, 6, 2. The right half sends 3, 1, 0, … pairs, so the successive drops are 2, 1, 0, … . A useful simplification occurs when we follow those drops one layer forward. Each drop sends its smaller half outward and the larger half inward. At the centre discard its inward half from this auxiliary calculation. Nothing is discarded from the actual grid.

Indeed, subtracting the two rounded averages and first removing the common integer q(t,d+1) gives

    p(t+1,d) = floor(p(t,d−1)/2) + ceil(p(t,d+1)/2).

For d=0 take p(t,−1)=0 by reflection. Thus the two old drops 2, 1 at positions 1, 3 become 1, 2 at positions 0, 2. The drops remain nonnegative.

### The edge has only two choices

On each half-row with at least one firing, positive drops occupy every permitted position out to an edge R. As soon as one drop is at least two, every drop farther out, except possibly the last one, is at least two as well.

Here is the induction. Both properties hold for the single initial drop. Each positive drop sends at least one inward, covering all permitted positions through R−1. The new edge reaches R+1 exactly when the old edge drop is at least two. If the new drop at d is at least two, the old drop at d−1 was at least two or the one at d+1 was at least three. Take a farther new position e that is not the new edge. Then e−1≥d+1 and e+1≤R. By the old properties, e−1 had at least two and e+1 had at least one. Each sends something to e.

Suppose the edge shrinks. Its old drop was one. If there was any larger drop, the position R−2 had at least two. Its outward contribution and the old edge's inward contribution give at least two at R−1. The edge therefore returns to R on the next step. **The only alternative is that all drops are one.** In that case each moves inward, and the edge continues to shrink until the row empties.

At the last occurrence of the greatest edge it can neither grow nor return. Thus the countdown has begun. Since q is the sum of the drops from that site outward, the firing sites form a contiguous symmetric row of length R+1. The next arrival row has length R+2. So the greatest edge is W−1 and gives exactly the W final rows claimed. This also handles W=1.

### A test using just two counts

Explorer 25 noticed that on any nonempty arrival row after the origin, the first two positive counts tell us whether we are already in the final triangle. Read from either edge. **The pairs (1,1), (1,2) and (1,3) mean yes. All other pairs mean no.**

For example, with 64 counters these two rows leave the same seven digits on their occupied spans.

| Layer | Incoming counts | Digits | Next two widths |
|---|---|---|---|
| 10 | 1 5 11 14 11 5 1 | 1 1 1 0 1 1 1 | 6, 7 |
| 18 | 1 3 5 6 5 3 1 | 1 1 1 0 1 1 1 | 6, 5 |

The first count is the outermost firing count on the preceding row. When that count is one, the next arrival is one plus the adjacent firing count, or one if no adjacent firing site exists. On a half-row with at least two positions the adjacent firing count is one plus the next inward drop. It is two precisely when that drop is one. By the invariant, an edge drop of one and a penultimate drop of one force every drop to be one. With a single central site or a central pair the first two arrivals are (1,1) or (1,2) respectively when the edge fires once. This gives the test. It predicts the end on layer 18+7−2=23 for the second row.

These two counts refer to the incoming boundary. They are not two settled digits. The test depends on a single initial pile.

## Back to the two piles

On a countdown row of radius r (width r+1), both outer arrivals are one. This follows directly from the outermost drop being one on the preceding firing row. For two piles separated by g steps, with 1≤g≤W, take the countdown row of radius g. Its two translated copies meet at a single endpoint. The next g−1 rows supply waiting ones on the two adjacent sides of a g by g square growing right and up from that point. The shared pair fires, each side site fires with help from its waiting one, and every interior site receives at least one extra counter from each parent. All g² sites fire at least once. The square is a lower bound. With 16 counters per pile at gap three, both (5,6) and (6,5) fire **twice more** than in the separate runs. Thus (6,6) gets four extra counters, even though two would have sufficed.

This argument can start from the two separately settled displays. Carrying in each copy before combining is a legal sequence on the joint input. Every firing total is determined layer by layer from the two parental totals and the local input. Hence a different legal order of complete settlement gives the same counts. At gaps at least W+1 even the two arrival intervals are disjoint on every layer. A single counter has no firing and first safe gap one.

## Checks

Run `python3 -B arrivals.py` and `python3 -B contact.py` here. The first counts the terminal descent directly over 545 pile sizes. The second settles the original joint piles and subtracts the separately translated firing counts at every cell. All 957 arrangements with masses 2 through 130 and gaps through one beyond the first safe gap passed. Both checks run to an empty frontier. The claims concern positive binary carrying with exactly two forward neighbours.

# A switch the home detector can never see

[The original collision rule](../swarm/ring.md) · [The pile experiment](README.md)

Launch a pulse around six sites. At each site it can change direction. Exchange the two transfer settings at site three, directly opposite the launch site. Has the change affected the returning pulse? **A detector that sees only the combined grid at home can never tell.** A detector that keeps the directions apart can see the difference at tick six. The switch even changes when the entire ring first returns to its starting state.

## What one tick does

Every site holds two whole binary grids, R travelling right and L travelling left. Initially R at home is a single origin digit and every other grid is empty. In one tick transfer XR from R into L, and simultaneously YL from L into R. Then move the resulting grids one site in their respective directions around the ring. X and Y advance digits inside a grid. The physical move takes an entire grid to another site. A switched site exchanges X and Y in the two transfers.

Two units in a cell leave none there and send one to each forward neighbour, so 2=X+Y. Negative counts use floor division and a binary remainder. The first tick leaves 1−X going right, X going left. At depth two only the origin digit and its X and Y neighbours are visible. Here 1−X looks like 1+X, since 2X is carried out to X² and XY. All later layers are hidden and cannot send anything back.

At tick six the home detector reads

| Six sites, first two layers | Right | Left | Their settled sum |
|---|---|---|---|
| Ordinary | 1 | 0 | 1 |
| Exchanged at site three | 1+X+Y | X+Y | 1 |

Every reversal costs at least one layer. So through layer one the only right-going path home is the uninterrupted lap. It has six factors 1−X, one of which becomes 1−Y in the altered ring. The two left-going paths home reverse at the start or after three steps. Their first-layer contributions change from X and X to X and Y. When the detector combines directions, both X and Y occur twice and carry out of view.

The first return of **both streams at all sites** at this depth is six ticks versus twelve. After six ticks the ordinary transfer is the identity in this window. The switched transfer agrees with the identity at layer zero, so its discrepancy starts at layer one. Squaring this operator sends the discrepancy to layer two or later by the same doubling argument as in the original ring. Earlier returns between laps are excluded by the travelling origin digit.

## Why more layers cannot help the combined detector

This is a restatement of explorer 02's argument, pending external review. Let T be the grid sum at each site, a=1−X and s equal to +1 at ordinary sites, −1 at switched sites. The right-going output at site j is (1+a sⱼ)Tⱼ−Rⱼ and the left-going one is (1−a sⱼ)Tⱼ−Lⱼ. These equations use 1−Y=−(1−X), a consequence of the carry. At tick t the incoming left grid at j−1 and incoming right grid at j+1 sum to the total that left j at t−1. Eliminate those two streams to get, for t≥1,

    Tⱼ(t+1) = Tⱼ(t−1) + a [sⱼ₋₁ Tⱼ₋₁(t) − sⱼ₊₁ Tⱼ₊₁(t)].

Use the physical difference operator H that sends one pulse to the right and its negative to the left. Compare the ordinary ring of 2h sites with one switch at h. The totals at ticks zero and one agree. Each later difference evolves under the ordinary recurrence, plus fresh terms proportional to H applied to a pulse at h, because that single coefficient has changed sign.

Every contribution from h to home therefore uses some number k of applications of H. The two-tick memory term adds no spatial moves. If h is odd, even k cannot reach home. For odd k reflect the path in the diameter through h and home. Each right move becomes a left move or vice versa. This multiplies the sign by (−1)^k, so the two contributions cancel exactly. The argument works tick by tick, with the entire grids, including carries beyond any fixed cutoff.

Four sites provide a control. The half-lap has even length, so the two shortest routes reinforce. At tick four, open layer two. The sums first differ by the pattern X²+Y² there. Six sites do not show such a difference at any depth.

## Independent finite check

Run `python3 ring_exact.py`. The script evolves the two directions separately by distributing each monomial, keeping exact integer polynomials in the X step after formal elimination of Y via Y=2−X. It never evaluates a step numerically. It checks every tick through three laps for each even size 4–22. All opposite switches appear separately on the first lap. Combining directions detects only the even half-laps in those tests. The finite tests alone cannot establish permanent invisibility.

## A caution about the visible boundary

The cancellation proof above pairs paths before any reduction. A related argument for nonuniform rings uses differences that change sign under reflection. At depth two, a single X at home already equals its own negative because two copies carry to X² and XY, both outside the window. Being equal to one's negative does not force a fixed site to be zero.

For the argument with opposite settings at every reflected pair of distinct sites, keep **both** conditions. The difference changes sign under reflection and vanishes at every fixed site. A right-minus-left pair injected from a fixed site has both properties. Multiplying by the site signs makes this vector symmetric. Taking the difference of its two shifts restores antisymmetry and gives zero at each fixed site because the neighbours there agree. This preserves the extra condition through every step, including the two-tick memory.

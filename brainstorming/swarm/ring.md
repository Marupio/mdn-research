# When does a pulse come home?

[Swarm pilot](README.md) · [Run the two calculations](ring.py)

Imagine three sites around a track. A right-moving pulse normally comes home in three ticks. Add a local collision before every move and give each stream a whole binary MDN for its amplitude. A curious pairing appears. With two layers visible, **three sites and six sites both take six ticks**. Reveal another layer and both take twelve. The equality persists at every finer depth.

## Count the reversals by hand

Each site has a right-going grid R and a left-going grid L. Start with a single 1 in R at site zero. All other grids are empty. Before moving, transfer XR from right to left and YL from left to right, simultaneously using the old grids. Then move both outputs one site in their respective directions, wrapping around.

Here X and Y move digits inside a grid. Either step takes a digit one layer deeper. Neither moves the pulse around the track. Adding two digits at one cell sends one digit to each forward neighbour, so 2=X+Y. Subtraction uses the same rule with floor division, including for negative counts. Nothing enters the forward quadrant from outside.

On the first tick, the right neighbour receives 1−X in R and the left neighbour receives X in L. Look only at the origin digit and the two adjacent digits of each grid. At this depth −X looks like X because 2X=X²+XY is hidden. If the pulse reverses twice, that contribution already has two shifts and disappears from view.

After one lap, the possible left-moving contributions come from paths that reversed once. Each looks like X. If a path spent j ticks going left it landed 2j sites behind the uninterrupted pulse.

| Sites | Landing sites for j from 1 through one lap | What survives in L through layer 1 |
|---|---|---|
| 3 | 1, 2, 0 | X at each site |
| 6 | 4, 2, 0, 4, 2, 0 | nothing, because each pair carries |

The uninterrupted right-going part is (1−X) raised to the number of ticks. After six ticks its first two layers show just 1. On the three-site track the second lap also pairs up the left-going contributions. So both tracks return at tick six. The origin digit moves right one site per tick, ruling out any return between laps.

**Open layer 2 at that instant.** The right-going grid at each of the two other reachable sites now shows XY. Those sites are 1 and 2 on the small track, 2 and 4 on the large one. Neither pulse has fully returned.

## Statement and status

A return means equality of both settled grids at every site on layers 0 through n−1. Carries into layer n and all later terms are hidden. They cannot change earlier layers. The physical boundary is periodic. The digit boundary is forward only. The transfer rule is a chosen mathematical model that conserves the grid sum. There is no assumption of positivity, probability or physical accuracy.

**Proof proposed here, awaiting review.** For m ≥ 3 sites, the first return is

- m ticks at depth 1
- the least common multiple of m and 2, multiplied by 2^(n−2), at depth n ≥ 2.

Hence every odd m ≥ 3 shares a clock with 2m from depth 2 onward. There is no positive return simultaneously at all depths for m ≥ 3. At one site the periods are 1 then 2 forever. At two sites the period is always 2. In both cases streaming commutes with the collision and the collision squares to the identity.

| Sites | 1 layer | 2 | 3 | 4 | 5 | 6 |
|---|---:|---:|---:|---:|---:|---:|
| 3 | 3 | 6 | 12 | 24 | 48 | 96 |
| 4 | 4 | 4 | 8 | 16 | 32 | 64 |
| 5 | 5 | 10 | 20 | 40 | 80 | 160 |
| 6 | 6 | 6 | 12 | 24 | 48 | 96 |
| 10 | 10 | 10 | 20 | 40 | 80 | 160 |

## Why the clock keeps doubling

Write U for one complete tick. Its local collision matrix has rows (1−X, Y) and (X, 1−Y). Write a=1−X. The second diagonal entry is −a since X+Y=2. Every reversal costs at least one layer. A path with no reversals carries a factor a or −a at every tick.

Put h=m/gcd(m,2), so 2h is the first even lap multiple. The landing argument above works for every starting site and both initial directions. At 2h ticks each once-reversed endpoint is reached twice, and the uninterrupted factor a^(2h) agrees with 1 through layer 1. Thus U^(2h)=I+E where all entries of E start at layer 2 or later. For odd m the first lap misses by the unpaired reversals, so 2h is minimal at depth 2.

We need one entry in the initial pulse column of E that really starts on layer 2. Here h ≥ 2.

* **Even h.** Look at L at site −2 modulo m. A single reversal gives j=1 or j=1+h left-going ticks. The signs agree since the number of left-going stays is j−1. The sum is 2X a^(2h−1), beginning with X²+XY. Three or more reversals cannot touch that layer.
* **Odd h.** Look at R at the same site, which differs from home. Two reversals contribute XY times a sign and a power of a. For j consecutive left-going ticks there are 2h−j ways to place that block with a right-going tick after it. The choices j=1 and j=1+h give 3h−2 paths altogether, an odd number. Their leading layer is XY. The uninterrupted path ends at home and four reversals are too late.

Now suppose all entries of the discrepancy start at layer r ≥ 2 or later and this pulse shows a nonzero pattern P on layer r. Doubling the time replaces E by 2E+E². The square starts no earlier than 2r, strictly beyond r+1. Doubling a nonempty pattern moves it to layer r+1 with pattern (X+Y)P modulo two. Its outermost X end survives. So the pulse misses by exactly one deeper layer each time. The first period at a coarser depth divides every finer return time, by division with remainder. The old period fails and twice it works, proving minimality.

The pairing of paths uses ordinary cyclic geometry. The doubled discrepancy uses the two-neighbour carry. For a useful control, replace the two transfers XR and YL by 2R and zero. Now only one reversal is possible from a right-going start. On a three-site ring the two single-reversal paths to each site at six ticks have opposite signs and cancel exactly, while the uninterrupted pulse is back. This altered model returns even at full precision.

## Verification and scope

Run `python3 brainstorming/swarm/ring.py` from the repository root. The direct calculation uses the project's signed sweep with exact local overflow. It checks the conserved sum in the window. A second calculation eliminates Y formally via Y=2−X and compares coefficients of X^i modulo 2^(n−i), as justified in [forward windows](../../research/forward_completion/README.md). Neither step assigns a numerical value to a position. Both searched ticks from the start and matched the formula on 1–12 sites and depths 1–6, including the exceptions. An early code shortcut incorrectly grouped one site with two at every depth. The comparison caught that before the final run.

For comparison, [Konno, Shimizu and Takei](https://arxiv.org/abs/1504.06396) study periods of a two-state Hadamard walk on cycles. The local rule, coefficient system and return test here differ. This is a comparison with a related question only. Priority and independent mathematical review remain open.

The full layer-2 residual after 2h ticks also matched the blind review for all m from 3 through 16. For odd h it is XY in R at every site reachable in an even number of steps except home. For even h it is X²+XY in L at every such site including home. The optional native check tested both local flux equations at 2,170 collisions in these runs. It moves subtractions to the other side so the C++ library only has to settle positive finite inputs. It tests the local arithmetic at depth 3. The independent coefficient calculation also tests motion and first return.

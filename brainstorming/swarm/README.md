# Twelve scouts, two starting grids and one ring

[Try the ring calculation by hand](ring.md) · [Reuse MDN prompt 3](../prompts.md#3-the-swarm)

Could twelve inexpensive independent attempts find a discrete physics experiment that one longer attempt would miss? Give each physical variable a whole binary grid. Ask for one local rule and a prediction that could fail. We tried this on 20 December 2026.

**The independent attempt found the strongest experiment.** On a three-site ring a pulse can reverse once during a lap and leave a trace at any of the three sites. On six sites those traces arrive in pairs and carry out of view. With the first two layers visible, both rings return after six ticks. Reveal another layer and both take twelve. [The argument](ring.md) explains why this persists and where it fails.

**The swarm was cheap but repetitive.** Ten Haiku reports started from a pile at the origin or its carry expansion. Two chose powers of 1+X. None gave a separate physical evolution with whole grids as state variables. The best scout idea was a question about how far a line of digits spreads. It exposed a mistake in the stronger review too.

## What the scouts returned

The initial angles were oscillators, waves, collisions, mixing, circuits, inverse measurement, flux, transport, interference, symmetry, a delayed surprise and a beautiful failure. They were suggestions on the final line of an otherwise identical prompt. Each scout had one independent turn with no tools. I recorded my own ring prediction before opening any report. I had access to project context and chose the question. This pilot compares workflows on one question, with unequal context and time. It cannot establish general model rankings.

| Reports | Main prediction | Outcome |
|---|---|---|
| 01 | Repeated squaring of 1+X produces a Y digit early | Correct. A sharper result is below |
| 02, 03, 05, 06, 07 | An origin pile of 2^k starts on layer k with Pascal parity, or weaker or special cases | Correct but familiar. The claim in 02 that mass grows is false |
| 04, 08, 09 | The pile finishes by layer 2k−1 | All fail at k=4 |
| 10 | An even k leaves only end digits on layer k | Fails at k=6. Its worked example for 16 is also inconsistent |
| 11 | The last layer of (1+X)^N exceeds N for N≥2, possibly growing linearly | First part correct. Linear growth impossible |
| 12 | The 16-counter profile has counts 2, 2, 4, 4, 2, 2 on layers 4 through 9 | Exactly right. This minority report contradicts three others |

All labels refer to main predictions. Incidental guesses and wording were not exhaustively audited. For example, the finite pile calculations conserve the integer count because a pair becomes two counters. A total count for arbitrary infinite signed grids is a different question.

**One instructive failure.** Put 16 counters at the origin. At the end of layer 7 there are twelve settled ones. Layer 8 still receives 1, 2, 1 at (3,5), (4,4), (5,3). The middle pair sends one to each of (4,5) and (5,4) on layer 9. All sixteen are accounted for. Stopping at layer 7 and discarding that boundary would miss the counterexample. [Inagaki, Khovanova and Luo](https://arxiv.org/pdf/2601.09125v2) study this same origin experiment, including Pascal's row in Theorem 5.1 and the final pair in §7.

## What survived review

Fable 5.2 received five anonymised summaries without my ranking or calculations. A seeded random pick among the overlapping first-layer reports supplied 07 as a control. Fable ranked the ring first, then 11, 01, 07 and finally the failed last-layer formula. It independently gave a proof sketch for the ring. Its suggested replacement growth law for 11 fails too. These are arguments for review, with finite checks below. No originality claim.

**First leak from a line.** Square 1+X. The term 2X carries to X²+XY, leaving another pair at X². Its final display is 1+XY+X³+X²Y. The earliest extra digit is XY. After k≥1 squarings, the first extra layer is k+1 and its pattern is XY(X+Y)^(k−1) with coefficient parity taken on that layer. Indeed if the current grid is 1+D and D begins on layer r≥2, the next difference is 2D+D². Doubling advances the leading pattern one layer. The square starts on layer 2r, too late to affect it. This is the same mechanism as the doubling of the ring clock.

**How far can it spread?** Start instead with the raw binomial coefficients of (1+X)^N on the X axis. The axis alone reads as ordinary binary digits of 3^N, since no Y step can return to that row. Its highest bit lies beyond N for N≥2. This is a reading of one row. The whole settled grid has M=2^N occupied cells by conservation. To see why finite positive input settles, go beyond the initial support. At fixed nonzero total mass with no digits kept, every positive count must be even and the number of occupied sites increases by at least one per layer (the union of the occupied indices and their shifts). This cannot continue indefinitely, so mass drops and eventually runs out.

Fable suggested a last layer L of order √M from triangular capacity. A sideways spread bound rules that out. Here is the short argument, adapting [the project's single-pile argument](../carry-operators/frontier/size.md) to the binomial input.

At cell (i,j) write d=i−j for signed sideways displacement and t=i+j for layer. Count every counter, including those still travelling. A pair at (d,t) becomes one each at (d−1,t+1) and (d+1,t+1). Hence the sum of (d−N/2)²−t is invariant. It starts at −MN/4 because the binomial input has mean N/2 and variance N/4 in i. On the final grid the mean squared displacement from N/2 is at most L. At least half the M digits therefore lie within √(2L) of that centre. Each layer has at most 2√(2L)+1 such cells. Consequently

    M/2 ≤ (L+1)(2√(2L)+1).

Thus L grows at least as fast as a positive constant times M^(2/3), ruling out both proposed growth laws. A matching upper bound for this family of extended inputs was not established here.

## Cost and reproduction

| Stage | CLI list-price equivalent in USD | Scope |
|---|---:|---|
| Haiku 5.5 | 0.0362091 | 12 responses, at most three concurrent |
| Fable 5.2 | 0.531176 | One blind review |
| Claude total | 0.5673851 | Excludes Codex, local computation and human time |

These are reported token costs on the signed-in Claude Code account. Actual billing and a combined cost for all models were not measured. Fable alone cost 14.7 times the batch. Verification used one shared sweep for the scout claims and two separate calculations plus a native check for the ring. A larger swarm looks premature. Next time give distinct equations or initial conditions, then test diversity after two reports.

From the repository root, with Python 3 and assertions enabled, run

~~~sh
python3 brainstorming/swarm/check.py
python3 brainstorming/swarm/ring.py
~~~

The first checks origin powers through 1024, 1,024 valuation windows, full line powers 2–10, and the first extra layer after 1–12 squarings. It checks outgoing boundaries before treating a display as complete. The second verifies first returns and the blind review's layer-2 predictions. To add the native comparisons with the existing local library build, run

~~~sh
mkdir -p build/swarm
c++ -std=c++17 -O2 -Ilibrary/include brainstorming/swarm/native.cpp \
  -Lbuild/qt-foundations/lib -Wl,-rpath,"$PWD/build/qt-foundations/lib" \
  -lmdn -o build/swarm/native
python3 brainstorming/swarm/ring.py build/swarm/native
# Build the circle probe as linked below if needed.
python3 brainstorming/swarm/check.py build/binary-circle/native
~~~

[Native circle probe build](../../research/binary_circle/README.md#reproduce). The probe matched six complete finite squares. The local run archive contains the exact prompts, reports, review, model usage and logs. No model calls are needed to rerun the mathematics.

# Designing a carry by deciding what it must preserve

[**Try moving eight counters**](frontier/one-row.html) · [Latest results in two minutes](frontier/README.md) · [What it predicts for 12 in three dimensions](frontier/planes.md)

**[Read the one-minute version](start.md)** · [The new four-counter rule](four.md) · [Why the jump is 45](pairs.md)

Put four counters at the origin of a binary MDN. A pair goes one step right and one step up, one counter each. Carry twice at the origin, then once at each neighbour. Pause there.

| Layer | Counts from the X end to the Y end |
|---|---|
| 0 | 4 |
| 1 | 2, 2 |
| 2 | 1, 2, 1 |

These are successive snapshots of the **same whole grid**. The last 2 is still waiting to carry. Replacing four by that last row in one operation is exact. Now imagine a designer choosing the last row. **What would make one distribution better than another?**

In a steady heat stencil, moving left then right brings you home. Here it lands you at XY. But a right step and an up step really do go in opposite directions *along* the next diagonal. Both also advance one layer. We can use that extra motion.

## A measurement to try by hand

Label each cell by how far it is towards the X end, in signed steps from the middle. On layer 2 the labels are +2, 0, −2. The four counters have mean squared displacement

$$\frac{1\cdot 4+2\cdot 0+1\cdot 4}{4}=2.$$

On layer 1 it was 1. From here on write $d=i-j$ for the label of cell $(i,j)$ and $n=i+j$ for its layer. Each binary carry preserves the sum of **$d^2-n$ per counter**, because the two children have labels $d+1,d-1$ on layer $n+1$. A mixed grid can have counters on many different layers. Include the counts still waiting at the boundary.

This suggests a design target from transient heat flow. Choose units in which a heat pulse spreads with mean square $n$. Its mean **fourth** power is $3n^2$. On layer 2 our pulse gives $(16+16)/4=8$, short of 12. Even changing the weights cannot help there. Every available label satisfies $d^4=4d^2$.

The choice of a heat pulse is ours. These are measurements of positions and counts on a finite grid. Neither axis has been assigned a numerical value. Nothing says an MDN must behave like heat.

## A carry that passes both tests

Keep the same 64 counters that would carry through six binary layers. Keep the same seven destinations. Change five counts.

| Displacement | +6 | +4 | +2 | 0 | −2 | −4 | −6 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Six ordinary layers | 1 | 6 | 15 | 20 | 15 | 6 | 1 |
| New carry | 1 | 8 | 7 | 32 | 7 | 8 | 1 |
| Change | 0 | +2 | −8 | +12 | −8 | +2 | 0 |

On each side the change in squared displacement is $2(16)-8(4)=0$. The change in fourth powers on both sides together is $2[2(256)-8(16)]=768$. Divide by 64 and the old 96 becomes **108**, exactly $3(6^2)$.

The correction is twice the familiar five-point fourth difference, **across a single layer**. That is where a numerical stencil earned its place in the carry. With the new rule, every group of 64 at any cell is replaced by the second row translated to that cell. Digits are 0 to 63. Smaller inputs can remain at their original positions.

This gives an exact law for *every* finite carrying calculation. Add up

$$d^4-6nd^2+3n^2$$

over the counters, with multiplicities and signs, including the full unswept remainder. **The new carry preserves that sum. Each ordinary binary pair carried reduces it by four.** Even a partially finished sweep obeys the law. [Derivation and interpretation](design.md).

## The price in actual digits

Could that new row just be another way of writing 64? Read both rows with the **original binary** rule. Even entries send pairs onward, odd entries leave a 1. On layer 6 both have the same parity. On layer 7 the incoming counts are sums of neighbouring quotients from layer 6.

| Row put into the binary reader | Bits on layer 6 | Bits on layer 7 |
|---|---|---|
| Ordinary | 1010101 | 01011010 |
| New | 1010101 | 00111100 |

The layers start at zero. Read left to right from the X end. The table shows windows, with the outgoing boundary retained separately. **Layer 7 is the latest a difference can first appear** among symmetric integer rows with these heat targets at this jump. So the new carry is genuinely different under the same names for cells. It does as well as possible at keeping early binary digits.

## Where this led

* [The design calculation](design.md) gives the minimum jumps **6, 45, 315, 1,575** for matching through the fourth, sixth, eighth and tenth heat moments. These minima depend on using exactly $2^k$ counters for a jump of $k$ layers. The 45-layer example hides its first binary difference until layer 82, again optimal. There is a construction for every fixed finite order given enough layers.
* [What counts as the same arithmetic?](arithmetic.md) returns to the four counters. The squared rule is exact on a particular coarse grid. On the full grid it allows two nonzero grids whose product vanishes. The note also tests the proposed 30-rule, including its permanent negative tail, and gives criteria for finite windows and termination.
* [Checks and closest comparisons](checks.md) include exact code, native C++ comparisons, neighbouring literature and limitations.

**Status.** Local proof arguments for review, with explicit finite certificates and independent checks. No claim of priority. This notebook treats nonnegative positions with signed integer counts. Its limits concern forward windows. The heat comparison is a chosen test of the redistribution and implies no continuum limit for normalized MDN digits.

# Why 45? Why 315?

[Short version](start.md) · [Four counters on different layers](four.md) · [Proof](law.md)

Imagine you are choosing a new MDN carry. It must send **all** the counters to the same diagonal. If you jump six layers you use the 64 counters it takes to split six times. If you jump seven you use 128, and so on. Where on that diagonal should they go?

Some jumps are impossible before we even start choosing the counts. Here is a pencil-and-paper test for which jumps are possible.

## Try it for three heat measurements

We want the average squared distance, fourth power and sixth power to agree with a spreading heat pulse. Each successive measurement puts more emphasis on the outside. The biggest power is **six**.

1. Write down pairs of positive odd numbers that add to **six or less**. Repetition is fine.
2. Multiply each pair.
3. Find the smallest positive number divisible by every product.

| Pair | Product |
|---|---:|
| 1 + 1 | 1 |
| 1 + 3 | 3 |
| 1 + 5 | 5 |
| 3 + 3 | 9 |

It's **45**. With these rules 45 layers will work. So will 90 and 135. Every jump in between is impossible.

Now add the eighth-power measurement. Keep the old list and add $1+7$ and $3+5$. The new products are 7 and 15. The 15 already divides 45. The 7 is new. That gives **45 × 7 = 315**.

The numbers in the pairs are a divisibility test. They are neither destination coordinates nor counter counts.

## The answer can stay put

| Highest power we want to match | Smallest jump | New products at this step |
|---|---:|---|
| 2 | 1 | 1 |
| 4 | 6 | 3 |
| 6 | 45 | 5, 9 |
| 8 | 315 | 7, 15 |
| 10 | 1,575 | 9, 21, 25 |
| 12 | 51,975 | 11, 27, 35 |
| 14 | 4,729,725 | 13, 33, 45, 49 |
| 16 | 4,729,725 | 15, 39, 55, 63 |

The last line surprised me. All four new products already divide the previous answer. A designer can satisfy one more test **without jumping any farther**. The counts may still have to change.

There is one exception to the recipe. For power four it gives 3. On layer 3 the only distances are 1 and 3. Meeting the width target forces a quarter of the counters to distance 3, and the rest to 1. Their mean fourth power is then 21, short of 27. So skip 3 and start at 6. All later multiples of 3 work.

## Where the restriction comes from

Take any whole sideways distance. Its fourth power minus its square is always divisible by three. Try distances 1, 2, 3 and 4. The differences are 0, 12, 72 and 240. This happens because the distance or one of its immediate neighbours is a multiple of three.

Whatever counts we choose, adding those differences over the row therefore gives a multiple of three. The heat target on layer $k$ asks for $3k^2-k$ per counter. The packet contains $2^k$ counters, which can supply no factor of three. **The jump itself has to supply it.**

The full recipe tracks every such obstruction at once. The harder direction is showing that once the jump supplies all the required factors, the counts can actually be made positive.

**Status.** I have a [proof argument for all even powers](law.md) and [independent finite checks](followup.md). It needs review. The large rows in the table are predictions of the proof. I did not build millions of layers. In practice, allowing different landing layers or changing the packet size gives much smaller [working examples](four.md).

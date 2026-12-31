# Can we invent a carry?

[**Try moving eight counters**](frontier/one-row.html) · [Latest results in two minutes](frontier/README.md) · [What it predicts for 12 in three dimensions](frontier/planes.md)

**Yes. We can choose where a carry sends its counters by deciding what we want it to preserve.** Heat flow gives us one useful wish list. Whole counters put limits on what we can ask for.

### The old rule in one picture

One grid is one MDN. Put four counters at its origin. Every pair splits, sending one counter right and one up. Here are three snapshots. Each line shows the occupied diagonal at that stage.

~~~text
               4           start
             2   2         after one round
           1   2   1       after two rounds, before the middle pair moves
~~~

Going right then up takes you to the same cell as going up then right. That's why the middle gets two.

We can use that last line as a shortcut for four. If we **replace** the pair rule with the shortcut, what happens to two? They stay put. We've changed the arithmetic. [When the shortcut is exact on a coarser grid](arithmetic.md).

### What has heat got to do with it?

Imagine a spot of heat spreading along a wire. We can ask how wide it gets, then ask a second question that gives extra weight to heat far from the middle.

Read each MDN diagonal as one snapshot. Right and up both advance to the next diagonal, but they take opposite steps away from its middle. This gives us a way to ask the same two questions about counters.

On diagonal four, here is what we would need to match both heat measurements.

| | Far left | Left | Middle | Right | Far right |
|---|---:|---:|---:|---:|---:|
| Ordinary split of 16 | 1 | 4 | 6 | 4 | 1 |
| Heat proportions for 16 | 1⅓ | 2⅔ | 8 | 2⅔ | 1⅓ |
| Same proportions for 12 | 1 | 2 | 6 | 2 | 1 |

**The middle line explains the problem.** We cannot send a third of a counter. Changing how many counters start the carry can fix that.

### The surprise

We can also let counters land on **different diagonals**. Then just four counters suffice, the fewest possible for these tests. Put one here, two there and one farther out.

| Diagonal | Where they land |
|---:|---|
| 12 | One in the middle |
| 16 | One six steps to each side of the middle |
| 28 | One in the middle |

The price is distance. When I started with 1,024 counters, the last occupied diagonal was 420. No counters were discarded.

These are choices for designing different MDNs. The heat tests tell us which features of a spreading pulse a move preserves. They don't make a grid of digits a temperature field.

**That's the short version.** [Check the four counters by hand](four.md) · [Predict the allowed jumps with odd numbers](pairs.md) · [See the original six-layer carry](README.md)

# How many mixed digits does decimal need?

[Start with the binary obstruction](phases/README.md) · [Complete-display checker](alphabets.py)

Take a cell with 3 real units and 7 imaginary units in decimal. A carry changes each count at that cell by a multiple of ten if nothing arrives from earlier positions. At the origin the two residues are therefore compulsory. We can write the digit as 3−3i and send one i to each neighbour. Appending an i only to selected scalar digits cannot supply all the necessary residue pairs.

**Finite forward grids with two positional axes, radix b ≥ 3.** Keep the pure real and pure imaginary digits with magnitudes 1 through b−1 and both signs, as well as zero. Here magnitude means the absolute value of one integer coefficient. Each cell has one symbol. Exactly (b−1)² additional mixed symbols are necessary and sufficient to display every finite input with two integer channels. In decimal this is 81. These are counts of symbols, not bits of storage. If a cell has two independent integer slots, it already supports mixed symbols.

Necessity follows by trying all origin residues with both components nonzero. For sufficiency use the representative of each residue in the interval from −floor(b/2) to floor((b−1)/2). Use both representatives together as the symbol. At each cell send the difference divided by b in each component to both forward neighbours. The representative choice is fixed even at a tie.

To prove the tail ends, take a layer of outgoing carries after the last input. Let M be the maximum absolute value of a component. Any new outgoing component has absolute value at most

    floor((2M + floor(b/2)) / b).

For M ≥ 2 this is strictly smaller than M for every b ≥ 3. When M=1, an output of size one requires two nonzero parents in that component, since ±1 already has its own representative. The interval of possible nonzero positions shrinks until empty. Retaining the entire boundary at each step therefore gives exact finite equality.

## Binary has an extra constraint

Here an odd component has two minimal representatives. Choosing just one mixed symbol for the odd-odd class can force a never-ending edge. The [two-corner construction](phases/README.md) resolves this. Its proof also suggests a sharp result for more channels, found independently by the reviewer.

Keep two positional axes. At each cell record k signed integer counts, each using the same binary carry independently. These channels need no multiplication law. The **minimum total alphabet including zero is 2^(k+1)−1** for k ≥ 1. This is 3, 7, 15 for one, two and three channels.

* A nonempty pattern of odd coordinates needs at least two symbols. If its only symbol is v, input −v forces output v and outgoing carry −v. The forced step repeats forever on the single-parent edge. There are 2^k−1 nonempty patterns, and an empty cell contributes zero.
* For each nonempty subset use a vector of ones there and zeros elsewhere, and its negative. At each cell choose the subset of odd incoming counts, with sign matching the first odd coordinate. The first channel always rounds its carry toward zero. After the final input the maximum argument in the binary construction clears it in finitely many layers. The second channel then has permanent priority, and so on.

This counts representation of arbitrary signed forward grids. It does not assert uniqueness, minimum digit weight, or closure of an alphabet under rotation without recarrying. The two-channel case was tested directly. The general k argument is a proposed proof.

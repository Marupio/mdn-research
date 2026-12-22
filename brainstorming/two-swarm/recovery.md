# Reading a source back from the walls

[Start with the sixth reading](README.md) · [Run the decoder](recover.py)

Suppose we are handed the complete face and slope grids of a finite signed integer field. Someone promises the source has a display of at most two positive piles. Can we find them without choosing how far out to search?

**Yes, conditional on the uniqueness proof.** Here is a finite decoder. It works on the corner readings alone, obtained from the ends of field rows as in the [instrument calculation](README.md#what-the-instrument-knows). The layer in this calculation is a polynomial degree after one reverse-carry elimination. It is different from the settled digit layer in the interactive cutoff experiment.

## A pile in isolation

Take the second source from the walkthrough, $12X^2Z+12Y^2Z$. At the corner shared by the Y and Z faces, count Y and Z steps. The piles arrive at orders 1 and 3. This leaves the first two rows to the first pile alone. The grid calculation is

$$12(2-Y-Z)^2Z = 48Z-48YZ-48Z^2+12(Y+Z)^2Z.$$

Weight each coefficient by the two factorials and the arrow for its Y exponent. Call the first two arrows 1 and t. The first row reads 48. The second reads $-96-48t$. These two readings are obtainable from the walls.

Now forget which source we started with. Divide the second reading by the first and multiply by −2. Here we get $4+2t$. For a single pile at $(i,j,k)$ arriving at order $m=j+k$, the general answer from expanding $(2-Y-Z)^i$ is

$$i(k+1)+i(j+1)t.$$

The two coefficients sum to $i(m+2)$. Here $6/3=2$ gives i. Dividing the two coefficients by 2 and subtracting one gives k=1 and j=0. Finally $48/(2^2\,0!\,1!)=12$ copies. These divisions concern arrow coordinates, never grid shifts.

Subtract this proposed pile's contribution from all three corner records. A single remaining pile has first orders $(j+k,k+i,i+j)$, here $(3,1,2)$. Half their sum is the total degree 3. Subtract each order from 3 to recover $(0,2,1)$. Its leading reading fixes its count. Check the complete predicted records.

## Why a finite list suffices

Try the isolation hypothesis at each nonempty corner. A wrong guess can be discarded after comparing **all** readings. When i=0 the second row is empty. Try the $m+1$ splits of m into j and k and retain only positive integral counts with the required first arrow. A single source cell is included in these trials. An entirely empty observation has the empty answer.

If the two arrival orders differ by at least two at any corner, one of those trials is correct. Otherwise at every corner they differ by at most one. A tie cannot cancel here. With one order tied, the other two orders change by at most one each, so j changes by at most one. Positive arrows at most one slot apart cannot cancel. Thus at each corner both orders belong to the observed first order and the next one.

There are only eight triples formed by those choices. At most four have even sum. Remove invalid addresses, try the at most six distinct pairs and solve a two-column linear system for their counts. Two single-cell columns cannot be proportional because their first orders already determine their addresses. This second branch covers source A in the walkthrough. Its two triples of orders are (1,1,2) and (2,2,2).

## Why comparing corner readings is sufficient

This step is needed because the [uniqueness proof](uniqueness/README.md) also uses linear moments. Work over rationals for the difference source. At the Y,Z corner, consider source order d and field order d+2 after eliminating X. For d at least one, the two arrow coordinates impose two independent conditions, since slots zero and one carry independent arrows. Thus the zero-reading space has dimension d−1. Exactly d−1 field monomials of order d+2 contain both Y² and Z². Their sources all give zero arrows. The map is injective because a nonzero field divisible by Y² has a lowest Y power, and its pure Y derivative produces a lowest power no other term can cancel. Hence these sources fill the zero-reading space. At d=0 the only zero reading is the zero source.

Sum the resulting finite field pieces. Do this for all three corners. The three fields have the same source. Any two share a squared face factor, so their difference is harmonic with that squared factor and hence zero by the same lowest-power argument. The common field therefore has all three squared factors. This gives exactly an invisible difference. If needed, construct a rational field for either source by the [integration argument](search/README.md) and clear common denominators. The two-cell proof then applies. This argument and the decoder were developed after the scout review and await separate review.

## Checks and limits

Run `python3 -B brainstorming/two-swarm/recover.py`. The function `measured(field)` makes synthetic face and slope readings first. Only the endpoint information reconstructed from them enters the corner records. The function `recover(obs)` takes the nonzero integer coordinates keyed by (corner, order, arrow coordinate). Use complete records from the promised model. This prototype does not validate arbitrary input, handle noise or guarantee efficient arithmetic for large exponents.

Both walkthrough fields round-tripped. The old three-address field returned its one-address equivalent, as expected under the promise. The 1,599 additional tests work directly on source records. These cover empty input, every single and pair of positions through degree 5 at fixed counts, a completely silent corner and one pair reaching degree 25. They do not test integer-field attainability of each synthetic list. The argument above, rather than a bound inferred from those tests, is what permits arbitrary layers.

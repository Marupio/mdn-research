# Can a carry make two MDNs interact nonlinearly?

**Yes, if a cell can use one bit from each input layer.** We can keep ordinary MDN equality, swap the two inputs, regroup three inputs, and still get an operation that cannot be turned into ordinary addition by renaming the grids. The price in this example is communication along a layer and the creation of an extra pair. A stricter one-cell proposal fails a three-input test.

This is a proposed arithmetic experiment. It changes the law for combining two grids. The usual pair carry continues to tell us when two displays represent the same grid. There is no claim of physical accuracy, better numerical performance or priority.

## Start with two marks

Take two binary MDNs in the forward quadrant. A has a single mark at X², two steps right. B has a single mark at Y², two steps up. Both marks are on **layer two**, where the step counts add to two. The complete layer has three positions, in order X², XY, Y².

| Display | X² | XY | Y² |
|---|---:|---:|---:|
| Input A | 1 | 0 | 0 |
| Input B | 0 | 0 | 1 |
| Ordinary sum | 1 | 0 | 1 |
| Our combined pile before settling | 1 | 2 | 1 |
| After settling this layer | 1 | 0 | 1 |

Why the 2 in the middle? Here is the whole rule we chose.

1. Add the inputs as usual.
2. On every **even** layer, ask separately whether each input has an odd count on that layer. If both do, put an extra pair at the middle position. Inspect the original inputs once.
3. Carry as usual. A pair goes one step right and one step up, one copy each.

Even layers have a unique middle position fixed by swapping the axes. That explains our choice. The middle pair disappears from layer two, sending marks to X²Y and XY². The two results first differ **one layer later**.

$$
 X^2\star Y^2 = X^2 + Y^2 + X^2Y + XY^2.
$$

Put the very same two marks in A and leave B empty. There is no extra pair. Thus the ordinary sum alone has forgotten something the interaction uses. The two inputs have to remain distinguishable until we read their bits. The extra units are deliberately supplied by the rule. It does not conserve the total count of positive copies.

## The useful accident of the ordinary carry

Try replacing two copies at X by one at X² and one at XY. Layer one loses two units. Layer two gains two. **Neither layer changes between odd and even.** This holds for every forward or reverse carry, including signed counts.

So the trigger is a property of the whole number. It can even be read before settling. It is also the only nontrivial bit obtained by choosing a fixed subset of one layer, counting those sites modulo two and requiring invariance under all carries. A pair from the preceding layer toggles two adjacent positions. Select just one of those two and the reading changes. Each adjacent pair must therefore have equal selection bits, all the way across. This small obstruction explains why the whole layer entered the experiment. It does not rule out arbitrary local nonlinear rules.

The same principle explains grouping. Suppose three inputs have layer bits 1, 1, 0. Combine the first two and the extra pair fires now. Combine the last two instead and it fires later. It fires exactly once either way. The extra pair can never itself change a trigger bit. In general, if k inputs have an odd count on that layer, every grouping makes exactly floor(k/2) extra pairs there.

## Proof and limits

Use finite signed grids with nonnegative exponents modulo X+Y=2. A layer n has positions $(i,n-i)$. In the separate [window model](../../research/forward_completion/README.md) incoming carries are zero, a depth h window keeps layers below h, and the full unsettled remainder is saved separately. Equality of infinite displays means agreement in every compatible window. No shift receives a scalar value.

Let $p_m(A)$ count layer $2m$ of A modulo two, and write $T_m=X^mY^m$. Define

$$
 A\star B=A+B+2\sum_{m\ge0}p_m(A)p_m(B)T_m.
$$

The preceding carry argument makes every bit well defined and additive modulo two. Every window needs only finitely many summands. The bit of the result is the exclusive-or of the two bits. Hence each combination reduces the number of odd inputs at that layer by two exactly when it produces a packet. This proves the grouping formula, associativity and commutativity. Zero is the identity. The inverse is $-A-2\sum_m p_m(A)T_m$ because it has the same bits as A. These statements hold on finite signed grids, each window and the compatible tower.

**A test for genuine change.** Take A to be one negative copy at XY. Its layer count is odd. Two copies give

$$
 (-XY)\star(-XY)=-2XY+2XY=0.
$$

In ordinary addition no nonzero forward grid cancels against itself in the full tower. Its first occupied layer, doubled, sends a 1 to the outside end of the next layer that cannot be cancelled by another parent. Finite signed equality embeds into the tower by the [window theorem](../../research/forward_completion/README.md). Thus even a completely arbitrary bijective recoding cannot turn this law into ordinary addition. The finite cutoff alone would be a bad test since any last-layer digit doubles out of view.

In fact all the grids that cancel with themselves are precisely **negative sums of distinct diagonal marks**. The equation for two identical inputs gives $2(A+\sum_m p_m(A)T_m)=0$ in ordinary addition. Cancel the 2 using the previous paragraph. Conversely each such negative sum has exactly the required bits. Allow arbitrary subsets for the compatible tower and finite subsets for finite signed entries.

**How much nonlinearity did we buy?** There is also an exact decomposition. Record the string of layer bits and the grid $R(A)=A+\sum_m p_m(A)T_m$. R has even parity on every even layer. Under the interaction the strings combine by exclusive-or and the R grids add ordinarily. The inverse subtracts the recorded diagonal marks from R. So the new structure separates into binary switches and a linear remainder. It does not by itself reproduce nonlinear transport, mixing or a nonlinear PDE. A shift need not commute with the interaction, since moving both inputs one step interchanges even and odd layers.

## What the other experiments teach us

* [Local collisions](interaction/README.md) asked for an extra diagonal mark wherever two occupied input digits coincide. It is symmetric, yet grouping 1, 1, X two ways changes a digit on layer three. The scout gives a criterion for any fixed choice of nonnegative forward packets, and tests all 128 laws in a six-site family.
* [Directional packets](packets/README.md) asked whether two units arriving from the same direction can behave differently from a mixed pair. With exact conservation, binary retention, axis symmetry and irrevocable immediate emission, order independence forces the ordinary split. A waiting cell can behave differently. It needs extra state, and identical unlabelled grids can then mean different inputs.
* [Whole-grid multiplication](review/README.md) studies $A+B+gAB$. This is the classical [multiplicative formal group construction](https://www.sas.rochester.edu/mth/sites/doug-ravenel/Talks/ECHT1.pdf#page=71) with a coefficient. The MDN question was whether moving one term to a distant diagonal can remove all nonzero self-cancellations. For $g=2+(XY)^m$ it does, and **no observation below layer 2m can reveal that change** compared with $g=2$. The reviewer also found a recoding into ordinary addition when the recoding may move information between windows.

[Initial prediction](prediction.md) · Two explorers and a separate mathematical reviewer, then the layer rule and its checks. Internal proofs only. The layer construction came after the scouts' assignments and has not had an independent proof review. The integer checks below took seconds locally, with no per-agent billing data available. A next question is whether a translation-invariant bonus rule inspecting a bounded neighbourhood of each settled digit can preserve axis symmetry and grouping, with nonempty positive forward packets, an identity at zero, no persistent hidden state and one inspection before carrying. The one-site test excludes that special case.

## Reproduce

Use Python 3 with assertions enabled, from the repository root.

~~~sh
dir=brainstorming/nonlinear-swarm
python3 -B "$dir/check.py"
python3 -B "$dir/interaction/check.py"
python3 -B "$dir/packets/check.py"
python3 -B "$dir/review/check.py"
~~~

The [main check](check.py) compares both groupings on all 262,144 triples of binary inputs through layer two, including every outgoing raw term. It checks inverses and full carry residuals on all 1,024 inputs through layer three. At this cutoff 64 self-cancel, including last-layer effects. The other scripts reproduce the individual scout tests. With the existing local library build the following also checks five ordinary settlements against the two-dimensional C++ engine. Packet selection stays in Python.

~~~sh
mkdir -p build/nonlinear-swarm
c++ -std=c++17 -O2 -Ilibrary/include brainstorming/carry-operators/native.cpp \
  -Lbuild/qt-foundations/lib -Wl,-rpath,"$PWD/build/qt-foundations/lib" \
  -lmdn -o build/nonlinear-swarm/native
python3 -B brainstorming/nonlinear-swarm/check.py build/nonlinear-swarm/native
python3 -B brainstorming/nonlinear-swarm/interaction/check.py build/nonlinear-swarm/native
~~~

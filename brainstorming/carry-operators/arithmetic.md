# When does a bigger carry keep the arithmetic?

[Start with four counters](README.md) · [Heat design](design.md) · [Checks](checks.md)

Four counters make the row 1,2,1. Suppose this is now the **only** carry. Put just two counters at the origin. Under the binary rule the origin clears. Under the new rule both stay. This is a disagreement on the very first digit. Yet the big carry has an exact use as a coarse rule. The key is specifying **which positions can hold data** and **which reader compares them**.

These are proof arguments for review. All sites have nonnegative integer coordinates. We keep multiplication by adding the coordinates of each pair of cells and multiplying their counts, then collecting like positions. A shift X increments the first coordinate, Y the second. No scalar interpretation of either shift is needed.

## A family of forward rules

Choose an integer base $b\ge2$ and a finite signed stencil $P$ of shifts other than the origin. A move replaces $b$ copies of any cell by that translate of $P$. All shifts have nonnegative coordinates and strictly positive total degree. Further axes work the same way. This is a sufficient design class, with translation invariance making multiplication compatible with carrying. Arbitrary site-dependent weights need a separate multiplication check.

* **Finite equality.** Two signed finite entries are equal when their difference is a finite integer combination of translated moves. In polynomial notation the difference is $(b-P)Q$ for some finite signed grid $Q$. Allow inverse moves here. This does not require an everywhere nonnegative execution.
* **Windows.** At depth $N$ clear layers $0,\ldots,N-1$ in increasing order. Split the count at each cell into $bq+a$, $0\le a<b$, and send $qP$ forward. Save the settled digits, the complete residual including untouched inputs, and, if desired, each $q$. A depth-$N$ observation compares the settled digits only. It is equality modulo the moves and all terms on layers $\ge N$. At the earliest nonzero layer of a difference of move multiples the counts are multiples of $b$. Two legal digit arrays cannot first differ there. This proves uniqueness within a window. Later work cannot alter an earlier digit.
* **Limits.** Infinite forward displays are compatible observations at all depths. Addition and convolution respect each cutoff. A discrepancy confined to layers $\ge N$ stays there under addition of the same grid or multiplication by any forward grid. This is positional stability. It gives no bound on the sizes of the carried counts or the time until all carries stop.
* **Conservation.** The total signed count of a finite grid including its residual is invariant precisely when outgoing weights sum to $b$. The first displacement sum is then invariant precisely when the weighted displacement sum of the stencil is zero. For example $3=2X+Y$ conserves count and produces drift $1/3$ per layer per counter. Subtract $n/3$ from the displacement label to restore a linear invariant. For symmetric mixed layers, $d^2-cn$ is conserved exactly when $\sum wD^2=c\sum wL$, where each destination advances $L$ layers and moves $D$ along the diagonal. This follows by expanding the translated square. The same polynomial test works for any choice of directions or labels.

**Do windows distinguish finite entries for the heat designs?** Yes. For a single jump $k$ with an extreme coefficient 1, input layers in different residue classes modulo $k$ never interact in a sweep. Within each class clear through the last input row. At most one residual row remains there. If it is nonzero, divide out the largest common power $b^v$ of its counts. After $v$ further moves of whole rows the divided pattern has been multiplied by $P^v$ and is nonzero modulo $b$. Its extreme nonzero term survives against the extreme coefficient 1, even for composite $b$. Thus an entry invisible at every depth has a finite certificate of equality to zero. The heat designs with unit endpoints pass this test.

**Termination for the positive single-layer designs.** Suppose all weights are nonnegative, sum to $b$ and land on one layer $k>0$, with at least two distinct destinations. Any finite nonnegative input settles after finitely many moves. Separate layer residues modulo $k$ and pass the last input in each. Active mass can only decrease and each nonzero settled digit costs at least one counter. If movement persisted forever, eventually the same positive mass would pass through each successive layer with all digits zero. At its most X-ward occupied cell, the outgoing extreme child gets the old extreme count times $w_{\max}/b$, where $w_{\max}$ is the weight at the most X-ward shift. No other parent can reach that extreme. This positive integer would decrease strictly forever. The contradiction proves termination. With a single destination $bX$ a packet can instead travel forever. This argument extends the familiar binary leading-edge argument. It does not apply to arbitrary signed inputs.

## Four different comparisons

### 1. Use a bigger move inside the old arithmetic

Write $S=X+Y$. Then $4-S^2=(2-S)(2+S)$. Two pair moves at the origin and one at each child enact the big move. Adding that shortcut while keeping the binary relation leaves finite equality unchanged. If intermediate sites already hold counts, the move still preserves the class, though a particular sequence of legal normalizations may differ.

### 2. Replace the old rule everywhere

With only $4=S^2$, the product of $2-S$ and $2+S$ vanishes. Both factors have origin digit 2, hence both survive every nonempty window. This is a failure of cancellation in the new system. In the original finite binary arithmetic, eliminating Y by $Y=2-X$ leaves the integer polynomial ring in X, in which nonzero products cannot vanish. The same cancellation holds for full binary displays by the leading-bit product argument. Thus even an abstract change of names cannot identify these two full systems. The new rule imposes fewer equalities and loses the implication from the product to a vanishing factor.

### 3. Coarsen the set of input positions

For a block length $m$, allow only layers $0,m,2m,\ldots$ and carry $2^m=S^m$ there. Keep every cell on those diagonals. For $m=2$ the next positions are $X^2,XY,Y^2$ and $(XY)^2=X^2Y^2$ since they are positions on the same grid. Three free new axes would give a different object.

**Claim.** On these entries, finite coarse equality is exactly finite binary equality. Conversion to the binary grid preserves addition and multiplication. The image is generally a proper part of the fine arithmetic.

**Finite proof.** Each coarse move follows from binary moves. Conversely sweep a signed coarse difference from layer zero using the coarse rule. Every nonzero coarse digit has a lowest set bit $r<m$. If the earliest occupied coarse layer is $a$, pick the smallest such $r$ there. The first binary difference appears on layer $a+r$, since the divided row is nonzero modulo two and multiplication by $S^r$ cannot kill its extreme bit. Later coarse layers cannot interfere.

For finite equality we still need a finite certificate. Sweep to the last possible input layer included. If the binary class is zero, all settled coarse digits must be zero by the previous paragraph. The only possible remainder is a single homogeneous row $R$ on the next coarse layer. No nonzero such row is zero in binary arithmetic, by the same lowest-bit argument without the restriction $r<m$. Thus the remainder vanishes. This proves the finite claim without identifying window agreement with finite equality by assumption.

**Exact cutoff.** At binary depth $N=qm+r$, $0\le r<m$, read all coarse layers below $qm$ and the low $r$ bits of each digit on layer $qm$. This determines, and is determined by, the fine window in the image, by the same first-difference proof. Prolong by placing the raw coarse counts at the corresponding positions and binary sweeping. To reverse, recover one bit plane at a time. Subtract previously recovered counts in binary arithmetic. On layer $a+s$ the next bit row must multiply by $S^s$ modulo two to give the residual bits. Solve from the X end since the extreme coefficient is 1. Check all remaining cells at the other end. A mismatch certifies that the window is outside the image. Retain the original boundary separately.

For $m=2$, a coarse origin digit 2 gives the fine row 1,1 on layer 1. A lone X gives 1,0 and fails. Its double $2X=X^2+XY$ fits. In fact multiplying any fine entry by $2^{m-1}$ suffices to enter the coarse image. For a term on layer $j$, trade $s=(-j\bmod m)$ factors of two for $S^s$. The bound is sharp for X by the bit-plane test, or the coefficient criterion below. There is **no additive restriction back to the coarse arithmetic that fixes its image** for $m>1$. If it existed, applying it to $2^{m-1}X$ and cancelling that integer in the binary grid would put X itself in the image.

**Independent coefficient test.** Rewrite a finite grid using $Y=2-X$. In the resulting polynomial the coefficient of $X^j$ must be divisible by $2^{(-j\bmod m)}$ to belong to the coarse image. Indeed each coarse monomial of degree $a\ge j$ contributes a multiple of $2^{a-j}$. Conversely $2^sX^j=S^sX^j$ has permitted degree for $s=(-j\bmod m)$. In a depth-$N$ window coefficient $j<N$ is observed modulo $2^{N-j}$, so cap the required exponent at $N-j$. This follows from the [forward window calculation](../../research/forward_completion/README.md). Passing every finite test gives a compatible coarse display by uniqueness. No scalar is assigned to a step.

### 4. Change finite equality while preserving every forward window

Multiply $2-S$ by $1+X$. The resulting rule is $2=Y-X+X^2+XY$. It has the same binary windows because $1-X+X^2-\cdots+(-X)^{N-1}$ inverts $1+X$ up to depth $N$. It has different finite equality. If the old move were a finite multiple of the new one, polynomial cancellation would make $1+X$ invertible by a finite polynomial, impossible by degree. This signed example shows why a theory of admissibility should say whether **every finite inequality must eventually be observable**. Forward sweep alone does not guarantee it.

## The proposed fourth-order stencil

Use $30=16X+16Y-X^2-Y^2$ with standard digits 0 through 29. It conserves signed counts. It is symmetric and a valid forward-window rule. It cannot be a shortcut in binary arithmetic. Its difference left minus right, reduced by the binary relation, is $2(1-XY)$, nonzero already on binary layer 1.

**A one-packet test.** Start with 30 at the origin. At layer 1 the two 16s stay. At layer 2 each outer −1 becomes a digit 29 and quotient −1. Now 90 counters are visible, with four outgoing −16s on layer 3 and counts 1,2,1 at $X^4,X^2Y^2,Y^4$ on layer 4. The remainder totals −60. Along the X edge only X-directed moves arrive. The quotients start $q_0=1,q_1=0$ and satisfy

$$q_n=\left\lfloor(16q_{n-1}-q_{n-2})/30\right\rfloor.$$

They are −1 at 2 and 3, then stay −1 indefinitely. From layer 4 on the edge digit is 15. The other edge mirrors it. Hence a finite positive input has no terminating standard forward normalization. A different choice of digits could change that phenomenon.

**Why fourth order did not transfer.** In space alone, paths left then right cancel. Here the repeated displacement zero at XY advances two layers. The proposed outgoing weighted sums are $\sum wD^2=24$, $\sum wL=28$, so the preserved quadratic is $d^2-(6/7)n$. Even after that recalibration, the outgoing sum at the origin of $d^4-6cLd^2+3c^2L^2$ is $0-6c(16)+3c^2(24)=-1440/49$ at $c=6/7$. The cancellation of pure fourth powers survives. The mixed layer terms prevent the heat law. In the [designed carry](design.md) all destinations share one advance, and the fourth difference is applied along that layer.

This comparison does not rule out signed or multilayer rules. It suggests designing them with joint layer and displacement conditions from the beginning.

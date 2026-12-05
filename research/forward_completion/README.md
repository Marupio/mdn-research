# Division by settling whole layers of digits

In a three-direction decimal MDN there is a forward expansion of one third. **Its origin digit is 7. Its three forward neighbours each hold 6. On the next layer the three pure-axis digits are 6 and the three mixed digits are 2.** Multiplication by three gives unity to every requested depth. Each calculation also returns the entire finite remainder beyond that depth.

For example, writing $S=X+Y+Z=10$, the first two layers give $Q=7+6S$. The exact remainder $1-3Q$ is $-2S^2$ in grid arithmetic. Its six boundary coefficients are $-2$ at each pure square and $-4$ at each mixed pair. This is an expansion outward from the unity cell. A reading of a fractional stream on a fraxis is a different direction of approach. Nothing here assigns a scalar weight to any step.

## The arithmetic of windows

Start in $A=\mathbb Z[X_1,\dots,X_d]/(S-b)$ with all positions nonnegative, $d\ge1,\ b\ge2$. The digits are signed integers. Layer $n$ has total coordinate $n$. To compute a depth-$n$ window, sweep layers $0,\ldots,n-1$. At each site divide its incoming amount by $b$ using remainder in $0,\ldots,b-1$. Keep the remainder there and send the quotient to each child. Negative incoming amounts use the same Euclidean rule. Save the full outgoing boundary and any higher input cells separately. The sweep is finite at each depth, even for eight in [three-axis binary](../carry_geometry/README.md).

Let $I=(X_1,\ldots,X_d)$. In the quotient $A/I^n$ all terms at or beyond layer $n$ vanish. A certificate in the full finite ring has the stronger form $F=D+B$, with the settled digits $D$ visible and the entire residual grid $B$ supported at degrees at least $n$.

**Window theorem.** Every class in $A/I^n$ has exactly one display of standard digits on layers below $n$. It contains $\binom{n+d-1}{d}$ cells and the quotient has exactly $b^{\binom{n+d-1}{d}}$ elements. The sweep proves existence. For uniqueness, begin with the free integer module on all cells below $n$. Its relations are the truncated translates of $b-S$ at those sites: higher monomials vanish and no carry can send a term to lower degree. In order of increasing degree the relations form a square triangular matrix with $b$ on every diagonal entry. Its lattice has index $b$ to the power of the number of cells, exactly the number of standard digit arrays. This proves uniqueness and consistency under reducing depth. In particular **every** choice of standard digits on the infinite forward orthant defines a compatible tower of windows.

Addition and multiplication on these towers operate in each finite quotient. Any two representatives that agree through depth $n$ give sums and products agreeing to that depth with any other forward entry. This is the usual inverse-limit construction applied to a specific family of MDN cutoffs. [Completion of a ring](https://stacks.math.columbia.edu/tag/00M9)

## What arithmetic have the digits constructed?

Eliminate $X_d=b-\sum_{i<d}X_i$ and denote the other coordinates by $x=(x_1,\ldots,x_{d-1})$. Then $A=\mathbb Z[x]$ and $I=(b,x)$. An integer polynomial belongs to $I^n$ precisely when its coefficient of $x^\alpha$ is divisible by $b^{n-|\alpha|}$ for every $|\alpha|<n$. Indeed the degree-$n$ products of the generators $b,x_1,\ldots,x_{d-1}$ generate $I^n$ and give exactly these coefficient bounds. This both proves that no nonzero finite anchored number disappears at every depth and supplies an independent test for the prototype.

It follows coefficient by coefficient that the ring of infinite forward MDNs with these windows is

$$\widehat A \simeq \mathbb Z_b[[x_1,\ldots,x_{d-1}]]
           \simeq \prod_{p\mid b}\mathbb Z_p[[x_1,\ldots,x_{d-1}]].$$

Here $\mathbb Z_b=\varprojlim_k\mathbb Z/b^k$ is the ring of ordinary base-$b$ adic integers. There is one factor for each **distinct** prime of $b$, by the Chinese remainder theorem at finite depth and passage to compatible residues. Every coefficient tower gives a formal series, and each finite window uses only finitely many coefficients at finite precision, proving the first isomorphism in both directions. Choosing the eliminated axis is only a chart. All permutations of the original directions preserve the windows.

Ordinary integers enter by repeated addition of unity. Their closure here consists exactly of the constant $\mathbb Z_b$ coefficients in this chart. For $d=1$ this is the entire ring. For $d>1$ the free formal directions remain. One can also include **all finite backward shifts** after forming the completion by adjoining $1/T$, $T=\prod X_i$. For $d\ge2$ every shift is a nonzero series in every prime component (a variable or $b-\sum x_i$); for $d=1$ the shift is $b$. Thus $T$ is a non-zero-divisor, the embedding of the finite Laurent ring is faithful and the previous forward results remain valid in their original sector. An element of this extension has some finite common lower corner. Directly imposing $I^n=0$ on a ring where the shifts are *already* invertible would collapse each window to zero. The order of construction matters.

### Two nonzero grids whose product vanishes

In radix ten choose the finite integers $e_n$ with $e_n=1\bmod 2^n$ and $e_n=0\bmod 5^n$, modulo $10^n$. For example 5, 25 and 625 work at depths 1, 2 and 3. They agree across successive windows, because $10^n$ at the origin equals $(\sum X_i)^n$, wholly on layer $n$. They define an infinite number $E$ beginning with digit 5. Its complement $1-E$ begins with digit 6. At every finite depth $e_n(e_n-1)$ is a multiple of $10^n$. Therefore $E^2=E$ and $E(1-E)=0$ as equalities of infinite grids. Both factors have a visible nonzero origin. No finite nonzero inputs have zero product in the original finite ring.

This phenomenon occurs precisely when $b$ has at least two distinct prime factors. A prime-power base gives one power-series domain. The split is already classical in one dimension. Its positional consequence here is that even complete knowledge of all forward digits gives an arithmetic with zero divisors in decimal, including when the multiplications at each finite stage keep an explicit residual.

## Exactly which denominators have a forward reciprocal?

A finite or infinite forward denominator $F$ has a multiplicative inverse in $\widehat A$ **if and only if its origin digit is coprime to $b$**. Restriction to depth one gives the necessity since that quotient is $\mathbb Z/b$. For sufficiency choose $Q_1$ at unity to invert the origin digit modulo $b$. If $E=1-FQ$ is zero through depth $k$, put $Q'=Q+QE$. Then $1-FQ'=E^2$, zero through depth $2k$. Normalize $Q'$ through the new cutoff. Truncation changes it by a member of $I^{2k}$ and preserves the certified precision. Iterating constructs compatible quotients, unique since two inverses of the same element coincide. For a numerator $P$, multiply its windows by this inverse. A particular equation can still have a solution for a nonunit denominator, for instance $2Q=6$.

This doubles **the number of certified layers** per update. The count of cells per layer grows with dimension. The examples and tests make no speed comparison with the application's iterative division. In this forward arithmetic, $1/10$ is already impossible at the origin in decimal. The [directional split identity](../dimension_arithmetic/README.md) exhibits the finite quotients and moving boundary available in other directions for the same divisor.

## Run the prototypes

```bash
python3 research/forward_completion/windows.py
python3 -m unittest discover -s research/forward_completion -v
```

The window sweep uses the Python standard library. The independent tests use SymPy to eliminate a coordinate and check the resulting polynomial coefficients and full finite boundaries. They also enumerate a complete small quotient and test the two nonzero factors through six layers.

### David's implemented two-dimensional division

The GUI calls `Mdn2d::divideIterate`. Its code chooses a row or column using a numerical estimate, forms a quotient correction, then recomputes the grid remainder as numerator minus denominator times quotient. Its computation of a remainder is the point of contact with the layer certificates here. The direction, update rule and measure of progress differ. [Iteration implementation](../../library/src/Mdn2d.cpp) · [GUI guide](../../gui/help/guide.md)

The native probe calls the existing interface for 1, 2 and 4 iterations in each of the X and Y settings, with base ten, unlimited display precision and fraxis depth 5. Both settings returned 2 with zero remainder on $6/3$. On $1/10$ the quotient contained 1, 2 and 4 cells respectively, always with one surviving boundary cell. On $1/3$ both returned nonzero residuals at all three cutoffs. Across all 18 calls the **complete finite grids** obeyed $D Q+R=N$, checked independently by clearing the Laurent shifts and comparing every coefficient. These checks establish the tested finite identities. Convergence of the GUI iteration on general inputs is open.

A native defect emerged in this comparison. On the original source both direction settings returned the **X cascade** for $1/10$. On $1/3$ the two-iteration quotient/remainder cell counts were 20/20 on X and 32/33 on Y. The column selector used the last entry of the column index as a **row** and searched that single column. Using the last entry of the row index restores the transposed candidate set. With this one-line repair the tested Y quotient and remainder **grids** equal the exact transposes of X on every one of the nine pairs of calls. For $1/10$ the sole finite remainder at the tested step $n$ has digit $(-1)^n$ at $(-n,n)$ on X and $(n,-n)$ on Y. A backend regression checks the direction of the first reciprocal step.

The routine's progress measure sums the absolute ordinary base-ten readings of its **rows** in both modes. It is consequently sensitive to transposition. Here are its returned values to the precision printed by the native probe.

| Division | Fraxis | Cutoffs 1, 2, 4 before selector repair | Cutoffs 1, 2, 4 after repair |
|---|---|---|---|
| $1/10$ | X | 0.1, 0.01, 0.0001 | 0.1, 0.01, 0.0001 |
| $1/10$ | Y | 0.1, 0.01, 0.0001 | 10, 100, 10,000 |
| $1/3$ | X | 0.4, 0.177778, 0.0622222 | 0.4, 0.177778, 0.0622222 |
| $1/3$ | Y | 147, 1,337, 134,775 | 147, 329, 331 |

The identity $DQ+R=N$ checks that multiplication, subtraction and cleanup preserve the finite carry class. The library explicitly constructs this remainder. A small value of the reported measure and a good approximation in a chosen direction are separate questions. On the repaired $1/10$ example both through-step computations move the error exactly the same positional distance after relabelling; their metrics change in opposite ways. These finite cuts establish neither universal positional convergence nor divergence.

The separate automatic library wrapper previously compared every batch against its unchanged initial bound and repeated even after an exact result. A direct call on $6/3$ timed out before the repair. The wrapper now checks for an empty remainder and updates its comparison after each improving 100-step batch. The rebuilt library returned the single unity-cell digit 2, and the backend regression checks equality to 2 in both directions. For $1/3$ its X answer matched the 400-step result when the measure increased from about $8.11\times10^{-6}$ at 300 steps to $1.81\times10^{-5}$ at 400. Its Y answer matched the 200-step result when the measure increased from about $2.27\times10^9$ at 100 steps to $4.90\times10^9$ at 200. Both had nonzero remainders. The wrapper returns the latest computed quotient. Automatic $1/10$ on X exceeded a five-second cutoff; on Y it returned a 200-cell quotient within that cutoff. These observations concern fixed directions. General convergence, the alternating mode and a direction-aware stopping measure remain open.

With the main project already built into `build/qt-foundations`, the native experiment can be reproduced as follows.

```bash
c++ -std=c++17 -O2 -Ilibrary/include research/forward_completion/native_division.cpp \
    -Lbuild/qt-foundations/lib -Wl,-rpath,"$PWD/build/qt-foundations/lib" \
    -lmdn -o build/qt-foundations/native_division
python3 research/forward_completion/check_native.py build/qt-foundations/native_division
```

The formal power-series, Chinese remainder and inverse-lifting facts are classical. The MDN contribution of this construction is an exact specification of a direction-symmetric infinite grid, its complete boundary certificates and its division criterion. Earlier project work completes fractional words in a different variable while retaining the cascade count. [Fractional-word construction](../decimal_infinite/FORMAL_PROOFS.md)

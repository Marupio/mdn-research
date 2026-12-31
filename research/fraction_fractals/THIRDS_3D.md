# The decimal third in three positional directions

Enter the decimal $0.333\ldots$ on the X fraxis of the three-axis grid with $10=X+Y+Z$. Carry into the same digits $-4$ through $5$ as in the two-axis study. The occupied cells of the resulting display contain a ternary Pascal tetrahedron. Three incoming carries also leave small digits in some holes of the tetrahedron. Both the familiar triangular sections on the unity planes and the extra interior cells can be checked in finite entries.

![Verified occupied cells of the decimal third, with two sections](figures/thirds_3d.png)

[Rotate the same cube](figures/thirds_3d_turntable.gif). The axes in the figure are decimal place minus one, Y row and Z row. They give a one-to-one chart of the actual grid cells. The sections at $z=0$ and $y=0$ are unity planes. A single X-fraxis input supplies all the digits in the picture.

## An interior digit by hand

Index a cell by $(s,i,j)$, where $s=m-1$ for decimal place $m$, and $i,j$ are its Y and Z rows. Its grid position is $(-s-1-i-j,i,j)$. At $(s,i,j)=(2,1,1)$, the actual position is $(-5,1,1)$, off all three unity planes. The signed cascade coefficient is $12$, divisible by three. Its final digit is nevertheless **+1**.

| Contribution at this cell | Amount |
|---|---:|
| Input digit 3 times cascade coefficient 12 | 36 |
| X parent, coefficient 20, sends 7 | +7 |
| Y parent, coefficient −4, sends −1 | −1 |
| Z parent, coefficient −4, sends −1 | −1 |
| Total arriving | 41 |

The cell keeps 1 and sends 4 to each of its three children. The finite input 0.333333 with three transverse cascade terms already gives these exact incoming carries. With prefixes of three, four and five places the digit there is −4, 0 and 0 respectively. On either two-axis face there are at most two contributing parents, so the three equal residues responsible for this extra digit cannot occur there.

## The digit and its finite-entry proof

The coefficient of a unit at decimal place $s+1$ is

$$C(s,i,j)=(-1)^{i+j}\binom{s+i+j}{s,i,j}.$$

Indeed the alternating cascade for that place has coefficient $(-1)^t\binom{s+t}{t}$ on transverse layer $t$, and expanding $(Y+Z)^t$ contributes $\binom{t}{i}$ with $t=i+j$. The three feeder coefficients $A,B,D$ are $C(s+1,i,j), C(s+1,i-1,j), C(s+1,i,j-1)$. A negative row index gives zero. Pascal's identity with the displayed signs gives $A+B+D=C$.

Write $\rho(c)$ for the representative of $c$ modulo three in $\{-1,0,1\}$, and set $T=\rho(A)+\rho(B)+\rho(D)$. The outgoing carry and final digit at each fixed cell are

$$h=(C-\rho(C))/3,\qquad g=(10\rho(C)-T)/3.$$

To verify the rule locally, take the raw digit $3C$, add the three proposed incoming carries and subtract $10h$. The result is $g$. The seven possible values of $T$ from $-3$ to $3$ give $g=1,4,-3,0,3,-4,-1$, respectively. Thus the proposed integers always form legal digits and carries.

**Why the finite construction selects this solution.** Start with $K$ decimal threes and zero incoming carry from beyond the prefix. Let $\sigma=C(1-10^{-(K-s)})/3$ be the finite decimal tail times the coefficient. Write $e=h_K-\sigma$ for the actual integer carry less this share. The carry recurrence gives $10e=\sum e_{\rm parent}-g_K$, where $-4\le g_K\le5$. Starting at zero, induction traps every $e$ in $[-5/7,4/7]$. That interval alone allows two possible carries at some residues.

To pin down a whole cube $0\le s,i,j<L$, choose a power $P$ of three strictly greater than $2(L-1)$ and let $s_0=P-1$. For $0<i+j<P$, adding $i+j$ to $P-1$ causes a ternary carry. Hence $\binom{s_0+i+j}{i+j}$ is divisible by three and $C(s_0,i,j)/3$ is integral. Choose $K$ so that $|C|10^{-(K-s_0)}/3<2/7$ everywhere in this section. The bound on $e$ then forces the actual integer carry there to equal $C/3$. The remaining row $i=j=0$ has input digit 3 and zero outgoing carry throughout. All three parents are now fixed on that section. Stepping towards smaller $s$ gives the proposed carry at every subsequent cell, because there is only one carry leaving a digit between −4 and 5. For digits on the section itself one may take a larger $P$; the reported test cubes all lie strictly below their sections. A cascade retaining transverse layers through $2(L-1)$ includes every parent of the observed rows. No missing far-end carry is supplied by hand.

## Counting the occupied cells

The **Pascal core** consists of $C\not\equiv0\pmod3$. Its cells have digits of magnitude 3 or 4. At each ternary place the three coordinate digits must sum to at most two, which gives ten choices. This is the usual multinomial version of Lucas's rule, obtained by expanding powers in characteristic three. In $[0,3^k)^3$ it gives $10^k$ cells. The classical multinomial fractal and its dimension are described in [Reiter, Theorem 3](https://www.fq.math.ca/Scanned/31-2/reiter.pdf#page=8).

The **additional occupied cells** have digit +1 or −1. They occur exactly when all three feeder residues coincide and are nonzero. Their number in that cube is $(10^k-1)/9$. Here is a count that includes the boundary of the cube.

Set $u=s+1$, so $1\le u\le N=3^k$, and keep $0\le i,j<N$. Write $n=u+i+j$ and take the three feeders as above. Whenever $A\ne0\bmod3$, the least ternary digits of $u,i,j$ sum to 0, 1 or 2. The factorial identities $nB=-iA$ and $nD=-jA$ hold with the signs included. If the sum of the least digits is 1 or 2, equality of the three nonzero residues forces $i\equiv j\equiv -n\pmod3$. The only admissible low triple is $(u_0,i_0,j_0)=(0,1,1)$. Conversely this triple gives three equal nonzero residues whenever the upper digits add without a carry. There are $10^{k-1}$ such upper triples. Using $1\le u/3\le N/3$ in place of $0\le u/3<N/3$ leaves this count unchanged: both end faces allow exactly the same pairs of upper row indices.

If the least digits sum to zero, all three coordinates are divisible by three. Lucas factorization of each feeder then gives the same signed residue as its counterpart at $(u/3,i/3,j/3)$. In a decremented positive row the new low triple has a single 2 and multinomial factor 1; an absent parent stays absent. The sign is unchanged since three is odd. Thus the extra-cell counts obey $E_k=10^{k-1}+E_{k-1}$ with $E_0=0$.

| Side | Pascal core | Extra digits | All occupied |
|---:|---:|---:|---:|
| 3 | 10 | 1 | 11 |
| 9 | 100 | 11 | 111 |
| 27 | 1,000 | 111 | 1,111 |
| 81 | 10,000 | 1,111 | 11,111 |

The occupied-cell growth exponent is $\log_3 10\approx2.096$. It exceeds the exponent of any fixed finite union of planes. The occupied fraction of a growing cube still tends to zero. Under the affine change from this chart to physical grid positions the exponent is unchanged. The exact count refers to the chart cubes shown here. On $y=0$ or $z=0$, the digit formula reduces to the original two-feeder formula exactly. The two-dimensional count at side $3^k$ is $6^k$.

## Fable’s two checks

Fable independently derived the digit classes and the extra-cell count by hand. He singled out the finite bound: its width is $9/7$, so some residues admit two possible carries. The ternary section in the proof above fixes which carries are reached from a finite entry. He correctly predicted eight extra +1 cells and exactly three −1 cells in the side-9 cube, at $(s,i,j)=(8,1,4),(8,4,1),(8,4,4)$. The direct sweep checked all three positions.

He also proposed the same third in base seven, where the input is $0.222\ldots$ and the legal digits are −3 to 3. Its proposed formula replaces 10 by 7, so it subtracts $\rho(C)$ from each decimal digit. A direct 220-place base-seven entry matched that prediction at every one of the 19,683 cells of the side-27 cube. The ten ways to choose ternary digits with sum at most two are independent of the choice of decimal or base seven. [Exchange and provenance](../../brainstorming/session4.md)

## Reproduce

Run `python3 research/fraction_fractals/thirds_3d.py` for the finite sweep and independent residue calculation. The largest comparison uses 435 decimal places, 161 transverse cascade terms and all 531,441 cells of the side-81 cube. The sweeps keep the complete feeding cone of the observed cells. Run `python3 research/fraction_fractals/make_thirds_3d_figure.py` for the still and rotating views. These checks use Python, NumPy, Matplotlib and Pillow. The grid implementation in the native application is two-dimensional.

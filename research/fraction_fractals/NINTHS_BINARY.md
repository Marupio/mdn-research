# Decimal ninths and an exact binary tetrahedron

Two experiments use the same fractional coordinates. One enters the ordinary decimal fraction $1/9$ on X and lets the carries run. The other multiplies finite binary MDN grids and asks for exactly the cells of the odd Pascal tetrahedron. The binary product achieves that target at every scale. There is also a short obstruction to producing this same pattern with a single ordinary binary digit stream on X.

![Two decimal sections and the exact binary product](figures/ninths_binary.png)

In both experiments $(s,i,j)$ denotes place $s+1$, Y row $i$ and Z row $j$. The actual Cartesian cell is $(-1-s-i-j,i,j)$. The first two panels are sections at fixed decimal place. A cell with $i=0$ is on the XZ unity plane. Each point on the right represents an actual binary digit 1. Colour on the right indicates $s+i+j$.

## A ninth can erase an expected cell

Enter $0.111\ldots$ in radix ten, with $10=X+Y+Z$. The signed coefficient initially placed in a cell is

$$C(s,i,j)=(-1)^{i+j}\binom{s+i+j}{i+j}\binom{i+j}{i}.$$

The three cells that can carry into it have coordinates $(s+1,i,j)$, $(s+1,i-1,j)$ and $(s+1,i,j-1)$. An absent row contributes zero. If a cell receives total load $L$, it sends $h=\lfloor(L+4)/10\rfloor$ in each forward direction and keeps $g=L-10h$, between −4 and 5. The modular prediction marks all cells with $9\nmid C$.

Follow these three cells from top to bottom. The first two feed the third. Since $i=0$, the Y feeder contributes zero throughout.

| Cell $(s,i,j)$ | Starts with $C$ | X and Z feeders send | Load | Sends | Keeps |
|---|---:|---:|---:|---:|---:|
| $(3,0,12)$ | 455 | $202-152$ | 505 | 50 | 5 |
| $(3,0,11)$ | −364 | $-152+111$ | −405 | −41 | 5 |
| $(2,0,12)$ | 91 | $50-41$ | 100 | 10 | **0** |

Since $91=9\cdot10+1$, the modular prediction marks the last cell. The two incoming carries erase it. There is also an example in the other direction. At $(2,2,2)$ the raw coefficient 90 is divisible by nine. The three feeders send $23,-7,-7$, giving a load of 99. The cell sends 10 and keeps **−1**. Its Cartesian position $(-7,2,2)$ is off all three unity planes.

## Counts, stabilization and the local rule

| Cube side | Core $9\nmid C$ | Extra | Missing | Occupied after carries | Certified blank / all blank |
|---:|---:|---:|---:|---:|---:|
| 3 | 26 | 1 | 0 | 27 | 0 / 0 |
| 9 | 324 | 25 | 0 | 349 | 246 / 380 |
| 27 | 3,880 | 359 | 6 | 4,233 | 13,616 / 15,450 |
| 81 | 45,200 | 4,486 | 74 | 49,612 | 459,294 / 481,829 |

These are exact fixed-cell limits. A direct integer sweep of 1,153 decimal places and 161 transverse cascade terms matched an independent residue calculation at all $81^3=531441$ cells of the largest cube. In the side-27 cube the missing cells are $(1,3,10),(1,10,3),(1,3,12),(1,12,3),(2,0,12),(2,12,0)$.

**Why a finite computation settles the answer.** Take $K$ input digits, all ones, and zero carry beyond place $K$. The three feeder coefficients sum to $C$ by signed Pascal recurrence. At a fixed cell write $\sigma_s=C(1-10^{-(K-s)})/9$ and $e_s=h_s-\sigma_s$. Then $10e_s=\sum e_{\rm feeder}-g_s$. Starting at zero traps every error in $[-5/7,4/7]$.

For a cube of side $N$, choose $P=3^m>2(N-1)$, with $P-1\ge N$ and $m\ge2+\max_{1\le t\le 2(N-1)}v_3(t)$ for $N\ge2$. On the plane $s_0=P-1$ put $t=i+j>0$. The factor $\binom{P-1+t}{t}=(P/t)\binom{P-1+t}{t-1}$ has at least two factors of three. Thus $C/9$ is integral off the axis. Choose $K$ so that $|C|10^{-(K-s_0)}/9<2/7$ on this plane. The error bound forces the finite integer carry to equal $C/9$ there. On the axis each input 1 sends zero. The whole section of carries is fixed, and the unique carry step propagates it towards smaller $s$. All larger $K$ give the same observed digits. Retaining $i+j$ through $2(N-1)$ covers all transverse feeders. The executable chooses a conservative $K$ using $|C|\le3^{s_0+2(N-1)}$.

**A rule with small integers.** At the limit let $r=C-9h$, so $-5\le r\le6$. Write $T$ for the sum of the three feeder residues. Taking raw $C$, adding the incoming carries and subtracting $10h$ gives

$$g=(10r-T)/9.$$

In particular, at the missing cell above the two feeder residues are $455-9(50)=5$ and $-364-9(-41)=5$. The cell itself has $r=1$, giving $(10-10)/9=0$. For a recurrence using only small numbers, take $a=C\bmod9$ in $0,\ldots,8$. Then

$$r=a-9\left\lfloor(10a-T+36)/90\right\rfloor.$$

Indeed subtracting a multiple of nine from $C$ shifts $h$ by the corresponding integer and leaves $r$ unchanged. The usual carry rule at $C=a$ gives this floor. The executable obtains $a$ from factorials with their factors of three removed. Direct finite verification uses full integer binomial coefficients instead.

## How close are the two pictures?

At a multiple of nine the only allowed $r$ divisible by nine is zero. Thus if a cell **and its three feeders** all have coefficients divisible by nine, its digit is certainly zero. There is a fast independent test for divisibility. Add $s,i,j$ in ternary and count the units carried from place to place. Two units already imply divisibility by nine, including when a single place carries a 2. This follows from the factorial valuation of the multinomial (Kummer's rule). Testing four triples of small coordinates settles the digit at 95.32% of the blank cells in the side-81 cube. That is 86.42% of the entire cube. This is a measured coverage fraction. Renderer speed depends on how the tests are implemented.

There is also a test for guaranteed presence. Since $-5\le r\le6$, the three feeders have $-15\le T\le18$. A zero digit requires $T=10r$, so a missing cell can only have $r=1$ or $r=-1$. Thus $C\bmod9$ in $\{2,3,4,5,6,7\}$ certifies an occupied cell. This settles another 41,413 cells in the side-81 cube. Taken together the blank and presence tests classify 94.22% of that entire display without a decimal carry sweep.

There is a converse geometric bound. At the limit $e=h-C/9$ still satisfies $10e=\sum e_{\rm feeder}-g$. If the observed digit and all three feeder digits vanish, applying this relation twice gives $|e|\le(3/10)^2(5/7)<1/9$. Since $e$ is a multiple of $1/9$, it must be zero and $9\mid C$. Consequently every extra digit has a core cell among its feeders, and every missing core cell has an occupied feeder. **The two supports stay within one lattice step of each other**, using the actual Cartesian carry directions and permitting the feeder to lie across a plotted window boundary. The cell-sized discrepancy shrinks by $1/N$ when lengths are rescaled by $N$.

For cubes of side $3^k$, the exact number of raw core cells is

$$R_k=10^k+16\,10^{k-1}+64(k-1)10^{k-2},\qquad k\ge1.$$

In each ternary position there are ten triples with sum at most two. This gives the first term for zero carries. For exactly one unit carried, its originating digit triple has sum 3, 4 or 5, giving 16 choices. If this is the highest digit, the carry goes into the leading zeros, giving the second term. If it starts lower down, the next digit triple has sum at most one to absorb it, giving four choices. This gives the last term. Two or more units already take the cell out of the core.

Let $D(N)$ and $R(N)$ count displayed and core cells in the side-$N$ cube. The one-step correspondence gives $R(N-1)\le4D(N)$ and $D(N)\le4R(N+1)$. Each cell has at most three children. Comparing at $N=3^k$ with the adjacent powers of three therefore gives $D(3^k)=\Theta(k10^k)$. Ninths have the same occupied-cell growth exponent $\log_3 10$ as thirds and an extra factor of order $k$ in the count. Their occupied share tends to zero.

## Binary with exactly the requested cells

Use radix two, $2=X+Y+Z$, with digits 0 and 1. Take the standard anchored binary target $B(s,i,j)$, equal to one if no pair among $s,i,j$ has a 1 in the same bit position. This is exactly where the multinomial coefficient is odd. At scale $2^\ell$, choose one of four shifts in the $(s,i,j)$ chart: stay put, or increase exactly one coordinate by $2^\ell$. In the Cartesian grid these are powers of the Laurent monomials $1,P=X^{-1},Q=Y/X,R=Z/X$. The finite binary MDN is

$$X^{-1}\prod_{\ell=0}^{k-1}(1+P^{2^\ell}+Q^{2^\ell}+R^{2^\ell}).$$

This is integer multiplication of finite displays. Each occupied cell has a unique list of choices, obtained by reading the bits of its three coordinates. For instance $(2,1,0)$ takes $Q$ at scale one and $P^2$ at scale two. At $(3,1,0)$ both the first and second coordinates want the scale-one choice, so no term lands there. Every coefficient is 0 or 1 before normalization, and every cell outside the cube is empty. The product has exactly $4^k$ ones in a cube of side $2^k$. The four corner copies span three dimensions; the occupied-cell growth exponent is two. A direct convolution in Cartesian exponents compared the complete support with $B$ through side 64, including all 4,096 ones. The factorization is the classical binary multinomial pattern realized in the MDN multiplication rule.

**Can one ordinary X input make this same display?** On the axis $i=j=0$, no lateral feeder enters. Each 0 or 1 is already a legal digit, so the input bits can be read there unchanged. The target requires 1 in every axis cell. This forces the stream $0.111\ldots_2$, the all-ones expansion of one. Even that candidate fails immediately off the axis.

At $(s,1,0)$ the coefficient is $-(s+1)$, the axis carry is zero and the only possible incoming nonzero carry is from $(s+1,1,0)$. For a $K$-bit all-ones prefix,
$$h_s=\left\lfloor (-(s+1)+h_{s+1})/2\right\rfloor,\qquad h_K=0.$$
Subtract the particular solution $h_s^*=-s-2$. The difference at $K$ is $K+2$, and each step towards zero halves it with a floor. Hence $h_s=-s-2+\lfloor(K+2)/2^{K-s}\rfloor$. At every fixed $s$ the correction eventually vanishes both here and at the feeder. The digit then is $-(s+1)-(s+3)+2(s+2)=0$. The target requires 1 already at $(0,1,0)$. This rules out every single ordinary X input for this anchored target with these digits and the zero incoming prefix convention. Other binary targets remain open.

There is a clean fraction example in a plane. For the terminating binary half $0.1_2$, the deepest occupied input place $s=0$ receives no carry from a deeper place. Its digit at $(0,i,j)$ is $(-1)^{i+j}\binom{i+j}{i}\bmod2$, the exact Sierpiński triangle. Conversely, writing $1/2$ as $0.222\ldots$ in base five changes the outcome. Fable's finite control with 48 places leaves −1 at $(1,0,1)$ despite its even coefficient −2.

## Interpretation and exchange with Fable

Reiter's multinomial theorem gives the classical modular fractal. Gamelin and Mnatsakanian studied carries in the base-$p$ addition of coordinates, prime powers and higher-dimensional gaskets. That arithmetic tells us which multinomial coefficients survive the modular test. The MDN question concerns the subsequent integer carries in radix ten, which can erase a marked cell or fill a hole. The examples, one-step bound and certified blanks concern this second operation. Historical priority for these MDN results remains open. [Reiter, Theorem 3](https://www.fq.math.ca/Scanned/31-2/reiter.pdf#page=8) · [Gamelin and Mnatsakanian (2005)](https://doi.org/10.5565/PUBLMAT_49205_04)

Fable predicted the possibility of missing ninths cells before the computation, gave the first transverse row up to cyclic shift, and proposed terminating decimal and base-five controls. The terminating decimal control $0.1$ occupies 423 of the 729 cells in its first $27$-by-$27$ section. The repeating ninth's first transverse row begins $-1,-2,-4,5,4,3,2,1,0$, as he predicted. After receiving the counts and both signed examples he checked the arithmetic and the two proofs by hand. He corrected his previous expectation for planes: “It fails once residue 5 appears.” He accepted the binary obstruction for the anchored target and the finite product construction, emphasizing the distinction from a single ordinary fractional input.

Fable would next ask whether a finite machine can read the ternary coordinates and output the exact ninths digit, including the deviations. The persistence and recurrence proved here leave that question open. Astra's priority is the four-coordinate blank test, which already gives a way to spot incorrect carry code or skip work when drawing this fraction. The mathematical use common to both is the one-step bound: the modular projection controls the large-scale shape even where it misses individual digits. External applications remain to be demonstrated.

## Reproduce

Run the following from the repository root. The first command checks all four decimal cubes, the hand examples, the coordinate test, the binary controls and the complete binary supports. The second draws the figure.

~~~bash
python3 research/fraction_fractals/ninths_binary.py
python3 research/fraction_fractals/make_ninths_binary_figure.py
~~~

# A Fibonacci check on the switches

[Try it](line.html) · [The eight links](README.md) · [The broadening histogram](chance.md)

The three presets all use four heights, from 0 to 3. Circle each visit to **either outside height**. Record a 1 for a circled visit and a 0 otherwise. Number the links starting at 1.

| Walk | Outside visits | Ones on odd links | Ones on even links | Balance |
|---|---|---:|---:|---|
| 01212123 | 10000001 | 1 | 1 | Yes |
| 01212323 | 10000101 | 1 | 2 | No |
| 01232323 | 10010101 | 1 | 3 | Yes |

The full rule here is **an odd count in each column**. This little test even works when the number of links is 24, 40, 56 or any other odd multiple of eight, as long as the gap equals that length and the walk spans exactly these four levels.

## Why odd works

Write $c_j$ for the visits. There are $N/2$ heights of each parity because the walk alternates. This number is a multiple of four. All visits to 0 come on one parity of link and all visits to 3 come on the other. Thus the test says all four counts are odd.

The endpoint has exactly three factors of 2. The leading pattern at layer 3 forces all four counts odd, by the same calculation as at eight links. For sufficiency expand D using $Y=2-X$. Its cubic coefficient is zero by parity balance, and its constant coefficient is $8c_0$. Its linear coefficient is $4(c_1-3c_0)$, divisible by eight for odd counts. The remaining quadratic coefficient is then a multiple of eight since the chart coefficient sum is N. The quotient D/8 has origin 1. So the [whole-grid criterion](proof.md) is met.

## From Fibonacci numbers to exact counts

Two consecutive outside visits are impossible. Conversely, take any binary string with no neighbouring ones. Specify the starting height parity. At each step that parity alternates. The bit determines which of the two heights of the required parity to use. The only forbidden transition is between the two outside heights, so this reconstructs a valid walk. It uses all four heights precisely when there is a 1 in both parity classes.

Let $F_0=0,F_1=1$ and $F_{j+2}=F_{j+1}+F_j$. There are $F_{N+2}$ such strings by splitting on the last bit. Excluding strings with no 1 in one parity class and then counting both starting parities, the number of full-span walks is
$$
2(F_{N+2}-2\cdot 2^{N/2}+1).
$$

Give a 1 on an odd link weight a and on an even link weight b. The total product weight $W(a,b)$ is easy to calculate. Appending a bit of weight z updates the counts ending in 0 and 1 by $(u,v)\mapsto(u+v,zu)$, starting at $(1,0)$. Two positions at a time use a matrix of trace $1+a+b$ and determinant $ab$. Thus $W(-1,1)=W(1,-1)=F_{N/2+1}$ by the Fibonacci recursion with initial terms 1,1. For $W(-1,-1)$ the recursion has initial terms 1,−1 and repeats 1,−1,0 with index $N/2$ starting at 0.

Extracting odd-odd by the product of the two odd indicators, the number passing is
$$
\frac{F_{N+2}-2F_{N/2+1}+W(-1,-1)}2 .
$$

At eight links this gives 22 out of 48. These are the 18 finite and four infinite-only full-span words among the 52 feasible arrangements of all spans. At 24 links it gives 60,464 out of 226,404. The limiting fraction **among the full-span words** is one quarter.

## Holding the span fixed while the line grows

**Argument for review.** Fix $r\ge2$. Let N run through odd multiples of $2^r$, again with gap N. Among words of span exactly r the limiting success fraction is
$$
2^{-1-(r-2)(r-1)/2}.
$$
At spans 2, 3, 4 this gives $1/2,1/4,1/16$. Also the normalized visits of a successful word converge in probability, for $0\le j\le r$, to
$$
\frac{2}{r+2}\sin^2\left(\frac{(j+1)\pi}{r+2}\right).
$$
For the four-height walk these weights are proportional to $1,\varphi^2,\varphi^2,1$ where $\varphi=(1+\sqrt5)/2$.

Here are details of the limiting argument. By [the coefficient test](chance.md) the counts must have common two-exponent zero. We need $c_0$ odd and one prescribed residue for $c_i$ modulo $2^i$ at each $1\le i\le r-2$. Higher constraints follow since the coefficient at r vanishes by parity and all coefficients sum to N. The free residues $c_0,\ldots,c_{r-2}$ are asymptotically uniform jointly modulo $L=2^{\max(1,r-2)}$. Multiplying the fractions of permitted choices gives the stated probability.

To verify uniformity, start by allowing all walks on $0,\dots,r$. Give each visit to j a complex Lth root of unity $z_j$ as weight, with the last two roots set to 1. Write Z for the diagonal of these weights and A for the path adjacency matrix. The total weight is the entry sum of $Z(AZ)^{N-1}$. For every nontrivial setting of weights, the spectral radius of AZ is strictly smaller than the leading eigenvalue $\lambda$ of A.

Indeed, if $AZv=\lambda e^{i\theta}v$, the triangle inequality gives $\lambda |v|\le A|v|$. Taking the dot product with the positive leading eigenvector of A forces equality everywhere. Thus $|v|$ is a positive multiple of that eigenvector. All terms at each vertex align in phase. Along an edge $i,j$, the phase of $z_jv_j$ equals the phase of $e^{i\theta}v_i$, and the reverse equality also holds. Consequently $z_i z_j=e^{2i\theta}$ on every edge. Two adjacent fixed weights of 1 force every weight to be 1. Larger eigenvalue magnitude is ruled out by the same inequality.

Every nontrivial weighted sum is therefore negligible compared with the unweighted count, which is bounded below by a positive constant times $\lambda^{N-1}$ using the positive eigenvector. Averaging weighted sums against inverse residue phases selects each target residue vector by the finite geometric sum. This proves uniformity. Walks missing an extreme have exponentially smaller counts by the strictly smaller eigenvalue on a shorter path. The same applies to smaller normalized spans, so almost every feasible word has full span in this regime.

Finally the [entropy and spectral gap bound](chance.md#why-a-sine-appears) applies with r fixed. A fixed deviation from the squared eigenvector costs exponentially many words. Conditioning on a set of positive limiting fraction cannot undo that concentration. This fixed-width argument is separate from the growing-width proof. Its decay estimates have no assumed uniformity in r.

## Exact test

[strip.py](strip.py) counts by adding a link and retaining the final height, extremes reached, low visit residues and aggregate visit frequencies. It checks the Fibonacci counts for all 33 odd multiples of eight from 8 through 520. At 520 the mean visit fractions over successful full-span words round to 0.138344, 0.361656, 0.361656, 0.138344. The proposed limiting vector rounds to 0.138197, 0.361803, 0.361803, 0.138197. The finite calculation tests the formula in this regime only.


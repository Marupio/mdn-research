# Multiplying an X fraction, a Y fraction and a Z fraction

With three terms in each of the three binary half entries, the product produces the travelling carry front of eight. With four terms each it grows exponentially. Multiplying twelve by the three fractions produces exponential growth for **every** choice of finite positive term counts, even if the three lengths differ. These results use the signed sweep defined below.

The unity planes are the coordinate planes through the origin. On the YZ plane the X exponent is zero, so the positional factor along X is unity. The same applies to Y on XZ and Z on XY. A *layer* consists of cells with a fixed sum of exponents. We distinguish the synthesis cutoff (the number of terms in each fraction) from the sweep layer (how far carrying has progressed for one fixed product).

## Fraction entries and carrying

Write $X,Y,Z$ for one forward step with $X+Y+Z=b$. For $a$ terms the X entry is

$$H_X(a)=X^{-1}\sum_{j=0}^{a-1}\left(-\frac{Y+Z}{X}\right)^j.$$

The Y and Z entries use their respective pivots. Each term is a layer of the geometric expansion, and can contain more than one cell. This definition keeps the full finite endpoint, so $bH_X(a)=1-(-(Y+Z)/X)^a$. It represents the directional radix fraction, a half entry in binary and a tenth entry in decimal. Negative powers denote backward shifts. We convolve the complete displays of $H_X(a),H_Y(b'),H_Z(c)$, all in the same three-axis grid. Below, $a,b',c$ count terms and $b$ labels the radix. [Directional expansion](../dimension_arithmetic/README.md#4-where-backward-shifts-fail)

For the binary dynamics we collect positive and negative pairs symmetrically. An arrival of $-3$ leaves $-1$ and sends $-1$ to each of its three children. After all parents send, opposite arrivals cancel at a cell. A settlement means the entire outgoing front vanishes. A traveller means the whole nonzero front returns after a translation. Exponential growth refers to the sum of absolute incoming amounts on a layer.

## A front that crosses the unity planes

For three terms per axis all raw product cells have degree $-3$. By symmetry it suffices to give one representative for each distinct permutation of its coordinates.

| Initial cell | Number of such cells | Incoming amount |
|---|---:|---:|
| $(-3,-3,3)$ | 3 | 1 |
| $(-3,0,0)$ | 3 | 2 |
| $(-2,-2,1)$ | 3 | 3 |
| $(-1,-1,-1)$ | 1 | 9 |

After three binary sweeps the front reaches layer zero. Its next three steps are as follows. A displayed cell stands for all its coordinate permutations; all unlisted cells have zero arrival.

| Layer | Complete incoming pattern |
|---:|---|
| 0 | $(-1,-1,2):1$, $(-1,0,1):3$, $(0,0,0):6$ |
| 1 | $(-1,0,2):1$, $(-1,1,1):2$, $(0,0,1):5$ |
| 2 | $(-1,1,2):1$, $(0,0,2):2$, $(0,1,1):5$ |
| 3 | $(0,0,3):1$, $(0,1,2):3$, $(1,1,1):6$ |

For example, the five arriving at $(0,0,1)$ come from the parents $(-1,0,1)$, $(0,-1,1)$ and $(0,0,0)$ with amounts $3,3,6$. Their carries are $1,1,3$. The last row is the first row shifted by $(1,1,1)$. It also agrees cell for cell with the layer-three front of eight at the origin. From here the two calculations have the same future. By layer six every incoming cell has strictly positive coordinates. The advancing front has left all three unity planes, and the digits already deposited on them stay put. [Front of eight](README.md#certificates-for-the-binary-table)

## All binary cutoffs

| Terms per axis when lengths match | Three fractions alone | Twelve times their product |
|---|---|---|
| 1 | Settles | Grows |
| 2 | Settles after one cell fires | Grows |
| 3 | Travels | Grows |
| 4 or more | Grows | Grows |

For the two-term product times twelve, layer three has $-21$ at $(1,1,1)$, with every other arrival nonpositive. Negating the front gives a nonnegative input containing at least twelve. Monotonicity and the known growth of twelve prove growth. With four terms the unscaled product reaches $-102$ there on a one-sign front. The three-term traveller has only nonnegative inputs, so the ordinary binary sweep and the signed sweep agree in that example.

For unequal lengths, order the three counts to remove axis permutations. The following list is exhaustive.

- **Settles** for $(1,1,1)$, $(1,1,2)$, $(1,1,3)$, $(1,1,4)$, $(1,2,2)$, $(1,2,3)$, $(1,2,4)$, $(1,3,3)$, $(1,3,4)$, $(2,2,2)$, $(2,2,3)$, $(2,2,4)$, $(2,3,3)$.
- **Travels** for $(1,1,5)$, $(1,2,5)$, $(2,2,5)$ and $(3,3,3)$. Each return displaces the entire front by $(1,1,1)$ in three steps.
- **Grows exponentially** in every other case. Twelve times the product grows exponentially in every case, including the settling and travelling entries above. Setting one term count to one makes that factor a single backward shift. Translation preserves the sweep, so this conclusion also settles the question for twelve times *two* finite directional half entries on different axes of this three-axis grid.

**Proof of exhaustiveness.** Each raw product is supported on degree $-3$. Translate its lower corner $(-a,-b',-c)$ to the origin. The starting layer becomes $k=a+b'+c-3$. Let $M_t$ be the signed sum after $t$ steps and $R_t$ the sum of the digits left on that layer. Each carried pair sends one to each of three children, hence

$$M_{t+1}=\tfrac32(M_t-R_t),\qquad |R_t|\le {k+t+2\choose 2}.$$

The total possible future contribution from the digits, discounted back to the current layer $j$, is bounded by

$$K_j=\sum_{i\ge0}(2/3)^i{j+i+2\choose 2}=\tfrac32(j^2+7j+18).$$

If $|M_t|>K_{k+t}$, the recurrence gives $|M_{t+h}|\ge(3/2)^h(|M_t|-K_{k+t})$ for every $h$. The sum of absolute arrivals is at least $|M|$ and increases by at most a factor $3/2$ per step under the signed-pair rule. This certifies exponential growth. The signed sum is used only to count arrivals in this sweep.

The raw coefficient sum of a single entry of length $n$ is $S_n=\sum_{i<n}(-2)^i=(1-(-2)^n)/3$. Convolution multiplies these sums. Since $|S_n|\ge 2^{n-2}$ for $n\ge1$, the initial absolute signed sum for the product is at least $2^{k-3}$. At $k=12$, $512>K_{12}=369$. Each increment of $k$ doubles this lower bound and less than doubles $K_k$. Thus **all** lengths with $k\ge12$ give exponential growth, also after multiplying the input by twelve.

There are 83 sorted triples with $k<12$. For each of the two input scales the checker evolves each short case until it sees an empty front, an exact nonempty three-step translated return, or the strict capacity inequality. All 166 cases produce one of these witnesses. The unscaled counts are 13 settlements, 4 travellers and 66 growing cases. At scale twelve all 83 grow. The program prints the step and signed balance of every witness. Its 30-step limit raises an error if a witness is missing.

## Decimal and increasing the fraction length

Decimal gives a different question. Fix the cell $(-1,-1,-1)$ and increase the common term count $n$ of three directional tenths. Every raw product cell has total degree $-3$ and receives no carries from a lower layer. Its decimal digit is therefore determined modulo ten by the raw coefficient. At $n=1$ through 12 the central residues are

$$1,2,9,2,5,6,3,4,9,0,1,4.$$

In particular the two-axis ten-step repetition already fails at $n=2$ and 12 for this cell. More strongly, **the central digit alternates parity forever**. To see this, remove the initial backward step in each factor. Each monomial contribution to the centre is then a triple of words with net displacement zero. An X word of length $i<n$ sends its $i$ steps to Y or Z, paying $i$ X steps; the other two words have the corresponding choices. Count individual words to include binomial multiplicities. Signs do not affect parity.

Swap X and Y throughout the labels, the words and the factors. Nonfixed contributions come in pairs. A fixed Z word must be empty, because swapping its two possible letters changes every nonempty word. With no Z steps paid, neither remaining word can send a step to Z. The X word must send everything to Y, the Y word everything to X, and their lengths must match. There is exactly one fixed contribution at each length $0,\ldots,n-1$. Hence the raw central coefficient has parity $n\bmod 2$. This proves failure of settlement as the matched cutoff is extended. Whether its full decimal residue sequence is eventually periodic remains open here.

Run `python3 research/carry_geometry/triple_fractions.py` from the checkout root. The binary claims concern these finite directional half entries, with the stated signed digit rule. The decimal parity claim concerns extending three finite directional tenths together. Neither conclusion requires multiplying bare infinite arrays.

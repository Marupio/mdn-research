# Recovering the forward grid from positive addition

Start with finite piles of tokens on the forward grid $\mathbb N^d$, with $d\ge2$. Counts are nonnegative integers, with no upper digit limit. One carry replaces $b\ge2$ tokens at a cell by one at each of its $d$ forward neighbours. Give two piles the usual finite signed carry equality. Keep only the resulting numbers and their addition. Erase the coordinates, multiplication, radix, dimension and the label on unity.

**The additive structure determines the radix, the dimension, unity, the forward grid up to a permutation of its axes, and the original convolution multiplication.** The data retained are significant. We know which numbers admit a nonnegative forward display. The signed forward ring by itself is a polynomial ring over the integers in $d-1$ variables, independent of the radix. For $d=1$ even positive forward addition gives just $(\mathbb N,+)$ in every radix.

## An experiment with an anonymous token

Call a nonzero number an *atom* if it cannot be written as a sum of two nonzero numbers in this arithmetic. In binary three-direction addition, an atom $a$ has the following signature.

| What we add | All unordered decompositions into atoms |
|---|---|
| One copy of $a$ | $a$ |
| Two copies of $a$ | $a+a$, or $u+v+w$ for three distinct atoms |

The three atoms in the alternative are its three forward neighbours. Repeat the experiment at each of them. Two distinct first neighbours have exactly one common child. Once the source is located, that common child is the product of those two first steps: doing one and then the other reaches it. In radix ten the first alternative occurs at ten copies. The witness works at every cell, including in a model where certain larger finite piles never finish firing.

## Why signed equality can be checked by positive moves

Write $T=X_1+\cdots+X_d$. Two nonnegative finite polynomials $P,Q$ give the same signed carry class exactly when $P-Q=(b-T)H$ for a finite integer polynomial $H$. This follows by summing translated carries, with either sign allowed. In fact **each can reach the same finite display using forward carries alone**.

Sweep the two displays by increasing total degree. At each cell divide its load by $b$, keep the remainder, and send its integer quotient to each child. Write $H_n$ for the degree-$n$ part. Inductively the difference between loads on layer $n$, after earlier layers have fired, is $(P-Q)_n+TH_{n-1}=bH_n$, with $H_{-1}=0$. Thus the remainders agree and the outgoing quotients differ by $H_n$. Stop after the last layer of $H$. On the next layer the retained outgoing boundary cancels the original difference there. All higher layers already agree. If $P=Q$ both can stay put. Every actual firing in this comparison was a legal move on a nonnegative pile. The common display may still have further moves.

## How addition identifies a place

Let $M$ be one token at any cell. For $1\le n<b$, the pile $nM$ has no legal forward move. No other nonnegative display can fire into it either: the last single firing would leave at least $d$ distinct occupied sites. The common-display result therefore makes the one-site pile its only nonnegative representative. In particular $M$ is an atom. Every nonempty positive pile is nonzero (for instance evaluate all shifts at $b/d>0$). A pile with at least two tokens is already a sum of two nonzero elements. This proves that the atoms are exactly the one-token cells.

At $n=b$ the pile $bM$ can fire once. Its $d$ children now each have one token and are inert. A last firing reaching this cluster must fill exactly these $d$ sites, and they have a unique common parent for that firing. Indeed two translates of the same finite, nonempty set of forward steps agree only for zero translation. Immediately before that last firing the entire state was $bM$. No firing could have ended in that one-site pile. By the common-display result, these are **all** its nonnegative representatives. Representations as token piles and unordered decompositions into atoms now coincide.

Consequently, from any atom alone we can characterize $b$ as the least positive number of copies admitting two different atom decompositions. The alternative decomposition at $b$ lists its $d$ children. This argument identifies the relation among elements of the abstract additive structure. It assumes access to the entire structure and makes no finite black-box decision claim.

## Recovering the origin and multiplication

Draw a directed edge from each atom to every child identified by addition. We have just reconstructed the directed grid $\mathbb N^d$. Its unique vertex with no incoming edges is the origin, hence unity. The children of the origin are the unordered coordinate steps.

A non-origin vertex has as many parents as it has positive coordinates. The vertices with exactly one parent therefore form the pure axis rays. Temporarily name those rays. For any vertex $v$ and each ray, find the furthest vertex on that ray from which $v$ is reachable. Count its distance from the origin, using zero if only the origin is available. These $d$ distances give the coordinates of $v$. Add coordinate tuples to multiply two atoms, and extend to sums by distributivity. This is the original grid convolution. Every simultaneous renaming of the rays gives the same product. Thus every additive isomorphism between two such positive forward systems preserves MDN multiplication. The result concerns this class of systems; it makes no assertion that arbitrary additive monoids have a distinguished product.

## Does the same local rule recognize a grid in another network?

Fable proposed a rooted, graded network with exactly two children at each vertex. Start with paths in $X,Y$, make the steps commute, and identify $X^3=Y^3$. Represent a vertex by its total path length $n$ and its number of $X$ steps modulo three. A $Y$ step retains the residue and an $X$ step adds one modulo three. At each level use only vertices reachable from the root. The first five layers then have 1, 2, 3, 3 and 3 vertices. The ordinary grid has 1, 2, 3, 4 and 5.

Two children with residues $r,r+1$ have respective child sets $\{r,r+1\}$ and $\{r+1,r+2\}$ on the next layer. Those sets meet exactly once. The global identification first appears when $X^2$ and $Y^2$ share the child $X^3=Y^3$, despite having no common parent. The example also admits positive carrying at any radix $b\ge2$. For signed equality generated by the vertex carry relations, the common-descendant proof above works layer by layer with the adjacency map in place of $T$. Distinct one-token vertices remain distinct under that equality, because each is inert.

**A two-direction characterization.** Suppose a simple graded directed graph has a root, every vertex is reachable from it, and every vertex has exactly two distinct children. Impose both of these conditions on distinct vertices in a level.

1. Two vertices with a common parent have exactly one common child.
2. Two vertices with a common child have a common parent.

Then the graph is the ordinary directed grid $\mathbb N^2$. To see why, join two vertices of a level when they have a common parent. The first level is a path of two vertices. Suppose some level is a path $v_0,\ldots,v_n$. Each consecutive pair requires exactly one child in common. These shared children are distinct because a child with three parents would have two nonconsecutive parents on the path. The two adjacent pairs exhaust the children of every interior vertex. Each endpoint has one additional child of its own; the two additional children must be distinct (by uniqueness when $n=1$ and by the converse when $n>1$). Reachability accounts for every child. The new sibling graph is the path with one extra vertex, with precisely the incidences of the next grid layer. Induction identifies the entire rooted graph up to exchanging its first two steps. This characterizes the graph. Recognizing an abstract additive arithmetic also requires control of any additional relations among piles.

**Three-direction control.** Adjoin a third independent step $Z$ to Fable's example. Now the first five layers contain 1, 3, 6, 9 and 12 vertices. The ordinary three-direction grid has 10 vertices on the fourth of those layers. Every pair of siblings still has exactly one common child, and the three pairwise meetings of a triple of siblings have exactly one common child. To check this at every vertex, cancel their shared starting position. At length two the wrap identifies no distinct words up to permutation. At length three its sole additional identification is $XXX=YYY$, whereas every descendant of the $XY$ corner contains both $X$ and $Y$. The sole common child of the $XY,XZ,YZ$ corners is therefore $XYZ$. The converse condition still fails for $X^2,Y^2$. This tests ordinary square and cube closure together and leaves the higher-dimensional characterization with a converse open.

## Checks, provenance and an external comparison

Fable first checked an algebraic proof using the faces and vertices of the simplex $\sum X_i=b$. He proposed an independent challenge: do equal positive piles always connect through legal carries? The common finite display proved above gives a positive answer. It also supplies the shorter last-firing proof. The first test was his binary two-direction control. All 1,001 displays of degree at most three with at most four tokens fell into 620 equality classes, and every class reached one common display at the cutoff. Four further cases include $d>b$, $d=b$, $d<b$ and decimal.

Run the independent check from the repository root.

~~~bash
python3 research/intrinsic_axes/check_addition.py
~~~

For a degree bound $D$, eliminate the last shift and evaluate at the full integer grid $\{0,\ldots,D\}^{d-1}$. These evaluations detect polynomial equality exactly within the bound by successive univariate interpolation. The verifier separately carries each nonnegative display through degree $D-1$ while retaining the complete boundary. It checks that every class has a common descendant and that the single-site multiples through $b$ have exactly the predicted decompositions within the enumeration. Across five parameter choices the check covered 21,637 displays. The proofs supply the unbounded results.

The connection with the theory of nonunique factorizations is concrete. At $bM$ the two decompositions into atoms share no summand. This is an example of a *Betti element* in the terminology of factorization theory. The MDN monoid has infinitely many distinct atoms, whereas many results on minimal presentations assume finite generation. Whether existing results already imply the entire grid-recovery statement remains a question for comparison. [García-Sánchez and Ojeda, *Uniquely presented finitely generated commutative monoids*](https://msp.org/pjm/2010/248-1/pjm-v248-n1-p06-p.pdf) · [Chapman, García-Sánchez, O’Neill and Ponomarenko, *Betti elements and full atomic support in rings and monoids*](https://vadim.sdsu.edu/cgop.pdf)

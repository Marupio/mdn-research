# Can we unmix the factors?

[The line](README.md) · [Counting program](brackets.py)

Imagine expanding $(X+Y)(X+Y)$. The two middle terms come from **different choices**, XY and YX. Multiplication puts both in the same cell. What if we remember which bracket supplied each letter? Can we arrange the four choices to match the link differences on a balanced line, changing just one letter at a time?

For the walk 0, 1, 2, 1 the answer is yes. Use YY, XY, XX, YX. The number of Xs is the height of the link. The terms sum to 4 and each step implements one switch.

For the eight-link starting example, use

~~~text
YYY  XYY  XXY  YXY  YXX  YYX  XYX  XXX
 0    1    2    1    2    1    2    3
~~~

Each successive pair changes one letter. Every triple occurs once. This is a **Gray code**. An ordered list of the heights alone forgets which letters changed.

## A balanced line that cannot come from any such list

Try **0121212323234321**. The visits are 1, 4, 6, 4, 1, so the sixteen link differences add up to $(X+Y)^4=16$. Every adjacent pair satisfies its local equation. Yet there is no way to label these sixteen differences by all sixteen bracket choices with one change at each step.

**Proof for review.** Label the four brackets a, b, c and d. Write only the labels that chose X. A move inserts or removes one label. Rename the singletons in order of appearance. The intervening pairs at the beginning are forced. Here is the entire proposed list, where P, Q, R, S are pairs and the four T's are triples.

~~~text
 –   a  ab   b  bc   c   P  T1   Q  T2   R  T3  abcd  T4   S   d
 0   1   2   1   2   1   2   3   2   3   2   3    4    3   2   1
~~~

The pairs left are ac, ad, bd and cd. P contains c, S contains d. P and Q must fit in T1, Q and R in a different T2. For a short way to check the possibilities, P cannot be cd. Otherwise S is ad or bd, so ac must be Q or R. If Q is ac then R must be ad, giving T1 and T2 both acd. If R is ac then Q must be ad, again giving both acd. With P equal to ac, Q can be ad or cd. If R is the other of those two, T1 and T2 again coincide. This leaves exactly two rows.

| P | Q | R | S | T1 | T2 | Remaining triples |
|---|---|---|---|---|---|---|
| ac | ad | bd | cd | acd | abd | abc, bcd |
| ac | cd | bd | ad | acd | bcd | abc, abd |

In both rows R and S contain d. Thus both T3 and T4 have to contain d. Only one remaining triple does. That is the contradiction.

## How often does this happen?

Use $2^r$ links and walk span $r$. Require gap $2^r$ and a finite solution. [The proof](proof.md) says this picks out exactly the walks with Pascal visit counts. Count ordered sequences, retaining both orientations and the X and Y labels. Do not require the last string to be adjacent to the first.

| Brackets | Balanced height walks | Distinct walks coming from a Gray code | Ordered Gray codes |
|---:|---:|---:|---:|
| 1 | 2 | 2 | 2 |
| 2 | 4 | 4 | 8 |
| 3 | 18 | 18 | 144 |
| 4 | 600 | 592 | 91,392 |

**Exhaustive finite computation.** One routine tests switch words against the exact polynomial for D and enumerates all ordered paths through distinct bit strings. A second spends the binomial counts directly, then tries to insert and remove labels for each proposed list. They match on the full sets. The last column also matches [OEIS A091299](https://oeis.org/A091299).

All eight exceptions are the example above under reversal, exchanging X and Y, and moving its initial 0 to the end before applying those operations. The move preserves realizability here because the empty set is adjacent to every singleton and both neighbours in the cyclic list have size one. Arbitrary rotations of arbitrary walks need not work.

The initial connection uses the MDN carry. After the visit counts are fixed the question about ordering the labelled brackets is purely combinatorial. [Savage and Winkler](https://doi.org/10.1016/0097-3165(95)90091-8) study Gray codes with restrictions on the order of levels. I have not established priority for this particular prescribed-height question. Enumerating all five-bracket codes directly would be expensive. The natural question is whether there is a simple obstruction that persists in larger dimensions.


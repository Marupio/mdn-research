# Can a carry count matches in the right order?

**A pair entering each row makes the north edge report how many marks can be visited going strictly right and strictly up between visits.** Put one sequence along the columns and another up the rows. Mark each cell where their symbols agree. This counts the length of a longest common subsequence. Each visit uses one symbol from each sequence, so sharing a row or column is forbidden.

Here are two complete binary grids. A 1 is a mark. A has both marks in one row, so we can visit only one. In B we can visit both.

~~~
         A       B
top     011     001
bottom  000     010
~~~

Supply one pair of units from the west of each row, nothing from the south. A cell keeps its digit. Its job is to carry the incoming pairs onward, intact.

* At a 0, send the first pair east and the second north. One pair alone always goes east, even if it came from below.
* At a 1, turn each pair. A pair from the west goes north and one from the south goes east.

In A the bottom pair goes straight out east. The upper pair turns north at column two. In B the lower pair turns north at column two, where the upper pair also arrives. That 0 sends one pair each way. The eastbound pair immediately turns north at column three.

| Grid | New north exits in pairs | Ordinary north exits in units | Ordinary east exits in units, bottom first |
|---|---|---|---|
| A | 0 1 0 | 1 1 1 | 0 1 |
| B | 0 1 1 | 1 1 1 | 0 1 |

Ordinary carrying pools the digit and incoming units and splits each pair one each way. Even the complete ordinary exit counts together with the number of marks cannot distinguish the two scores. The interiors do differ.

## What changed

Use finite rectangles with exactly these incoming edges. Equality here compares every digit and the specified boundary data. Outgoing edges are recorded separately, with no return. Positions count steps. One may start with settled binary MDN digits as the program. This is a different processor on those grids. An ordinary replacement of a raw pair by two separated units need not even give admissible inputs.

Each edge carries at most one pair by induction. Every unit is accounted for. At a 0 the east output for two incoming pairs is one pair, although each alone would send one there. Hence superposition fails. Arrival order does not affect counts and no waiting is required. Direction matters at a 1. The two directions receive different treatment at a 0.

## Why it works

Proof here, unreviewed. For the rectangle ending at one cell let D be its best chain length. Let L, B and C be the scores after deleting the right column, the top row or both, respectively. Empty rectangles score zero. The local digit is m. Then

    D = max(L, B, C + m).

A chain using the corner can append it to a chain in the smaller rectangle when marked. A chain avoiding it cannot use both the right column and the top row. Each extra row or column improves a score by at most one.

The incoming west and south pair bits are x = 1 − (L − C) and y = B − C. These formulas give the prescribed outer inputs. The outgoing east and north bits must therefore be

    1 − (D − B), D − L.

Substitution gives (max(x,y), min(x,y)) at zero and (y,x) at one, exactly our rule. Induction proves the formulas. Summing north bits through column j telescopes to the score for the first j columns. The kth north pair from the left therefore marks the earliest possible final column of any k-visit chain.

## One pass for many rectangles

Label each west pair with its row number from 1 at the bottom. Empty edges have label 0. At a 0 send the larger label east and the smaller north. At a 1 turn both as before. For labels, wait for both ports including explicit empties.

Count north labels greater than k through column j. This answers the same question for **all rows above k and the first j columns**. Thresholding labels commutes with sorting and turning. It removes the bottom k inputs, leaving those rows entirely empty of pairs. For B the north labels are 0,1,2. Ignoring the first row leaves one visit, in column three.

The strongest objection is that this is a comparator circuit programmed by a grid. Pairing units is dispensable. The prefix recurrence and comparator viewpoint belong to classical sequence comparison, with semi-local LCS networks the obvious comparator. No claim of novelty or speedup. The specific comparison here concerns the information visible on the carry boundary.

## Reproduce

Run `python3 -B brainstorming/nonlinear-transport/wild/check.py` from the root. Append `build/nonlinear-swarm/native` if available to check both ordinary residual reconstructions against the C++ engine. Both passed locally. Direct chain enumeration checked all suffix and prefix queries on every 2 by 3, 3 by 4 and 4 by 3 mask, 8,256 grids in total.

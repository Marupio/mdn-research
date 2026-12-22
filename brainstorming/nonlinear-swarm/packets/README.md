# Can a cell remember where a carry came from?

**A cell can route pairs differently and still ignore arrival order if it can wait with a mixed pair.** If each pair must leave immediately and the cell treats the axes symmetrically, even unlimited memory cannot change the ordinary split.

Take the three cells at unity, X and Y. X and Y name steps on the grid. Inject units at unity labelled by their incoming direction. An outgoing X step becomes an X arrival at its destination, likewise Y. Start each cell empty. Here's the rule.

* Keep one unmatched unit per direction. When another of that direction comes, send the pair straight ahead. On the next pair of that direction, send one each way. Alternate forever, independently for each direction.
* Keep a mixed pair available for matching until the experiment ends. At the end, close cells from lower to higher total degree. A closing cell scatters any remaining mixed pair one each way. Deliver those units before closing their destinations.

Try X,Y,X. After the first two arrivals both units wait. The third releases two X units and leaves Y. Starting with X,X,Y releases the same two units earlier. Scattering X,Y immediately would have lost the chance to send two X units.

## One observable

Count units crossing each edge to the next layer outside our three cells. Keep both edges into XY distinct. Here are **closed** results, with labels supplied at unity only.

| Inputs | From unity toward X,Y | Digits at unity,X,Y | Exits X→X², X→XY, Y→XY, Y→Y² |
|---|---|---|---|
| X,X,X,X | 3,1 | 0,1,1 | 2,0,0,0 |
| X,X,Y,Y | 2,2 | 0,0,0 | 2,0,0,2 |

In the first row the first X pair goes straight and the second splits. The cell at X receives three, forwards two straight and keeps one. The cell at Y receives one and keeps it. Even the interior digits distinguish the rows. Also, sending four X units together produces (3,1), whereas doubling the output from a fresh cell with two gives (4,0). Keeping the rotor between batches supplies exactly the missing information.

## Which object settles?

Use a finite triangle of cells (i,j) with i,j nonnegative and i+j at most D. Prescribe finite nonnegative X,Y injection counts at each site. All other incoming edges supply zero. Record all departing edge counts, including those crossing the cutoff. There is no return from outside.

**Live settlement** runs until no deliveries are in transit. Each cell keeps two leftover bits and two bits recording which way to send the next matching pair on each channel. The displayed digit is the parity of the sum of the leftovers. A displayed zero can hide two units. The whole state and the exiting counts can be continued with more batches.

**Closed settlement** additionally performs the final sweep above. Each cell now has at most one leftover, so its digit counts everything physically retained. Record any remaining direction and the rotor bits for audit. The closed result cannot in general be continued as if no closure happened. Close after X,Y and then add X to see why.

## Proofs here, unreviewed

For a cell with a and b cumulative arrivals from a fresh start, write a=2k+r, b=2l+s with r,s binary. Its live output counts are

    E = 2k − floor(k/2) + floor(l/2)
    N = 2l − floor(l/2) + floor(k/2).

Each second matching pair diverts one unit. Its state is (r,s,k mod 2,l mod 2). For closure **use the final arrivals including earlier closures**, add rs to both outgoing counts and subtract rs from each leftover. The formulas depend only on counts. Induct up the layers to fix every input, state and edge count independently of order. Each unit advances at most D+1 steps, so finite deliveries terminate. All units are either stored or have crossed the cutoff.

**Eager obstruction.** Suppose each arrival leaves the parity digit, all other units have already departed, emissions cannot be retracted, and cumulative edge counts depend only on incoming counts. Auxiliary control memory is unrestricted. At total 2k+1 no output can occur on the last arrival. Thus for every a+b=2k the output after (a,b) equals that after (a+1,b−1) whenever b>0, since both can lead to (a+1,b). Chaining removes all dependence on direction at that total. Axis symmetry from a symmetric initial state now forces (k,k), also at the next odd total. Without symmetry one can vary the split with k. With only a parity digit and a fixed transition per input there is no clock for k, so every pair repeats the same split.

**Sharp waiting cost for this gate.** After X,Y either arrival X or Y might come next. The specified live outputs after X,X,Y and X,Y,Y are (2,0) and (0,2), respectively. Their only common nonnegative prefix is (0,0). Both units must wait. The construction never holds more than two after processing an arrival.

**Strongest objection.** The live machine consists of two independent channels. They genuinely interact only at closure. This gives a nonlinear response to incoming counts, but it is arithmetic on decorated inputs with extra state. The two rows above are identical as unlabelled input piles. Thus the rule does not descend to ordinary MDN equality. The order argument is the elementary directed case of the abelian networks framework of Bond and Levine (see [the project's comparison](../../../research/carry_geometry/README.md)). No priority claim.

## Finite check

Run `python3 brainstorming/nonlinear-swarm/packets/check.py` from the project root. A bit-by-bit simulator agrees with the count formulas for all 8,191 live words of length 0 through 12. On 200 seeded trials of 35 injections across the first six sites of a 15-cell triangle it checks live batches, final closure, every state and edge, and unit conservation. The ordinary MDN engine has no such labelled channels.

# Research log · 17 December 2026

- Start with the existing forward window sweep on (1, X²) and (1, X² + XY). Both pass layers 0 to 3. Their finite errors are X⁴ and (X² + XY)². Keep every outgoing term.
- Check finite multiplication in the C++ library. Decide whether either window can be continued. Look for an exact layer criterion and try to break it by enumeration.
- Investigate what complex multiplication and a change of dimension do. Explore how much of the circle can be inferred from missing digits. Separate conventions about infinity from facts about finite grids.
- Leave a readable experiment, the argument, checks and limitations. No edits to previous studies, commits or publication.

## First checks

- The C++ library returned the complete two finite squared radii. Adding X³ + X²Y to A of the second pair removed the discrepancy at layer 4. All 11 subsequent native comparisons passed both elimination and the sweep.
- In the 4,096 three-layer binary pairs, 256 pass, 32 pass the next layer, and just 16 reach layer 4 inclusive. Matched squares after eliminating the first axis at depths through 5 in the plane and 3 in space. The exact sets of reachable prefixes agreed with the proposed deadlines.
- Derived a second result about the rotation with parameter XY. Every signed one-direction reading admits two successive halvings, yet the grid admits none. Tested the factorial bound on 12 products. Next verify the inverse reading rule and present the examples.

## Closing record

- Found the exact deadline, the count of genuine prefixes, the angle law and the first response on layer 2r−1. The 2D and 3D prefix checks are exhaustive through the stated depths. The proofs cover the infinite statements.
- The one-direction inverse passed 1,242 cases. A linear observer with r directions can first miss a halving obstruction at degree 2^r−1 for r at least 2. Computed exact ranks for 3→2, 4→2 and 4→3. Nonlinear readings into two directions suffice in principle.
- Checked both XY sequences through n = 14 with their complete finite error terms, and the first differing layers n+1 and n+3. The simultaneous interpolation result has an argument only.
- All scripts ran from the checkout root. The four existing forward-window tests passed. The local HTML experiments ran in Chromium at widths 1,250 and 390, including both branches, repairs, eight factors, the doubling transitions and the two real limits. The temporary browser harness and previews are under build/binary-circle.
- Start at README.md or circle.html. Full numerical output is in checks.txt. Independent review and priority are open. A natural next question concerns the cost of detecting a hidden half with bounded nonlinear readings, at the end of observers.md. No decision needed. No library changes, commits or remote actions.

## Looking at the whole circle

Start with [What does one dot hide?](shape.html) and [the illustrated explanation](shape.md). The four allowed three-bit patterns form a tetrahedron in the digit picture. Actual MDN squared chords distinguish the three edges at each corner. There is a short proof that the entire binary forward circle has no equilateral triangle with three distinct points under that squared-distance test.

The [new checks](shape-checks.txt) cover 8,128 pairs of four-layer representatives and six native edge calculations. Chromium checks exercised the grids, camera, group counts and edge selector at widths 330, 390, 760 and 1,240. The older experiment links to the new explanation. Project instructions and a reusable exploration prompt live in AGENTS.md and brainstorming/gentle-breeze.md at the checkout root. No commit or remote change.

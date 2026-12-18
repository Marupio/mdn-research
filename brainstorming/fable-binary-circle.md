Fable, I'd like a fresh mathematical perspective on my MDN unit circle.
Please form your own view before reading Astra's conclusions. Start with one
calculation I can check by hand, tell me what surprised you, and challenge
the framing if you think I've chosen the wrong question.

Each point consists of **two entire grids** A and B satisfying A² + B² = 1.
For this experiment each grid is binary, with a unity cell and two forward
steps X and Y. Two units at any cell carry one unit to each forward
neighbour, so 2 = X + Y. Products use convolution and carrying. Keep the
whole grid and every finite remainder. Give neither step a scalar value.

A depth n camera sees cells (i,j) with i+j < n in both grids. One dot groups
all exact points agreeing there. An infinite grid is the compatible sequence
of its settled windows. Only prefixes extendible to actual solutions count.

Start at (1,0). Apply the same turn (A,B) → (AC−BD, AD+BC) repeatedly.
D has just the two ones X² + XY, the word 110 read from the X end. Choose
C² + D² = 1 with C agreeing with +1 on the first two diagonals. Then
try (0,1) as the starting point, keeping the button unchanged.

* Why are some dots never visited? What changes when we sharpen the camera?
* Compare the full squared chord (A−A′)² + (B−B′)² with a proposed real
  ruler that gives distinct points distance 2^(−r) when they first differ
  on layer r, counting unity as layer 0. What information or symmetry does
  each preserve? Do two visible dots even have a unique squared chord?
* What geometry would you draw? Is there a more revealing experiment?
  Please separate proof, finite checks, choices and speculation.

If you have the mdn-research checkout, work read-only from the repository
root. Read AGENTS.md and research/TASTE.md
first. Once you've made an independent prediction, compare it critically
with research/binary_circle/{orbit.md,motion.md,chords.md} and the
experiment in orbit.html. Use the local files, including uncommitted work.
Report disagreements and uncertainties directly to me.

# Checks and limits of the swarm

[Start with one digit](README.md)

Four independent scouts took the alphabet, Euclid, the oscillator and spatial locality. I kept [a separate prediction](prediction.md) and developed the whole-grid turn and radix test. A fifth agent received statements of the turn, alphabet and triangle claims without the arguments and derived independent proofs. This was a short run using the session's own agent slots. No separate model service was called. I did not have a per-agent quota meter or dollar estimate. No claim is made about the relative abilities of different models.

## What changed under attack

* I expected decimal trouble at the origin. In fact 3²+1 is ten. The decimal turn works, with the mirror condition lost. The reviewer also pointed out that for the symmetry obstruction one needs only the origin cutoff.
* A first argument for the two extra binary symbols tracked clearing of the outer edges. The row itself grows, so that alone was insufficient. The scout and reviewer independently chose a priority component and shrank the set attaining its maximum. The reviewer supplied the [extension to several channels](alphabets.md). I checked the proof for arbitrary k and added the other-radix construction.
* Would a better choice of J avoid sending information across a whole layer? The locality scout answered this stronger question without assuming diagonal symmetry. I checked the degree argument including the intermediate degree bound, the two simultaneous polynomial factors and the highest derivative of the square. The radius-one rank test checks only the linear constraints. The proof covers every radius. No sharpness claim.
* The primitive-triple statement needs permission to exchange the legs and change signs. For example a fixed signed convention would miss (3,4,−5). No common factor is weaker than generating the unit ideal. A blank origin already rules out the latter.
* The oscillator obeys a prescribed time-dependent schedule. Repeating a four-tick schedule that returns all states is weaker than squaring a single operation to negation. I checked its two matrix columns and the doubling argument.

## What was already known

The pair rotation is standard complex arithmetic. The project already rotates [encoded vectors](../../research/vector_circle/PROOFS.md) and [pairs of grids](../../research/binary_circle/rotations.md). The [symmetric decomposition](../../research/symmetric_structure/README.md) supplies the two components used here. A [mirror turn](../../research/mirror_circle/README.md) multiplies by a grid whose mirror is its inverse. That requirement differs from this additive map. The extra questions here concern a single whole grid, preservation of every cutoff, the cost in positions and the digit alphabet.

For conventional simultaneous signed binary expansions see [Heuberger, Katti, Prodinger and Ruan](https://www.math.tugraz.at/~cheub/publications/alg1.pdf). The two-parent termination step is particular to the present carry. [Frisch and Vaserstein, remark on p. 2](https://arxiv.org/pdf/0706.0290#page=2) use factorisation of integer polynomial triples in studying parametrisations. The specific question here concerns when their grid digits first appear. For background on divided powers in differential operators see [Traves, §2](https://www.usna.edu/Users/math/traves/_files/documents/INGO2003talk.pdf#page=3). These are comparisons, not a survey or evidence of priority.

## Reproduce from the checkout root

Python 3 with assertions enabled. Only the locality and Pythagorean checks require SymPy.

~~~sh
dir=brainstorming/imaginary-swarm
python3 -B "$dir/check.py"
python3 -B "$dir/phases/check.py"
python3 -B "$dir/alphabets.py"
python3 -B "$dir/locality/check.py"
python3 -B "$dir/pythagoras/check.py"
python3 -B "$dir/oscillator/check.py"
~~~

With the existing local C++ library build, the independent digit implementation runs as follows.

~~~sh
mkdir -p build/imaginary-swarm
c++ -std=c++17 -O2 -Ilibrary/include brainstorming/imaginary-swarm/native.cpp \
  -Lbuild/qt-foundations/lib -Wl,-rpath,"$PWD/build/qt-foundations/lib" \
  -lmdn -o build/imaginary-swarm/native
build/imaginary-swarm/native
~~~

| Test | Observed |
|---|---|
| Whole-row recurrence with the other axis eliminated | All 91 single cells through layer 12 for each of 23 admissible (base, residue) pairs through base 50. Tested square and window inclusion, plus agreement with the signed binary rule in base two |
| Direct two-axis signed sweeps | All 1,024 standard four-layer displays. First occupied layer transposed, second turn gave negation, fourth restored input. Checked each finite boundary by whole polynomial equality |
| Native signed MDN arithmetic | Y² example, two-turn cancellation and translated carry checks on 136 cells through layer 15. First test caught a displaced correction strip in the C++ translation, corrected before the full run |
| Complex alphabets | 37 of 64 binary classes through layer one available with pure digits. Full settlement and exact comparison of both channels on 121 origin inputs and 40 seeded tiles per alphabet. Six binary choices and radices 3, 4, 5 and 10, giving 1,610 checks |
| Locality | Radius one, cumulative linear dimensions 3, 7, 10, 12, 13 then constant to degree ten |
| Euclid | 729 parameter pairs and primitive examples first appearing on layers 0 through 17 |
| Oscillator | All schedules at depths one and two, the opposite-pair family at three, fixed X first periods through depth ten |

The finite checks provide evidence and exercise implementations. Universal claims rely on the arguments in the notes. No files in the existing research studies were changed.

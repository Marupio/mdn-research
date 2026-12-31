# Checks for the XY walk

[Start with one step](interior.md) · [Reading a clock](interior_reading.md) ·
[Forward corrections](interior_repair.md) · [Symmetric controls](interior_buttons.md) ·
[The mirror circle](interior_mirror.md)

The proofs in these notes are drafts. Three AI reviewers independently
checked different parts of the work. External mathematical review and
historical priority remain open.
The circle has two grid coordinates, binary forward carry $2=X+Y$ and a
fixed additive half-angle rate within each experiment.

## What was counted

Take layers 0 to 5 of time, one step for each occupied cell and no
further steps. All $2^{21}=2{,}097{,}152$ words count once, including
the empty word and both orientations of each asymmetric word. Compare
each walk to its transpose at **fixed rate**. Measure each squared
chord to the ordinary clock at the same step count. These are the
first different layers, beginning at unity as 0.

| At 110 | At Y times 110 minus 0110 | Number of words |
|---:|---:|---:|
| 6 | 14 | 524,288 |
| 7 | 15 | 524,288 |
| 8 | 16 | 528,128 |
| 9 | 17 | 294,876 |
| 10 | 18 | 148,248 |
| 11 | 19 | 50,424 |
| 12 | 20 | 15,960 |
| 13 | 21 | 3,968 |
| 14 | 22 | 776 |
| 15 | 23 | 88 |
| Same point | Same point | 4,096 |
| Distinct points, opposite offsets | Distinct points, opposite offsets | 2,012 |

The last two rows use the algebraic test for exact equality. Direct
measurements agree to the cutoffs. At 110 the first eight layers alone
leave 1,048,576 apparent ties. The shift of eight layers follows from
the rate changing from first layer 1 to first layer 5.

The screen route measures the two coordinate differences directly.
For eight squared-distance layers it suffices to retain four layers
of the A difference and five of the B difference. The original
differences start no earlier than 3 and 2, respectively. On squaring,
the cross terms with the omitted tails therefore begin at 8 or later,
as do the squared tails. This reduced the native computation to 64
distinct pairs of inputs. Every direct eight-layer measurement was
also compared to a second engine using coefficients after eliminating Y,
with 16 layers at 110. The second engine was run at 24 layers for the
slower rate.

## Two extra checks on the interpretation

A linear or quadratic coefficient of zero cannot guarantee a tie.
For instance $XY+Y^2+X^3Y=3-2J^3-J^4$. The first two readings vanish,
but the squared distances to three ordinary ticks split on layer 7.
More generally multiply an offset by $J^{2m}$. All powers below
$2m$ disappear from the offset. The first mirror split stays at the
same layer with the same mask because this multiplier is symmetric
and has unity digit 1. Any such finite signed offset of zero total
coefficient sum in X,Y can be made into a forward time by adding
enough ordinary ticks. For each negative copy of a cell of degree d,
$2^d$ ticks supply the whole Pascal row, which contains that cell.
The ticks used also advance the reference by the same amount.

The change of rate gives a separate prediction. Apply the same change
to both endpoints, keeping their times fixed. Write the new rate as
$\lambda$ times the old one. Both rates have a common X factor and
the old rate after cancelling X is invertible. The new multiplier
begins on layer 4. Put $D=4u$ for an old squared chord and H for
its relative half-angle. Then

$$u=H^2-H^4/3+\text{terms on layers 6 and above}.$$

This follows by expanding $2-2\cos(2H)$. After cancelling 4 the
coefficients have odd denominators. Thus $H^2=u+u^2/3$ through layer 5,
and the new distance through layer 15 is

$$D_{\rm new}=4\lambda^2(u+u^2/3)\pmod{\text{layers 16 and above}}.$$

Eight layers of D suffice because cancelling 4 loses two layers and
multiplying by $4\lambda^2$ adds ten. The 2,097,152 words produced
20 distinct old readings. Each predicted value matched the deeper
calculation for every word that had that reading. The two calculations
share the rate derivation. Omitting the quadratic term changed
1,048,576 answers.

## Reading a fixed reference

Here the reference is fixed for all words, a different experiment from
the step-count comparison above. With one 110 press as reference we
counted 20, 276, 8,392 and 530,504 different squared chords at 8, 9,
10 and 11 distance layers respectively. One 011 press instead gave
2,097,152 distinct readings at 11 layers. For the mixed rate, use
multipliers $1,-2,3,-1$ on 110, 011, 0110 and 00110 respectively. North
recovered all 2,097,152 words at nine layers. The reference at one
mixed-rate tick recovered all 262,144 words with the first two time
layers empty at eleven layers. Eight point layers suffice in these
tests because omitted coordinate terms first affect the squared
distance at layer 9 for north and at layer 11 for either on-branch
reference.

## Review findings

Two reviewers reproduced all rows of the six-layer table using separate
counting calculations. One also used direct power series and signed
carries outside the project code to check one pair at every split layer
at both rates. The symmetry reviewer confirmed the mirror clock
construction and used a different test for forward corrections to
recover the maxima 8, 22 and 52 at depths 4, 5 and 6.

The review caught an exception to a shortcut. At the 011 reference,
the X and Y changes on time layer 1 give different patterns. We added
a native check of both and documented the special decoding rule.
The notes now specify which results require a nonzero rate, a known
compass branch or the complete distance. The reviewers checked samples
and the existing logs. They did not repeat the full sweeps.

## Reproduction

From the checkout root enter the experiment folder. Keep Python
assertions enabled. Python and Node are sufficient unless supplying
the [optional native probe](README.md#reproduce).

~~~sh
cd research/binary_circle
python3 -m interior_checks.verify
python3 interior_repair.py
python3 interior_buttons.py --layers 5 --all
python3 interior_buttons.py --layers 8
python3 -m interior_checks.bridge --depth 6
python3 -m interior_checks.decode
python3 -m interior_checks.decode --mixed
python3 -m interior_checks.decode --swapped
~~~

The quick check compares 15 extrapolated points at four rates. At
the slowest rate only one of those points differs visibly from home
at eight layers. At each of 110 and the mixed rate it checks 504 masks,
10,400 distance identities and 2,048 repetitions. At the default 16
layers both sides of 704 identities vanish, and 64 repetitions per
rate have their first predicted split beyond the cutoff.

The full button test recovered 1,048,576 settings at seven point layers.
Generating points and predicting prefixes use the same Python composition
routine. Eight direct JavaScript targets provide a separate comparison,
also run at eight layers. The mirror test covered all 32,768 positive
branch prefixes at eight layers.

The following optional commands reproduce the larger experiments.
Allow minutes per full sweep. The output file must be new. Omit
the native option if the binary has not been built.

~~~sh
work=$(mktemp -d)
python3 -m interior_checks.verify --native ../../build/binary-circle/native
python3 -m interior_checks.screen --depth 6 --native ../../build/binary-circle/native --output "$work/chords.bin"
python3 -m interior_checks.audit --depth 6 --screen "$work/chords.bin"
MDN_AUDIT_LAYERS=24 python3 -m interior_checks.transfer --depth 6 "$work/chords.bin"
python3 -m interior_checks.decode --depth 6 --mixed
python3 -m interior_checks.decode --depth 6 --swapped
python3 interior_buttons.py --layers 7 --all
python3 -m interior_checks.bridge --depth 8
~~~

The large measurements were made during development. After sharing
the stream and decoder routines across checks, a second run exercised
the packaged commands through five time layers, six point layers for
the exhaustive controls and seven point layers for the mirror test.
The full change-of-rate run used the packaged code.

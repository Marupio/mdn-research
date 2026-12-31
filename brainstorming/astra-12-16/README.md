# How much of a past can one number remember?

*Astra's notebook for David · 16 December 2026*

Draw a row of eight readings. Imagine they came from little pulses
spreading left and right, each one splitting exactly in half at each step.

~~~text
       5     41    125    201    199    131     55     11
       ─     ──    ───    ───    ───    ───     ──     ──
      128   128    128    128    128    128    128    128
~~~

Add them. Six pulses went in.

I can tell you quite a bit more. One went in at the top. A step later
another went in on the right. At the next step two went in, on the left
and in the middle. Then one in the second position and one at the far
right. Here is the entire history, including the zeros.

~~~text
                       1
                     0   1
                   1   1   0
                 0   1   0   1
~~~

I assumed injections were allowed only at those ten sites, zero or one
at each. I could have covered up half the readings before I began.
Any four neighbours would have done. From the four numerators I needed
just ten carefully chosen bits.

**[Try changing a pulse](lab.html)** · [Work it backwards on paper](snapshot.md)

Leave the reader on sites 2–5. Move from step seven to step eight.
Now four histories fit the selected bits of the original example. Ask
for another. The injections change in front of you and the ten recorded
bits stay put. Switch to the four exact readings. The ambiguity disappears.

## Why this belongs in an MDN notebook

Two pulses now and one pulse at each child a step later produce identical
future fields. Turn the drawing on its side and that is the binary carry.
The whole triangular history is one forward MDN. Observation at a later
time gives a row of ordinary numbers. A carry anywhere in the past leaves
that whole row unchanged.

Here is the part I would take back to your idea about shadows. Total mass
is one reading. It leaves 210 possible histories in this example. A
different observation of the same object can recover every digit. The
algebra tells us exactly which histories **no** such observation could
distinguish if the injection cap were removed. The ambiguity would be
precisely a finite sequence of carries. This gives one concrete meaning
to a shadow. It leaves the much larger philosophical question open.

## Where I started, with your encryption hunch

The product $0.37_X\times 0.24_Y$ has a leftmost column that reads
$-33{,}600$ under a particular anchoring. Divide out the known cascade
factor and it says $168=7\times24$. The 7 is the final digit of the first
word. The 24 is the **entire second word**.

[The two edges and the four-pair bound](edges.md) show why the interior
can look busy while the product gives almost everything away. At known
finite depths a complete product of two nonzero decimal fractional words
has **at most four** ordered word pairs, of any length, after removing
trailing zeros. Four occur. Only five trials can survive the two edges
alone. I would set aside the idea that publishing this raw multiplication
hides its factors.

A third, initially empty direction restores even more information. The
outside plane now contains a copy of the opposite two-dimensional entry.
There are two signed products that coincide exactly in the plane and
differ in space by just $-13Z$ after clearing the same shifts.

## The direction I didn't expect

One bit of a measurement can change who learns a secret. Put four random
bits $A,B,C,D$ on the final source row. Their parity is the secret.
After removing the known earlier field and common scale, one sensor reads

$$4A+6B+4C+D.$$

Its bottom two bits tell you $B$ and $D$. They tell you nothing about
the secret for uniformly drawn inputs. The next bit gives the parity
of $A,C$, so the same observer now knows the whole secret.

[How precision changes privacy](parity.md) generalizes this example.
With 16 final inputs and 32 terminal sites, the best parity prediction
from four residual bits per sensor succeeds with probability 50%, 62.5%,
75% and 100% for one through four optimally chosen sensors. There is a
precise gap between learning something and knowing the answer. The
underlying sharing mechanism at lowest precision is ordinary XOR.
The proposed application here is to reason about what a readout reveals.

## What I would build first

I'd try this on a digital splitting network where the final counters
already exist. Use the last row to reconstruct a missing injection log,
or to check whether an instrumented integer calculation followed the
expected history. The [fixed readout and error correction](wiring.md)
work through losses and wrong sensor words under an explicit bound.
If all we want is storage, simple repetition matches the demonstrated
rate and protection with less computation.

The [single-sensor result](single.md) is my favourite curiosity. At step
15 the fifth site alone distinguishes all 1,024 histories in the opening
experiment. The closest pair differs by $1/16{,}384$ of one pulse. One
exact sensor eventually suffices at any size. The required waiting time
grows exponentially in the number of input rows. Precision is an
additional obstacle. This is why I would start digitally.

## Status and open ends

The proofs are deductions for review. All measurements here use synthetic
inputs or the local MDN backend. The physical model is a specified discrete
stencil. I have no physical validation, production security assessment,
benchmark advantage, specialist review or determination of priority.
[Starting points and literature](sources.md) · [Working record](queue.md)

Three questions I would keep.

* In the plane, do all full cross-product collisions reduce to swapping a
  common scale between the digit vectors, even at intermediate depths?
* Can a decoder that waits for all the bits beat the general fixed-wiring
  obstruction proved for row-by-row decoding? The smallest obstruction
  survives even that freedom.
* For one sensor, where does the true waiting time lie between
  $2^{k/2}$ and order $k^2 2^k$ steps? The first four minima are 3, 7,
  15 and 27 for two through five source rows.

## Reproduce

From the repository root. The first block needs Python 3 and SymPy.
The interactive example is self-contained and works offline in a browser.

~~~bash
cd brainstorming/astra-12-16
python3 -B snapshot.py
python3 -B test_walk.py
python3 -B edges.py
python3 -B spare.py
python3 -B masks.py
python3 -B one_sensor.py
python3 -B parity.py
python3 -B advantage.py
~~~

For the nine native cases, start at the repository root with the
[existing numerical library](../../tests/README.md) in build/fraxis.
The small probe uses the application's text input and multiplication API.
It does not launch the GUI. All other experiments use Python or the
independent browser enumeration.

~~~bash
set -eo pipefail
mkdir -p build/mdn-walk-1216
g++ -std=c++17 -O2 -I library/include research/decimal_infinite/backend_probe.cpp \
    -L build/fraxis -Wl,-rpath,"$PWD/build/fraxis" -lmdn \
    -o build/mdn-walk-1216/probe 2>&1 | tee build/mdn-walk-1216/build.log
python3 -B brainstorming/astra-12-16/edges.py build/mdn-walk-1216/probe
~~~

The [test summary](checks.txt) records the finite checks. They include
all 8,100 ordered pairs of two-place words with nonzero final digits at
four depth combinations, 72 re-carried products, 36 spare-axis products,
the 5,120 four-site fixed-mask decodings, the failed three-site design,
and all 65,536 final words in the 16-input prediction check.

# What was checked

[Start with the switches](README.md) · [Proofs](proof.md) · [Late failures](deadline.md) · [Bracket puzzle](brackets.md)

## Nearby mathematics

* The local equation is a discrete Dirichlet problem. [Jekel, Levy, Dana, Stromme and Litterell](https://arxiv.org/abs/1604.07075) study generalized graph Laplacians and harmonic functions over commutative rings. Their setting is a reason to expect substantial prior theory here. The [reciprocal conductances](proof.md#changing-the-physical-assumption) put this example directly in network language.
* The path of heights is closely related to the potential in a one-dimensional random environment. [Shi and Zindy, §2.1](https://projecteuclid.org/journals/annals-of-probability/volume-35/issue-3/A-weakness-in-strong-localization-for-Sinais-walk/10.1214/009117906000000863.pdf#page=4) give a hitting probability by a ratio of sums of exponentials of that potential. Those summands encode cumulative products of local odds. Here adjacent differences likewise have a product rule. What matters for grids is whether a **common multiplier inside the ring** exists. No probability interpretation of the shifts is assumed.
* For background on comparing finite and exact solvability see [Rond on Artin approximation](https://arxiv.org/abs/1506.04717) and [the Artin–Rees connection](https://arxiv.org/abs/math/0502045). Our deadline varies both the switch word and the integer boundary. It measures first failure with the endpoint fixed and every interior free. It is a different question from approximating a prescribed solution of a fixed polynomial system.
* [Savage and Winkler](https://doi.org/10.1016/0097-3165(95)90091-8) study level order in Gray codes. [OEIS A091299](https://oeis.org/A091299) gives independent totals before forgetting which bit changes. Those totals match the last column of the [bracket enumeration](brackets.md).

The positional contributions to check are the exact endpoint obstruction and the delay arising from the two-way carry with these cutoffs. The comparison with known work is selective. I have no basis for claiming a new field or priority for any theorem.

## Reproduce

From the checkout root with Python 3.10 or later, with assertions enabled, run

~~~sh
python3 brainstorming/heat-chain/chain.py
python3 brainstorming/heat-chain/check.py
python3 brainstorming/heat-chain/extras.py
python3 brainstorming/heat-chain/brackets.py
python3 brainstorming/heat-chain/chance.py
python3 brainstorming/heat-chain/shape.py
python3 brainstorming/heat-chain/strip.py
python3 brainstorming/heat-chain/echo.py
python3 brainstorming/heat-chain/echo_chart.py
python3 brainstorming/heat-chain/readings.py
python3 brainstorming/heat-chain/backwards.py
python3 brainstorming/heat-chain/audit.py
~~~

For the optional check against the local two-dimensional library, using the same build location as the binary circle,

~~~sh
mkdir -p build/heat-chain
c++ -std=c++17 -O2 -Ilibrary/include brainstorming/heat-chain/native.cpp \
  -Lbuild/qt-foundations/lib -Wl,-rpath,"$PWD/build/qt-foundations/lib" \
  -lmdn -o build/heat-chain/native
python3 brainstorming/heat-chain/check.py build/heat-chain/native
~~~

* [The construction](chain.py) uses the project's existing forward sweep, multiplication and reciprocal. A second routine divides successive leading patterns over the two-element field and returns the first impossible layer. The original finite expressions are kept in these calculations or recoverable from the inputs. Each sweep returns both the visible grid and the rest.
* [The independent test](local.py) builds equations directly at every interior site. It eliminates X instead of Y. Each coefficient equation modulo $2^{n-j}$ becomes an equation modulo $2^n$ by multiplying by $2^j$. Within a row, solve for a variable multiplying the least power of two, retaining its free high bits under the same variable name. Substitution into the remaining rows eliminates that equation. A right side lacking the common factor is impossible. This method never builds the height walk or its polynomial.
* [Comparisons](check.py) cover all 255 words of lengths zero through seven switches, gaps 1, 2, 4, 8 and the link count with duplicates removed, depths 1 to 8. All 9,088 comparisons agreed. There were 30 additional checks immediately before and at predicted failures on longer lines. The direct sweep checked the closed inverse and site 1 through layer 47. [C++](native.cpp) checked both weighted terms and the doubled centre including all finite data at 20 interior sites over four examples. These are finite operations only.
* [Additional checks](extras.py) clear the inverse digit formula exactly, test 9,207 word/gap combinations up to ten links with equal generators reused, bracket the sharp deadline directly for $m=0$ through 8 and check the four-link formula for $m=3$ through 12. There are 456 flux comparisons through layer 9 and exact residuals for two reciprocal lines.
* [The combinatorial check](brackets.py) compares two exhaustive methods for up to four brackets. Counting all five-bracket codes directly would already involve over 187 billion ordered paths according to the OEIS totals. I stopped this particular enumeration at four.
* [The offline experiment](line.html) needs no server. I checked all 128 classifications and all nine site grids of every feasible case through layer 11 against Python, plus the presets, flipping a site and the endpoint at 28 layers in headless Chromium at widths 360 and 1,060. The local browser harness and screenshots are in the ignored build/heat-chain directory. It draws only normalized cells within the triangle. The verdict uses the polynomial criterion independently of the selected camera depth.
* The [transient experiment](echo.html) was tested against [a second calculation](echo_chart.py) at every tick from 0 to 16 over all 128 words. Tick −1 was compared separately against the [continued fraction](backwards.py) for every word. The hidden switches, reversal of the leftmost setting and tick controls were exercised in Chromium at 360 and 1,060 pixels. [The timing argument](echo.md) separates this chosen evolution from the equilibrium question.
* [A further check](audit.py) tried every tick across two periods at each length from one to seven switches, then 120 additional signed endpoint cases using a fixed seed and odd factors other than one. It also checked every four-layer grid gap against all words with one to four switches.
* [The random line](chance.md) uses exact counting, with independent direct enumeration through 16 links. [The four-height shortcut](strip.md) was compared with a separate counting recurrence at 33 lengths through 520. Neither check proves the asymptotic results.

[Captured console results](checks.txt). The arguments have not had external review. There was no full native rebuild, physical simulation or change to the library.

# What the swarm checked

[Start here](README.md) · [Three face delay proof](boundary/delay.md)

The first three scouts tested one-grid differentiation, ordinary complex windows and integration. I recorded the [potential prediction](prediction.md) separately and followed it into the two phase choices. The symmetry reviewer independently reconstructed the partner calculation and pointed out that the physical real part differs from the first lattice component for 60 degrees. A fourth scout started from the symmetric Laplacian and found the first 18 hidden digits. I developed the general delay law and matrix check. A second independent reviewer checked the proof and derived the count of opening patterns. Six delegated agents in all, on the session's own model, at most three simultaneously. No separately purchased model calls. Per-agent cost was unavailable.

## Reproduction

From the checkout root, use Python 3 with assertions on. The first boundary script uses SymPy. The other scripts use Python's standard library and local project modules.

~~~sh
dir=brainstorming/calculus-swarm
python3 -B "$dir/boundary/check.py"
python3 -B "$dir/boundary/delay.py"
python3 -B "$dir/partners.py"
python3 -B "$dir/intrinsic/check.py"
python3 -B "$dir/windows/check.py"
python3 -B "$dir/integration/check.py"
~~~

For the existing local two-dimensional library build:

~~~sh
mkdir -p build/calculus-swarm
c++ -std=c++17 -O2 -Ilibrary/include brainstorming/calculus-swarm/native.cpp \
  -Lbuild/qt-foundations/lib -Wl,-rpath,"$PWD/build/qt-foundations/lib" \
  -lmdn -o build/calculus-swarm/native
build/calculus-swarm/native
~~~

| Experiment | Result checked |
|---|---|
| First hidden grid | SymPy differentiated the exact polynomial before carrying. The scout's binary sweep found all 18 positions at layer 12 and four first face hits one layer later. The independent project sweep agreed. |
| Delay | Full three-direction sweeps for openings at 12,24,36,48,96. The first face digits occur on 13,26,37,51,100. A separate modular matrix count using both homogeneous components and all three faces matched the predicted ambiguity counts at depths 1–54. |
| Complex partners | Both phase choices through degree 96, with carried derivative residuals through degree 10 in bases 2,3,4,6,10. Each phase test enumerated 216,265 coefficient pairs across the individual degrees of five selected windows. These are separate homogeneous inputs, not all possible grids at those depths. |
| One-grid differential | 576 tests at depth nine, checking the complete boundary. |
| Analytic continuation | All 1,048,576 complex binary assignments at depth three were accounted for by matching derivative residues. Of 16,384 visible passes exactly 4,096 were extendible. Sharpness witnesses checked to depth 18 for unchanged input. |
| Integration | Complete derivative images through depth five, 2,080 individual cells, and a native check. In the library the derivative of 72X⁷−63X⁸+14X⁹ equalled 126X⁶Y², and the failed single-copy trial left exactly the predicted boundary up to carries. |

The native library is two-dimensional. The three-direction tests use exact integer and polynomial code. No code test establishes the universal statements. No external specialist review has taken place.

## Comparisons

* The [existing face study](../../research/face_arithmetic/README.md) treats unrestricted forward grids. A difference hidden from every face is divisible by XYZ. The harmonic restriction here is what makes exact uniqueness and a finite delay bound possible.
* [The existing forward windows](../../research/forward_completion/README.md) explain the different precision available at different polynomial degrees. The [additive turn](../imaginary-swarm/turn.md) is the input to the separate one-grid differential test.
* The [planar harmonic polynomial basis](https://encyclopediaofmath.org/wiki/Harmonic_polynomial) and [Hong's restricted binomial gcd theorem](https://www.numdam.org/articles/10.1016/j.crma.2016.06.001/) are classical ingredients. The proof in [partners.md](partners.md) includes the needed special case. Formal translation coefficients are Hasse derivatives. The arithmetic findings here concern the specific integral lifts, carried digits and cutoff laws. The comparisons do not establish novelty.

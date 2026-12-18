# Astra
"""Build the two native probes and reproduce the figures and tables for the primer."""
import hashlib
import json
from pathlib import Path
import subprocess

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import BoundaryNorm, ListedColormap
from matplotlib.patches import Circle, Rectangle
from mpmath import mp
import numpy as np

from fractals import canonical, decimal_digits, predicted_digit, thirds_digit, x_fraction
from thirds_3d import certified_prefix, finite_cube, third_cube
from typical import display, places_needed

ROOT = Path(__file__).resolve().parents[2]
WORK = ROOT / "build/primer"
LIB = ROOT / "build/fraxis"
INK, TEAL, RUST = "#172d33", "#11686a", "#ad4e30"
COLORS = ["#77321c", "#a64b2b", "#ca825c", "#edd4bd", "#fbfaf7",
          "#c9e4de", "#87bfaf", "#418f85", "#156a6b", "#124a54"]
plt.rcParams.update({"font.size": 10, "axes.labelcolor": INK, "text.color": INK,
                     "pdf.fonttype": 42, "axes.spines.top": False, "axes.spines.right": False})


def compile_probe(name, source):
    """Build against the library used by the desktop application."""
    subprocess.run(["c++", "-std=c++17", "-O2", "-I" + str(ROOT / "library/include"),
                    str(ROOT / source), "-L" + str(LIB), "-Wl,-rpath," + str(LIB),
                    "-lmdn", "-o", str(WORK / name)], check=True, timeout=90)


def native(terms, axis, value, *operation):
    """Enter exact text and preserve each complete raw grid before changing digits."""
    cmd = [str(WORK / "entry"), "10", str(terms - 1), "2", axis, value, *operation]
    record = json.loads(subprocess.check_output(cmd, text=True, timeout=90))
    key = hashlib.sha256(" ".join(cmd[1:]).encode()).hexdigest()[:16]
    (WORK / f"native-{key}.json").write_text(json.dumps({"args": cmd[1:], "grids": record}))
    return {name: canonical({(x, y): d for x, y, d in cells}) for name, cells in record.items()}


def save(fig, name):
    """Write a vector figure under the build directory."""
    fig.savefig(WORK / (name + ".pdf"), bbox_inches="tight", pad_inches=.08)
    plt.close(fig)


def tiles(ax, grid, limits, title):
    """Draw a complete finite display with integer positions and signed digits."""
    lo, hi, bottom, top = limits
    ax.set_aspect("equal")
    for x in range(lo, hi + 1):
        for y in range(bottom, top + 1):
            val = grid.get((x, y), 0)
            color = "#deefeb" if val > 0 else "#f3e3d9" if val < 0 else "white"
            ax.add_patch(Rectangle((x-.5, y-.5), 1, 1, fc=color, ec="#b4c7c6", lw=.65))
            if val:
                ax.text(x, y, str(val).replace("-", "−"), ha="center", va="center",
                        fontsize=15, color=RUST if val < 0 else TEAL)
    ax.set(xlim=(lo-.52, hi+.52), ylim=(bottom-.52, top+.52),
           xticks=range(lo, hi+1), yticks=range(bottom, top+1))
    ax.set_title(title, fontsize=11, loc="left", pad=6)
    ax.tick_params(length=0, labelsize=8)
    for spine in ax.spines.values():
        spine.set_visible(False)


def strip(name, panels, limits):
    """Put related native grids on matched coordinate frames."""
    fig, axes = plt.subplots(1, len(panels), figsize=(7.2, 2.45), layout="constrained")
    for ax, (grid, title) in zip(axes, panels):
        tiles(ax, grid, limits, title)
    save(fig, name)


def elementary():
    """Check complete native integer grids and render them without changing signs."""
    output = subprocess.check_output([WORK / "arithmetic"], text=True)
    (WORK / "integer-grids.txt").write_text(output)
    grids = {}
    for line in output.splitlines():
        name, *entries = line.split()
        cells = [tuple(map(int, entry.split(","))) for entry in entries]
        grids[name] = {(x, y): d for x, y, d in cells if d}
    assert grids["ten"] == {(1, 0): 1, (0, 1): 1}
    assert grids["one"] == grids["undo"] == {(0, 0): 1}
    assert canonical(grids["alternative"]) == grids["one"]
    assert grids["difference"] == {(1, 0): 1, (0, 1): -1}
    assert grids["negative"] == {p: -v for p, v in grids["difference"].items()}
    assert grids["product"] == {(2, 0): 1, (0, 2): -1}
    strip("first-carry", [(grids["nine"], "Start"), (grids["one"], "Add"),
                          (grids["ten"], "After carrying")], (0, 2, 0, 2))
    strip("arithmetic", [(grids["ten"], "First factor"), (grids["difference"], "Second factor"),
                         (grids["product"], "Product")], (0, 2, 0, 2))
    strip("one", [(grids["alternative"], "Before undoing one carry"),
                  (grids["undo"], "After")], (0, 2, 0, 2))


def cascades():
    """Check both fraxes, their endpoint identities and the mixed product."""
    for n in range(1, 11):
        left = native(n, "X", "0.1", "multiply", "X", "10")
        right = native(n, "Y", "0.1", "multiply", "X", "10")
        assert right["left"] == {(y, x): d for (x, y), d in left["left"].items()}
        assert left["left"] == {(-1-r, r): (-1)**r for r in range(n)}
        assert left["result"] == {(0, 0): 1, (-n, n): -(-1)**n}
        assert right["result"] == {(y, x): d for (x, y), d in left["result"].items()}
        grid = native(n, "X", "0.1", "multiply", "Y", "0.1")["result"]
        for k in range(-n + 1, n):
            raw = (-1 if k % 2 else 1) * (n - abs(k))
            assert grid.get((k-1, -k-1), 0) == (raw + 4) % 10 - 4
        if n == 3:
            strip("endpoint", [(left["left"], "Three terms"), (left["result"], "Ten times the entry")],
                  (-3, 0, 0, 3))
            strip("reflection", [(left["left"], "X entry"), (right["left"], "Y entry")],
                  (-3, 2, -3, 2))
    for m in (1, 2, 3):
        digits = [0] * (m - 1) + [1]
        result = native(3, "X", "0." + "".join(map(str, digits)))["left"]
        assert result == canonical(x_fraction(digits, 3))


def pi_digits(places):
    """Truncate pi after the requested places and check with extra precision."""
    with mp.workdps(places + 40):
        prefix = int(mp.pi * 10**places)
    with mp.workdps(places + 80):
        assert prefix == int(mp.pi * 10**places)
    return list(map(int, str(prefix)[1:]))


def fraction_plate():
    """Compare native entries in a common Cartesian window around unity."""
    side, places = 27, 60
    inputs = [(0, decimal_digits(1, 3, places)), (0, decimal_digits(1, 7, places)),
              (3, pi_digits(places))]
    panels = []
    for idx, (integer, digits) in enumerate(inputs):
        grid = native(side, "X", str(integer) + "." + "".join(map(str, digits)))["left"]
        raw = x_fraction(digits, side)
        raw[0, 0] = integer
        assert grid == canonical(raw)
        panel = np.array([[grid.get((x, y), 0) for x in range(-side, 1)] for y in range(side)])
        for y, col in np.ndindex(panel.shape):
            m = side - col - y
            if m <= 0:
                assert panel[y, col] == (integer if y == 0 and col == side else 0)
            elif idx < 2:
                assert panel[y, col] == predicted_digit(1, (3, 7)[idx], m, y)
        panels.append(panel)
    assert list(panels[0][1, -3:-6:-1]) == [-4, 3, 0]
    assert np.count_nonzero(panels[0]) == 216
    assert [grid.get((-i, 0), 0) for i in range(7)] == [3, 1, 4, 2, -4, -1, 3]
    fig, ax = plt.subplots(figsize=(7.2, 4.5), layout="constrained")
    tiles(ax, grid, (-12, 0, 0, 7), "")
    ax.set(xlabel="x", ylabel="y")
    ax.add_patch(Rectangle((-.48, -.48), .96, .96, fc="none", ec=INK, lw=2))
    save(fig, "pi-digits")
    six = native(2, "X", "0.333333")["left"]
    assert [six.get((-m-1, 1), 0) for m in range(6, 0, -1)] == [2, 3, -4, 0, 3, -4]
    short = native(2, "X", "0.333")["left"]
    deeper = native(2, "X", "0.3333")["left"]
    assert short.get((-4, 1), 0) == 1 and deeper.get((-4, 1), 0) == 0
    fig, axes = plt.subplots(1, 3, figsize=(8.8, 3.55), layout="constrained")
    cmap = ListedColormap(COLORS)
    norm = BoundaryNorm(np.arange(-4.5, 6), cmap.N)
    for ax, panel, title in zip(axes, panels, ("One third", "One seventh", "π")):
        im = ax.imshow(panel, origin="lower", cmap=cmap, norm=norm,
                       extent=(-27.5, .5, -.5, 26.5), interpolation="nearest")
        ax.set(xticks=[-27, -18, -9, 0], yticks=[0, 9, 18, 26], xlabel="x",
               xlim=(-27.5, 1.3), ylim=(-1.3, 26.5))
        ax.add_patch(Circle((0, 0), 1.02, fill=False, ec=INK, lw=1.1))
        ax.set_title(title, loc="left")
    axes[0].set_ylabel("y")
    bar = fig.colorbar(im, ax=axes, orientation="horizontal", shrink=.65, aspect=40,
                       pad=.06, ticks=range(-4, 6))
    bar.set_label("Digit after carrying")
    save(fig, "three-streams")
    places = places_needed(1200)
    large = np.asarray(display(pi_digits(places), 1200), dtype=np.int8)
    occupied = int(np.count_nonzero(large))
    assert occupied == 1296001
    for i in range(side):
        assert np.array_equal(panels[-1][i, :side-i], large[i, :side-i][::-1])
    print(f"Density observation: {occupied}/{large.size}, prefix {places} places")


def long_division(side):
    """Divide one by three in columns, retaining the entire final remainder."""
    old = np.zeros(side + 1, dtype=int)
    old[0] = 1
    digits = np.zeros((side, side), dtype=int)
    for d in range(1, side + 1):
        expanded = 10 * old - np.r_[0, old[:-1]]
        quotient, offset = np.divmod(expanded + 1, 3)
        old = offset - 1
        assert quotient[d] == 0
        digits[:, -d] = quotient[:side]
        if d in (1, 3, 9, 27, 81):
            assert np.flatnonzero(old).tolist() == [0, d]
            assert old[0] == 1 and old[d] == -1
        if d in (1, 2, 3, 4, 6, 9):
            print(f"Column {d}: divide {expanded[:d+1]}, keep {quotient[:d+1]}, remainder {old[:d+1]}")
    triple = {(x-side, y): 3 * int(digits[y, x]) for y, x in zip(*np.nonzero(digits))}
    for y in np.flatnonzero(old):
        triple[-side, y] = triple.get((-side, y), 0) + int(old[y])
    assert canonical(triple) == {(0, 0): 1}
    return digits


def division_figures():
    """Check decimal entry against division and render the signed columns at three scales."""
    side = 81
    grid = native(side, "X", "0." + "3" * 120)["left"]
    digits = np.array([[grid.get((x, y), 0) for x in range(-side, 0)] for y in range(side)])
    assert np.array_equal(digits, long_division(side))
    assert np.array_equal(digits[:3, -3:], [[3, 3, 3], [3, -4, 0], [3, 0, 0]])
    assert digits[1, -4] == 0 and digits[3, -6] == -4
    print(f"Long division agrees with decimal entry at all {digits.size:,} sites.")
    for k in range(2, 5):
        n = 3**k
        part = digits[:n, -n:]
        signs = np.sign(part)
        assert np.count_nonzero(part) == 6**k
        assert np.array_equal(signs, np.kron(signs[:n//3, -n//3:], signs[:3, -3:]))
        fig, ax = plt.subplots(figsize=(6.4, 6.4))
        ax.set_aspect("equal")
        ax.axis("off")
        ax.set(xlim=(-n-.55, .65), ylim=(-.65, n-.45))
        if n == 9:
            tiles(ax, grid, (-9, -1, 0, 8), "")
            for t in (-6.5, -3.5):
                ax.vlines(t, -.5, 8.5, colors=INK, linewidth=.95)
                ax.hlines(t+9, -9.5, -.5, colors=INK, linewidth=.95)
            ax.set(xlim=(-9.65, .65), ylim=(-.65, 8.65))
            for x, y in [(-4, 1), (-6, 3)]:
                ax.add_patch(Rectangle((x-.45, y-.45), .9, .9, fill=False, ec=INK, lw=1.8))
            ax.text(-4, 1, "0", ha="center", va="center", color=INK, fontsize=15)
        else:
            for y, x in zip(*np.nonzero(part)):
                color = TEAL if part[y, x] > 0 else RUST
                ax.add_patch(Rectangle((x-n-.46, y-.46), .92, .92, color=color, lw=0))
            block = n // 9
            assert not part[block:2*block, -4*block:-3*block].any()
            ax.add_patch(Rectangle((-4*block-.44, block-.44), block-.12, block-.12,
                                   fill=False, ec=INK, lw=1.15, linestyle=(0, (2, 2))))
        ax.add_patch(Circle((0, 0), .35, facecolor="white", edgecolor=INK, lw=1.2))
        save(fig, f"division-{n}")


def volume():
    """Compare both 3D sweeps digit for digit and mark the worked cell in a slice."""
    side = 81
    cube = finite_cube(side, certified_prefix(side))
    other = np.fromfile(WORK / "independent-cube.bin", dtype=np.uint8).reshape(cube.shape)
    assert np.array_equal(other, cube + 4)
    core, predicted = third_cube(side)
    assert np.array_equal(cube, predicted)
    for i, s in np.ndindex((side, side)):
        assert cube[s, i, 0] == cube[s, 0, i] == thirds_digit(s+1, i)
    print(f"Independent sweep matches study at all {cube.size} digits")
    assert cube[2, 1, 1] == 1 and core[2, 1, 1] == 0
    assert finite_cube(3, 6)[2, 1, 1] == 1
    plot_third(cube[:27, :27, :27], core[:27, :27, :27])
    fig, ax = plt.subplots(figsize=(5.9, 2.55), layout="constrained")
    section = {(-2-s-i, i): int(cube[s, i, 1]) for s in range(9) for i in range(4)}
    tiles(ax, section, (-9, 0, 0, 3), "")
    ax.add_patch(Rectangle((-5.48, .52), .96, .96, fc="none", ec=INK, lw=2.2))
    ax.set_xlabel("x")
    ax.set_ylabel("y")
    save(fig, "interior")


def plot_third(cube, core):
    """Project Cartesian cells orthographically and show two exact horizontal sections."""
    s, y, z = np.nonzero(cube)
    x = -1-s-y-z
    extra = core[s, y, z] == 0
    assert len(x) == 1111 and extra.sum() == 111
    fig = plt.figure(figsize=(9.4, 4.8))
    ax = fig.add_axes([0, 0, .63, 1])
    az, el = np.radians([-41, 23])
    projection = np.array([[-np.sin(az), np.cos(az), 0],
                           [-np.cos(az)*np.sin(el), -np.sin(az)*np.sin(el), np.cos(el)]])
    u, v = projection @ np.array([x, y, z])
    for end, label in zip([(-55, 0, 0), (0, 28, 0), (0, 0, 28)], ["−x", "y", "z"]):
        a, b = projection @ end
        ax.plot([0, a], [0, b], color="#759397", lw=1, zorder=0)
        ax.text(1.07*a, 1.07*b, label, ha="center", va="center", fontsize=13)
    ax.scatter(0, 0, s=45, facecolor="white", edgecolor=INK)
    ax.annotate("(0, 0, 0)", (0, 0), xytext=(0, -16), textcoords="offset points", ha="center")
    ax.set_aspect("equal")
    ax.axis("off")
    for mask, colour, size in [(~extra, TEAL, 6), (extra, "#d75c25", 14)]:
        ax.scatter(u[mask], v[mask], s=size, c=colour, linewidths=0)
    for layer in (0, 1):
        section = fig.add_axes([.69, .56-.49*layer, .30, .38])
        for mask, colour in [(~extra, TEAL), (extra, "#d75c25")]:
            take = (z == layer) & mask
            section.scatter(x[take], y[take], c=colour, marker="s", s=9, linewidths=0)
        section.set(xlim=(-27.5, 1), ylim=(-1, 27), xticks=[-27, -18, -9, 0],
                    yticks=[0, 9, 18, 26], aspect="equal")
        section.tick_params(labelsize=9, length=2)
        section.set_title(f"z = {layer}", loc="right", y=.79, pad=0)
        section.set_ylabel("y", rotation=0, labelpad=7)
        section.set_xlabel("x", loc="right", labelpad=-10)
        section.xaxis.set_label_coords(1.10, -.03)
        if layer == 0:
            section.add_patch(Circle((0, 0), .95, fill=False, ec=INK))
        else:
            section.add_patch(Circle((-5, 1), 1.3, fill=False, ec=INK))
    save(fig, "third-cartesian")


def main():
    WORK.mkdir(parents=True, exist_ok=True)
    compile_probe("arithmetic", "research/fraction_fractals/primer_arithmetic.cpp")
    compile_probe("entry", "research/decimal_infinite/backend_probe.cpp")
    print("libmdn.so SHA-256", hashlib.sha256((LIB / "libmdn.so").read_bytes()).hexdigest())
    elementary()
    cascades()
    fraction_plate()
    division_figures()
    volume()


if __name__ == "__main__":
    main()

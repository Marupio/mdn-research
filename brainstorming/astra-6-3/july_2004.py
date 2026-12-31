"""Compare MDN1 saves with the current third and check the binary inverse exactly."""

from collections import Counter
from math import comb
from pathlib import Path
import sys

import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Rectangle

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
ARCHIVE = ROOT / "historical" / "MDN1"
sys.path.insert(0, str(ROOT / "research" / "fraction_fractals"))
from fractals import canonical, thirds_digit


def read_grid(path, base):
    """Read the two-character decimal or binary cells of a 32 by 32 MDN1 save."""
    header, *lines = path.read_text().splitlines()
    assert int(header) == base and lines.pop(16) == "-" * 65
    grid = {}
    for y, line in zip(range(15, -17, -1), lines, strict=True):
        assert line[32] == "|" and len(line) == 65
        row = line.replace("|", "")
        for i in range(0, 64, 2):
            value = int(row[i:i+2])
            if value:
                grid[i//2 - 16, y] = value
    return grid


def binary_polynomial(grid):
    """Multiply by X^16 and substitute Y = 2 - X using integer coefficients."""
    result = Counter()
    for (x, y), digit in grid.items():
        assert x >= -16 and y >= 0
        for k in range(y + 1):
            result[x+16+k] += digit * comb(y, k) * 2**(y-k) * (-1)**k
    return result


def check_quarter():
    """Test both July 16 files without clipping or choosing binary representatives."""
    folder = ARCHIVE / "Debug"
    inv = read_grid(folder / "2004-07-16-00 inverse of 4b.txt", 2)
    four = read_grid(folder / "2004-07-16-01 4b.txt", 2)
    assert binary_polynomial(four) == Counter({16: 4})
    product = Counter()
    for (x, y), a in inv.items():
        for (u, v), b in four.items():
            product[x+u, y+v] += a*b
    assert binary_polynomial(product) == binary_polynomial({(0, 0): 1, (-16, 16): -1})
    print("July 16 product equals +1 at (0,0) and -1 at (-16,16) under the carry rule.")


def compare_thirds():
    """Count mismatches before and after applying the present digit convention."""
    raw = read_grid(ARCHIVE / "2004-07-24-2-Inv 3 by algorithm.txt", 10)
    forced = read_grid(next(ARCHIVE.glob("2004-07-24-1-*.txt")), 10)
    assert sum(raw.get(p, 0) != forced.get(p, 0) for p in raw.keys() | forced.keys()) == 72
    today = canonical(raw)
    assert today == canonical(forced)
    exact = {(-n, y): thirds_digit(n-y, y) for n in range(1, 17) for y in range(n)}
    assert today.keys() <= exact.keys()
    for width in (9, 14, 16):
        cells = [p for p in exact if p[0] >= -width]
        occupied = sum(p in raw for p in cells)
        mask_errors = sum((p in raw) != bool(exact[p]) for p in cells)
        raw_errors = sum(raw.get(p, 0) != exact[p] for p in cells)
        errors = Counter(p[0] for p in cells if today.get(p, 0) != exact[p])
        print(f"{width} columns, {len(cells)} sites, {occupied} occupied in save, "
              f"{mask_errors} occupancy and {raw_errors} digit differences, "
              f"after carrying by column {dict(errors)}")
    return raw, exact


def panel(ax, digits, date, title, colour):
    """Keep the saved Cartesian orientation and show the first nine columns."""
    ax.set(xlim=(-9.65, 0.65), ylim=(-0.75, 10.3), aspect="equal")
    ax.axis("off")
    ax.text(-9.46, 9.84, date, fontsize=11, weight="bold", color=colour)
    ax.text(-9.48, 9.08, title, fontsize=17, weight="bold", color="#162d43")
    for x in range(-9, 0):
        for y in range(-x):
            value = digits.get((x, y), 0)
            fill = colour if value else "#e7eae7"
            square = Rectangle((x-.472, y-.472), .944, .944, facecolor=fill)
            ax.add_patch(square)
            ax.text(x, y, str(value).replace("-", "−"), ha="center", va="center",
                    color="white" if value else "#849499", size=14, weight="bold")
    ax.add_patch(Circle((0, 0), 0.26, facecolor="none", edgecolor="#a66423", lw=1.7))
    ax.text(0, .6, "1", fontsize=12, ha="center", color="#a66423", weight="bold")


def draw(raw, exact):
    """Plot the saved numbers directly beside the limiting digits."""
    plt.rcParams["font.family"] = "Lato"
    fig, axes = plt.subplots(1, 2, figsize=(10.5, 6.35), facecolor="#fcfbf7")
    fig.subplots_adjust(left=.024, right=.983, bottom=.12, top=.98, wspace=.04)
    panel(axes[0], raw, "24 JULY 2004    /    MDN1", "One third as saved", "#155967")
    panel(axes[1], exact, "2026    /    PRIMER", "One third from the formula", "#444c83")
    fig.text(.5, .052, "Each circle marks unity.  All 36 filled positions and all 9 holes agree.",
             ha="center", color="#31495b", fontsize=13)
    fig.savefig(HERE / "july_2004.png", dpi=168)
    plt.close(fig)


if __name__ == "__main__":
    check_quarter()
    draw(*compare_thirds())

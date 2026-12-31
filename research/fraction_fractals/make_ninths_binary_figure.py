"""Plot the six missing ninths cells in two sections and the exact binary product."""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap
from matplotlib.patches import Patch
import numpy as np

from ninths_binary import binary_product, ninth_cube


PAPER = "#fcfaf6"
INK = "#172f40"
CORE = "#277487"
EXTRA = "#d06924"
MISSING = "#8a3f87"


def section(ax, raw, digits, s):
    """Draw a whole fixed-place section in transverse coordinates."""
    core = raw[s] != 0
    occupied = digits[s] != 0
    categories = core.astype(int)*3
    categories[occupied & core] = 1
    categories[occupied & ~core] = 2
    ax.imshow(categories.T, origin="lower", interpolation="nearest", vmin=0, vmax=3,
              cmap=ListedColormap([PAPER, CORE, EXTRA, MISSING]))
    x, y = np.nonzero(core & ~occupied)
    ax.scatter(x, y, s=18, marker="x", color="white", linewidths=1)
    ax.set(xlabel="Y row", ylabel="Z row", xticks=[0, 9, 18, 26], yticks=[0, 9, 18, 26])
    ax.set_title(f"Decimal place {s+1}", loc="left", weight="bold", fontsize=13)
    for spine in ax.spines.values():
        spine.set_color("#9aadb0")


def main():
    """Render verified product coordinates alongside the two affected decimal sections."""
    raw, _, digits, _ = ninth_cube(27)
    fig = plt.figure(figsize=(12.2, 5.1), facecolor=PAPER)
    fig.text(.05, .925, "Where carrying changes a ninth", color=INK, fontsize=18, weight="bold")
    fig.text(.05, .866, "Two sections of the 27 × 27 × 27 decimal display", color=INK, fontsize=11)
    for left, s in ((.052, 1), (.335, 2)):
        section(fig.add_axes([left, .24, .235, .51]), raw, digits, s)
    fig.legend(handles=[Patch(color=CORE, label="Predicted and present"),
                        Patch(color=EXTRA, label="Extra"),
                        Patch(color=MISSING, label="Missing (×)")],
               loc="lower left", bbox_to_anchor=(.041, .065), frameon=False,
               ncol=3, columnspacing=1.1, fontsize=10)
    fig.text(.65, .925, "An exact binary tetrahedron", color=INK, fontsize=18, weight="bold")
    fig.text(.65, .866, "Five scales of four-term multiplication", color=INK, fontsize=11)
    ax = fig.add_axes([.644, .174, .325, .63], facecolor=PAPER, projection="3d")
    x, y, z = np.array(list(binary_product(5))).T
    s = -1-x-y-z
    ax.scatter(s, y, z, c=(s+y+z), cmap="viridis", s=9, edgecolors="none", depthshade=False)
    ax.view_init(elev=18, azim=29)
    ax.set_proj_type("ortho")
    ax.set_box_aspect((1,1,1))
    ax.set(xlabel="place − 1", ylabel="Y row", zlabel="Z row")
    for axis in (ax.xaxis, ax.yaxis, ax.zaxis):
        axis.set_ticks([0, 15, 31])
        axis.set_pane_color((.94,.95,.94,.22))
    ax.tick_params(labelsize=8, pad=0)
    ax.grid(False)
    fig.text(.65, .092, "1,024 ones   ·   0 extra   ·   0 missing", color=INK, fontsize=11)
    path = Path(__file__).resolve().parent / "figures" / "ninths_binary.png"
    fig.savefig(path, dpi=150, facecolor=PAPER)
    plt.close(fig)


if __name__ == "__main__":
    main()

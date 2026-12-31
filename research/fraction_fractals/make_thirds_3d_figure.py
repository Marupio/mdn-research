"""Plot a verified cube of the three-axis decimal third and two exact sections."""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap
from matplotlib.patches import Patch
import numpy as np
from PIL import Image

from thirds_3d import certified_prefix, finite_cube, third_cube


INK, MUTED, CORE, EXTRA, PAPER = "#19303d", "#52636c", "#13657a", "#c95824", "#fbfaf6"
FIGURES = Path(__file__).resolve().parent / "figures"


def draw_section(fig, position, categories, z):
    """Draw a transverse plane of the same chart without projecting overlapping cells."""
    ax = fig.add_axes(position)
    ax.imshow(categories[:, :, z].T, origin="lower", interpolation="nearest",
              cmap=ListedColormap([PAPER, CORE, EXTRA]), vmin=0, vmax=2)
    ax.set_title(f"z = {z}" + ("   ·   unity plane" if z == 0 else "   ·   interior section"),
                 loc="left", fontsize=12, color=INK, pad=8)
    ax.set_xticks([0, 13, 26])
    ax.set_yticks([0, 13, 26])
    ax.set_ylabel("y", rotation=0, labelpad=6)
    ax.set_xlabel("decimal place − 1", labelpad=1)
    ax.tick_params(labelsize=8, length=2, colors=MUTED)
    for spine in ax.spines.values():
        spine.set_color("#ccd1c9")


def main():
    """Render occupied cells after checking the displayed digits against a finite entry."""
    side = 27
    core, predicted = third_cube(side)
    digits = finite_cube(side, certified_prefix(side))
    assert np.array_equal(predicted, digits)
    categories = np.where(core != 0, 1, np.where(digits != 0, 2, 0))
    fig = plt.figure(figsize=(10.4, 6.8), facecolor=PAPER)
    fig.text(.045, .934, "One third on a three-axis decimal grid", color=INK,
             fontsize=22, weight="bold")
    fig.text(.047, .876, "One X-fraxis input   ·   27 × 27 × 27 observed cells   ·   digits −4 to 5",
             fontsize=11.5, color=MUTED)
    ax = fig.add_axes([.005, .125, .64, .72], projection="3d", facecolor=PAPER)
    for category, color, size in [(1, CORE, 12), (2, EXTRA, 22)]:
        p, y, z = np.nonzero(categories == category)
        ax.scatter(p, y, z, marker="o", s=size, color=color, linewidths=0,
                   depthshade=True, alpha=.9)
    ax.set_proj_type("ortho")
    ax.view_init(elev=24, azim=28)
    ax.set_box_aspect((1, 1, 1))
    ax.set(xlim=(-1,27), ylim=(-1,27), zlim=(-1,27),
           xlabel="decimal place − 1", ylabel="y", zlabel="z")
    for axis in (ax.xaxis, ax.yaxis, ax.zaxis):
        axis.set_ticks([0, 13, 26])
        axis.set_pane_color((.94, .94, .91, .22))
        axis.label.set_color(INK)
        axis.line.set_color("#adb7b6")
    ax.grid(False)
    ax.tick_params(colors=MUTED, labelsize=8, pad=0)
    draw_section(fig, [.666,.53,.28,.29], categories, 0)
    draw_section(fig, [.666,.125,.28,.29], categories, 1)
    fig.legend(handles=[Patch(color=CORE, label="1,000 Pascal-support cells"),
                        Patch(color=EXTRA, label="111 extra cells left by carrying")],
               loc="lower left", bbox_to_anchor=(.039,.028), ncol=2, frameon=False,
               labelcolor=INK, fontsize=10)
    fig.savefig(FIGURES / "thirds_3d.png", dpi=150, facecolor=PAPER)
    frames = []
    for angle in range(28, 388, 8):
        ax.view_init(elev=24, azim=angle)
        fig.canvas.draw()
        frame = Image.fromarray(np.asarray(fig.canvas.buffer_rgba())[:, :, :3])
        frames.append(frame.convert("P", palette=Image.Palette.ADAPTIVE, colors=160))
    frames[0].save(FIGURES / "thirds_3d_turntable.gif", save_all=True,
                   append_images=frames[1:], duration=120, loop=0, optimize=True)
    plt.close(fig)


if __name__ == "__main__":
    main()

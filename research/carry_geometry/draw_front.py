"""Draw four consecutive triangular layers of the three-axis binary seed eight."""

from math import sqrt
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from carries import frontiers


def project(site):
    """Place a layer in its equilateral plane with diagonal translation removed."""
    x, y, z = site
    return (x - y) * sqrt(3) / 2, z - (x + y) / 2


def draw_layer(axes, layer, front):
    """Show the incoming units at occupied cells and the full layer boundary."""
    corners = [project(site) for site in ((layer, 0, 0), (0, layer, 0),
                                          (0, 0, layer), (layer, 0, 0))]
    axes.plot(*zip(*corners), color="#b6c0c0", linewidth=1, zorder=0)
    for x in range(layer + 1):
        for y in range(layer - x + 1):
            point = (x, y, layer - x - y)
            a, b = project(point)
            amount = front.get(point, 0)
            if amount:
                color = "#0d6770" if amount % 2 else "#526782"
                axes.scatter(a, b, s=280, c=color, zorder=2)
                axes.text(a, b, str(amount), ha="center", va="center",
                          color="white", size=10, weight="bold")
            else:
                axes.scatter(a, b, s=10, c="#cdd4d4", zorder=1)
    axes.set(xlim=(-5.7, 5.7), ylim=(-3.5, 6.5), aspect="equal")
    axes.set_title(f"Layer {layer}", loc="center", fontsize=12)
    axes.axis("off")


def main():
    """Write the PNG used in the research note."""
    fig, panels = plt.subplots(1, 4, figsize=(10.5, 3.6))
    layers = list(frontiers(8, 2, 3, 6))
    for n, panel in enumerate(panels, 3):
        draw_layer(panel, n, layers[n])
    fig.suptitle("The binary number 8 in three directions", size=17, weight="bold")
    fig.text(0.5, 0.15, "Labels count incoming units. Teal cells leave a permanent 1. "
             "Blue cells leave 0.", ha="center", size=10)
    fig.text(0.5, 0.07, "The triangles grow. The occupied shape on layer 6 is the "
             "shape on layer 3 shifted by (1, 1, 1).", ha="center", size=10)
    fig.subplots_adjust(left=0.03, right=0.97, top=0.78, bottom=0.25, wspace=0.04)
    fig.savefig(Path(__file__).with_name("binary_eight.png"), dpi=180, facecolor="white")
    plt.close(fig)


if __name__ == "__main__":
    main()

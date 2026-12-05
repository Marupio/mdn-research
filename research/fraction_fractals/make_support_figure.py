"""Draw occupied cells in the place-by-row square used in SUPPORT.md."""

from pathlib import Path
from random import Random

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap

from fractals import canonical, predicted_digit, x_fraction


def main():
    side = 81
    panels = []
    for denominator in (3, 9, 21):
        cells = [[predicted_digit(1, denominator, s + 1, i) != 0
                  for s in range(side)] for i in range(side)]
        panels.append((f"1/{denominator}", cells))

    rng = Random(20261117)
    digits = [rng.randrange(10) for _ in range(240)]
    finite = canonical(x_fraction(digits, side))
    cells = [[(-s - 1 - i, i) in finite for s in range(side)] for i in range(side)]
    panels.append(("Pseudorandom prefix", cells))

    figure, axes = plt.subplots(1, 4, figsize=(12, 3.7), layout="constrained")
    cmap = ListedColormap(["#faf8f2", "#214f61"])
    for axis, (title, cells) in zip(axes, panels):
        occupied = sum(map(sum, cells))
        axis.imshow(cells, origin="lower", cmap=cmap, vmin=0, vmax=1,
                    interpolation="nearest")
        axis.set_title(title, loc="left", fontsize=14)
        axis.set_xlabel(f"{occupied:,} occupied ({occupied / side**2:.1%})")
        axis.set_xticks([])
        axis.set_yticks([])
        for spine in axis.spines.values():
            spine.set_color("#bcbab4")
        print(f"{title}: {occupied}/{side**2}")
    axes[0].set_ylabel("Row increases upward")
    figure.suptitle("Nonzero digits in the first 81 places and 81 rows",
                    fontsize=16)
    path = Path(__file__).parent / "figures" / "support_growth.png"
    figure.savefig(path, dpi=150)
    plt.close(figure)


if __name__ == "__main__":
    main()

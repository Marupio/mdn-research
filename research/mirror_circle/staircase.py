"""Draw the forward cells of a binary grid twice: as the grid, and as the
Gaussian instrument places them. Writes staircase.png next to this file."""

from math import cos, pi, sin
from pathlib import Path

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

LAYERS = 7
DRIFT = 0.045            # drawing aid only: separates cells the instrument reads alike
INK, SOFT, HOT, COOL = '#17323a', '#9fb3b3', '#b5451b', '#00695c'


def polar(x, y):
    """Screen position under the instrument: ring = layer, 45 degrees per unit of x-y."""
    layer, notch = x + y, x - y
    r = layer + DRIFT * notch
    return r * cos(notch * pi / 4), r * sin(notch * pi / 4)


def name(x, y):
    part = lambda s, k: '' if k == 0 else s if k == 1 else f'{s}$^{k}$'
    return part('X', x) + part('Y', y) or '1'


fig, (grid, view) = plt.subplots(1, 2, figsize=(12.4, 6.2))
cells = [(x, d - x) for d in range(LAYERS) for x in range(d + 1)]
marked = {(4, 0): HOT, (0, 4): HOT}

# left: the grid itself, turned so that layers are horizontal
for d in range(LAYERS):
    grid.plot([-d, d], [d, d], color=SOFT, lw=1, zorder=1)
for x, y in cells:
    colour = marked.get((x, y), INK)
    grid.scatter([x - y], [x + y], s=70 if (x, y) in marked else 34, color=colour, zorder=3)
    if x + y <= 2 or (x, y) in marked:
        grid.annotate(name(x, y), (x - y, x + y), textcoords='offset points', xytext=(0, 9),
                      ha='center', fontsize=10, color=colour)
grid.annotate('', xy=(3, 3), xytext=(1, 3),
              arrowprops=dict(arrowstyle='->', color=COOL, lw=2.2))
grid.text(2, 3.28, 'times X/Y', ha='center', color=COOL, fontsize=10)
grid.set_xlabel('X steps minus Y steps  (neighbours on a layer are 2 apart)')
grid.set_ylabel('layer  (X steps plus Y steps)')
grid.set_title('The grid: every cell has its own place', fontsize=12, color=INK)
grid.set_xticks(range(-6, 7, 2))
grid.set_yticks(range(LAYERS))
grid.set_xlim(-7, 7)
grid.set_ylim(-0.6, LAYERS - 0.3)
for side in ('top', 'right'):
    grid.spines[side].set_visible(False)

# right: where the Gaussian instrument puts the same cells
for d in range(1, LAYERS):
    steps = [(-d + 2 * d * k / 400) for k in range(401)]
    xs = [(d + DRIFT * t) * cos(t * pi / 4) for t in steps]
    ys = [(d + DRIFT * t) * sin(t * pi / 4) for t in steps]
    view.plot(xs, ys, color=SOFT, lw=1, zorder=1)
for x, y in cells:
    px, py = polar(x, y)
    colour = marked.get((x, y), INK)
    view.scatter([px], [py], s=70 if (x, y) in marked else 34, color=colour, zorder=3)
    if x + y <= 2:
        view.annotate(name(x, y), (px, py), textcoords='offset points', xytext=(8, 6),
                      fontsize=10, color=colour)
ax, ay = polar(4, 0)
bx, by = polar(0, 4)
view.annotate('X$^4$', (ax, ay), textcoords='offset points', xytext=(-16, 12), color=HOT, fontsize=10)
view.annotate('Y$^4$', (bx, by), textcoords='offset points', xytext=(-16, -18), color=HOT, fontsize=10)
p, q = polar(2, 1), polar(3, 0)
view.annotate('', xy=q, xytext=p,
              arrowprops=dict(arrowstyle='->', color=COOL, lw=2.2, connectionstyle='arc3,rad=0.35'))
view.text(-0.2, 3.45, 'times X/Y: a quarter turn', color=COOL, fontsize=10, ha='center',
          bbox=dict(facecolor='white', edgecolor='none', pad=1.5))
view.axhline(0, color=SOFT, lw=0.6, zorder=0)
view.axvline(0, color=SOFT, lw=0.6, zorder=0)
view.set_aspect('equal')
view.set_xlim(-6.9, 6.9)
view.set_ylim(-6.9, 6.9)
view.set_xticks([])
view.set_yticks([])
for side in view.spines.values():
    side.set_visible(False)
view.set_title('The Gaussian instrument: each layer wound round a ring', fontsize=12, color=INK)

fig.tight_layout()
fig.savefig(Path(__file__).with_name('staircase.png'), dpi=150, facecolor='white')

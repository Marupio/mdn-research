"""Draw the exact seven-term stencil and a chart of endpoint residues."""

from math import comb, sqrt
from pathlib import Path

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plot
from matplotlib.colors import ListedColormap
from matplotlib.patches import Circle, Polygon
from check import weight, triple
from read_depth import stencil

BASE = Path(__file__).resolve().parent
INK = '#182c42'
SLATE = '#53667a'
LIGHT = '#dce3e8'
TEAL = '#076a73'
RUST = '#b14324'
PAPER = '#fdfcf8'
plot.rcParams.update({'font.family': 'Lato', 'text.color': INK,
                      'axes.facecolor': PAPER, 'figure.facecolor': PAPER})


def project(cell):
    """Orthographic view of degree −3 with Z up the page."""
    x,y,z = cell
    return (x-y)/2, sqrt(3)*(z+1)/2


def label(ax, x, y, text, size, colour=INK, bold=False, **opts):
    """Place a centred figure label in data coordinates."""
    ax.text(x, y, text, fontsize=size, ha='center', va='center',
            color=colour, weight='bold' if bold else 'normal', **opts)


def triangle(ax, point, colour):
    """Draw the triangle outline and return the ten sampled locations."""
    x,y,z = point
    cells = {}
    for i in range(4):
        for j in range(4-i):
            cells[x-i,y-j,z-3+i+j] = comb(3,i)*comb(3-i,j)
    corners = [project(p) for p, w in cells.items() if w == 1]
    ax.add_patch(Polygon(corners, closed=True, fc=colour, alpha=.12))
    ax.add_patch(Polygon(corners, closed=True, fill=False, ec=colour, lw=2))
    return cells


def draw_samples(ax, grid, a, b):
    """Two opposite anchors projected on the actual raw product layer."""
    ax.set(xlim=(-4.4,4.4), ylim=(-5.05,4.6), aspect='equal')
    ax.axis('off')
    w = (-a,-b,a+b)
    opp = (a,b,-a-b)
    top = triangle(ax, w, TEAL)
    bottom = triangle(ax, opp, RUST)
    for z in range(-6,4):
        for x in range(-7,6):
            p = (x,-3-x-z,z)
            u,v = project(p)
            if abs(u)>3.6 or v>3.6 or (z==2 and u<=-2) or (z==-4 and u>=2):
                continue
            digit = grid.get(p,0) % 10
            if p == (-1,-1,-1):
                ax.add_patch(Circle((u,v), .38, ec=INK, fc='none', lw=1.6))
            if p in top or p in bottom:
                colour = TEAL if p in top else RUST
                ax.add_patch(Circle((u,v), .31, fc=colour, zorder=3))
                label(ax,u,v,str(digit),14,'white',True,zorder=4)
            elif p == (-1,-1,-1):
                label(ax,u,v,str(digit),14,INK,True)
            else:
                label(ax,u,v,str(digit),12,'#91a0ae')
    residues = {p:t%10 for p,t in grid.items()}
    one, two = stencil(residues.__getitem__,w), stencil(residues.__getitem__,opp)
    label(ax,0,4.38,f'Spacing ({a}, {b})',15,INK,True)
    label(ax,-2.8,2.598,f'Sum {one}',13,TEAL,True)
    label(ax,2.8,-2.598,f'Sum {two}',13,RUST,True)
    label(ax,0,-4.92,f'{one} − {two} ≡ {(one-two)%10}   (mod 10)',15,INK,True)


def reading_figure():
    """Measured digits and the triangle of multiplicities."""
    fig = plot.figure(figsize=(11.8,6.5))
    fig.text(.04,.932,'Reading seven terms from the interior',size=22,weight='bold')
    fig.text(.04,.874,'One product, viewed along (1, 1, 1).   Each panel samples the same layer x + y + z = −3.',size=13,color=SLATE)
    raw = triple(7,7,7)
    for i in range(2):
        ax=fig.add_axes([.018+i*.377,.092,.374,.74])
        draw_samples(ax,raw,1,i+1)
    ax=fig.add_axes([.785,.087,.20,.735])
    ax.set(xlim=(-2.5,2.5), ylim=(-6.1,4.2), aspect='equal')
    ax.axis('off')
    label(ax,0,2.35,'Path weights',15,INK,True)
    cells = triangle(ax,(0,0,0),INK)
    for cell,w in cells.items():
        u,v = project(cell)
        ax.add_patch(Circle((u,v),.31,fc=INK))
        label(ax,u,v,str(w),12,'white',True)
    label(ax,0,-2.90,'The circle marks',12,SLATE)
    label(ax,0,-3.44,'the centre digit 3.',12,SLATE)
    label(ax,0,-4.50,'The readings give 7.',13,INK,True)
    fig.text(.04,.02,'Digits use residues 0 through 9.   Multiply each triangle by the path weights, then subtract orange from teal.',size=12,color=SLATE)
    fig.savefig(BASE/'reader.png',dpi=156)
    plot.close(fig)


def pattern_figure():
    """Fold the one-dimensional stream by three base-five digits in each direction."""
    fig = plot.figure(figsize=(11.5,6.7))
    fig.text(.06,.925,'Which cutoffs change the centre digit?',size=22,weight='bold')
    fig.text(.06,.864,'Each square is a cutoff  n = 5m + 4.   Start at m = 0. Read left to right, 125 cutoffs per row.',size=13,color=SLATE)
    colours = ['#e5e9ec','#0e526a','#edb554','#a23e33','#44a999']
    for i, row in enumerate(([1,3,0,4,1],[1,4,2,3,1])):
        arr = [[weight(125*y+x,row) for x in range(125)] for y in range(125)]
        ax = fig.add_axes([.06+.47*i,.141,.408,.58])
        ax.imshow(arr, vmin=0, vmax=4, interpolation='nearest', cmap=ListedColormap(colours))
        ax.axis('off')
        title = ['Three axes','Four axes'][i]
        subtitle = ['A base-five 2 in m erases the correction.','All four nonzero weights survive.'][i]
        fig.text(.264+.47*i,.787,title,ha='center',size=16,weight='bold')
        fig.text(.264+.47*i,.744,subtitle,ha='center',size=12,color=SLATE)
    fig.text(.16,.062,'Signed endpoint weight modulo five',size=12,color=SLATE)
    for j,c in enumerate(colours):
        chip=fig.add_axes([.445+.079*j,.055,.026,.037])
        chip.set_facecolor(c)
        chip.tick_params(left=False,bottom=False,labelleft=False,labelbottom=False)
        for spine in chip.spines.values():
            spine.set_visible(False)
        fig.text(.479+.079*j,.062,str(j),size=12,color=INK)
    fig.savefig(BASE/'weights.png',dpi=160)
    plot.close(fig)


if __name__=='__main__':
    reading_figure()
    pattern_figure()

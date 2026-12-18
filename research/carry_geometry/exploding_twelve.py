"""Exact 3D binary sweep and a section through the growing front of twelve."""
from fractions import Fraction
from math import factorial, log, sqrt
from pathlib import Path

HERE = Path(__file__).resolve().parent
from carries import advance, capacity

def draw(front, layer):
    """Draw incoming and settled values at precisely the same projected sites."""
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib import colors
    import numpy as np

    paper, ink, muted = "#fcfbf8", "#182f3b", "#556a71"
    fig, axes = plt.subplots(1, 2, figsize=(10.4, 5.2), facecolor=paper)
    fig.subplots_adjust(left=.05, right=.95, top=.80, bottom=.22, wspace=.12)
    fig.text(.065,.927,"The same layer, before and after carrying",weight="bold",fontsize=21,color=ink)
    fig.text(.065,.868,f"12 at unity   ·   3D binary   ·   layer {layer}   ·   each corner is a pure axis",fontsize=12,color=muted)
    sites = [(x,y,layer-x-y) for x in range(layer+1) for y in range(layer-x+1)]
    sx = np.array([(y+z/2)/layer for x,y,z in sites])
    sy = np.array([sqrt(3)*z/(2*layer) for x,y,z in sites])
    values = np.array([front.get(p,0) for p in sites])
    for ax, title in zip(axes, ("Incoming amount", "Permanent binary digit")):
        ax.set_facecolor(paper)
        ax.plot([0,1,.5,0],[0,0,sqrt(3)/2,0],color="#b3bfbc",lw=.9,zorder=0)
        for x,y,label in [(-.025,-.025,"x"),(1.012,-.025,"y"),(.5,.905,"z")]:
            ax.text(x,y,label,ha="center",va="center",fontsize=11,color=muted)
        ax.set(xlim=(-.045,1.045),ylim=(-.04,.94),aspect="equal")
        ax.axis("off")
        ax.set_title(title,color=ink,fontsize=15,weight="bold",pad=0)
    ax = axes[0]
    entropy = [-sum((i/layer)*log(i/layer) for i in p if i) for p in sites]
    ax.tricontour(sx, sy, entropy, levels=[log(2)], colors=["#226978"],
                  linestyles="dashed", linewidths=1.2, zorder=1)
    active = values > 0
    points = ax.scatter(sx[active],sy[active],c=np.log10(values[active].astype(float)),s=3,
                        cmap="magma",norm=colors.Normalize(vmin=0,vmax=15),linewidth=0)
    odd = values % 2 == 1
    axes[1].scatter(sx[odd],sy[odd],s=3,color="#176970",linewidth=0)
    legend_ax = fig.add_axes([.12,.145,.29,.017])
    bar = fig.colorbar(points,cax=legend_ax,orientation="horizontal",ticks=[0,3,6,9,12,15])
    bar.set_ticklabels(["1","10³","10⁶","10⁹","10¹²","10¹⁵"])
    bar.ax.tick_params(labelsize=9,length=2)
    bar.outline.set_visible(False)
    fig.text(.58,.145,"●  one settled here       blank  zero",fontsize=11,color="#176970")
    fig.text(.065,.042,"The dashed curve bounds the limiting directions seen from unity.",
             fontsize=12,color=ink)
    fig.savefig(HERE/"twelve_layer_90.png",dpi=170,facecolor=paper)
    plt.close(fig)


def run():
    """Check the balance, tail interval and angular bound with exact arithmetic."""
    front = {(0,0,0): 12}
    r = Fraction(2,3)
    settled_weight = Fraction()
    last_coordinate_plane = None
    last_axis = None
    for n in range(91):
        mass = sum(front.values())
        assert settled_weight + r**n * mass == 12
        assert all(v*6**x <= 12*4**n for (x,y,z),v in front.items())
        if min(z for x,y,z in front) == 0:
            last_coordinate_plane = n
        if (n,0,0) in front:
            last_axis = n
        if n in (3,6,9,30,60,90):
            centre = front[n//3,n//3,n//3]
            kernel = Fraction(factorial(n),2**n * factorial(n//3)**3)
            print(f"layer {n}: centre {centre}, digit {centre%2}, total {mass}, centre / path factor {float(centre/kernel):.7f}")
        if n == 90:
            lower = r**n * (mass - capacity(n,2,3))
            upper = r**n * mass
            assert Fraction(3516275139377,10**12) < lower <= upper < Fraction(3516275139380,10**12)
            assert front[30,30,30] == 245175961367136
            near = sum(v for p,v in front.items() if max(abs(i-30) for i in p) <= 9)
            print(f"within nine coordinate steps of the centre: {100*near/mass:.5f}%")
            print(f"residual between {float(lower):.15f} and {float(upper):.15f}")
            draw(front,n)
            break
        digits, front = advance(front,2)
        settled_weight += r**n * sum(digits.values())
    assert (last_axis,last_coordinate_plane) == (3,7)
    off_axis = {(0,0,0): 27}
    for _ in range(18):
        _, off_axis = advance(off_axis,2)
    assert off_axis[8,8,2] == 84
    print("Off-axis block: 27 at one cell delivers 84 at displacement (8,8,2).")


if __name__ == "__main__":
    run()

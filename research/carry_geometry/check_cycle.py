"""Run exact carry and collision checks, then draw four incoming layers."""
from collections import Counter
from itertools import product
from pathlib import Path

HERE = Path(__file__).resolve().parent
from carries import advance, frontiers, capacity

DIAGONAL = (1, 1, 1)
SEED = {(2, 0, 0): 3, (1, 1, 0): 6, (0, 2, 0): 3}


def step(front):
    """Carry all pairs and return the next incoming grid."""
    return Counter(advance(front, 2)[1])


def after(front, steps):
    """Advance a finite front by the indicated number of layers."""
    for _ in range(steps):
        front = step(front)
    return Counter(front)


def shift(front, offset):
    """Translate all occupied cells together."""
    return Counter({tuple(a + b for a, b in zip(p, offset)): n
                    for p, n in front.items()})


def cycle():
    """Verify the two travellers and their three-unit difference at each phase."""
    whole = after(SEED, 3)
    extra = Counter({(4, 1, 0): 1, (3, 2, 0): 1, (3, 1, 1): 1})
    small = whole - extra
    frames = []
    for layer in range(5, 9):
        assert small + extra == whole and not step(extra)
        assert sum(small.values()) == 15 and sum(whole.values()) == 18
        assert sum(v % 2 for v in small.values()) == 5
        assert sum(v % 2 for v in whole.values()) == 6
        contacts = [p for p in extra if small[p] % 2]
        assert len(contacts) == 1
        frames.append((layer, whole, small, extra, contacts[0]))
        whole, small = step(whole), step(small)
        extra = whole - small
        assert extra == step({contacts[0]: 2})
    for slot in (1, 2, 3):
        assert frames[-1][slot] == shift(frames[0][slot], DIAGONAL)
    return frames


def collisions():
    """Find the first cross-carries and check both spacing certificates."""
    for gap in (5, 6):
        first = after({(0, 0, 0): 8}, gap)
        second = Counter({(gap, 0, 0): 8})
        joint = first + second
        phases = {}
        for layer in range(gap, 23 if gap == 5 else 13):
            overlap = {p for p in second if second[p] % 2 and first[p] % 2}
            if gap == 5:
                if layer <= 10:
                    assert joint == first + second
                    assert overlap == ({(5, 3, 2), (5, 2, 3)} if layer == 10 else set())
                if layer == 11:
                    assert sum(joint.values()) == 60
                if layer == 15:
                    assert joint[7, 4, 4] == 12
                if layer == 22:
                    assert sum(joint.values()) == 1230 > capacity(layer, 2, 3) == 984
            else:
                assert not overlap and joint == first + second
                phases[layer] = (joint, first, second)
            joint, first, second = step(joint), step(first), step(second)
        if gap == 6:
            for start, end in zip(phases[9], phases[12]):
                assert end == shift(start, DIAGONAL)


def dimension_switch():
    """Delay opening the third neighbour and check the full resulting fronts."""
    old = {(0, 0): 12}
    for layer, expected in enumerate(("growth", 27, 18, 18, 0, 0, 0, 0, 0)):
        front = {p + (0,): value for p, value in old.items()}
        if layer == 2:
            assert front == SEED
        if expected == "growth":
            assert sum(after(front, 11).values()) == 378 > capacity(11, 2, 3)
        elif expected:
            periodic = after(front, 5 - layer)
            assert sum(periodic.values()) == expected
            assert after(periodic, 3) == shift(periodic, DIAGONAL)
            assert all(sum(after(periodic, i).values()) == expected for i in (1, 2))
        else:
            assert not after(front, 9 - layer)
        old = step(old)
    for dimension, expected in [(4, [8, 16, 24, 16]), (5, [4, 2, 2, 3, 4, 10])]:
        series = list(frontiers(4, 2, dimension, 5))
        if dimension == 4:
            assert [sum(f.values()) for f in series[1:5]] == expected
            assert series[5] == shift(series[1], (1,) * 4)
        else:
            assert [f[(1,) * i + (0,) * (5-i)] for i, f in enumerate(series)] == expected


def one_unit(small):
    """Place one additional unit in each occupied cell of the same phase."""
    outcomes = {}
    for p in small:
        trial = small + Counter({p: 1})
        t = after(trial, 2)
        assert after(t, 3) == shift(t, DIAGONAL)
        outcomes[p] = tuple(sum(after(t, i).values()) for i in range(3))
    assert len(outcomes) == 8
    assert all(len(set(totals)) == 1 for totals in outcomes.values())
    assert set(t[0] for t in outcomes.values()) == {15, 18, 21}
    print('One extra unit on layer 6:', sorted((p,t[0]) for p,t in outcomes.items()))


def equality_cases(frames):
    """Carry the two possible shapes in the last step of the minimum proof."""
    first, second, third = (1, 0, 0), (0, 1, 0), (0, 0, 1)
    for extra in ((2, -1, 0), (1, -1, 1)):
        firings = Counter([first, first, second, third, extra])
        front = step({p: 2 * count for p, count in firings.items()})
        mass = [sum(after(front, i).values()) for i in range(4)]
        if extra == (2, -1, 0):
            assert mass == [15, 12, 9, 3] and not after(front, 4)
        else:
            assert mass == [15] * 4 and after(front, 3) == shift(front, DIAGONAL)
    heavy = []
    for layer, whole, small, extra, contact in frames:
        sites = [p for p, n in small.items() if n >= 4]
        assert len(sites) == 1 and small[sites[0]] == 4
        heavy.append(sites[0])
    assert heavy == [(2, 2, 1), (2, 3, 1), (3, 3, 1), (3, 3, 2)]


def handed_collision(small):
    """Compare two equal-phase minimal travellers at fixed heavy-cell separation."""
    offset = (2, -3, 1)
    for reflect in (False, True):
        first = small.copy()
        other = Counter({(y, x, z): n for (x, y, z), n in small.items()}) if reflect else small
        second = shift(other, offset)
        joint = first + second
        start = joint.copy()
        for layer in range(5, 17):
            odd = {p for p in first if first[p] % 2 and second[p] % 2}
            if reflect:
                assert not odd and joint == first + second
                if layer == 8:
                    assert joint == shift(start, DIAGONAL)
            elif layer == 5:
                assert odd == {(3, 1, 1)}
            elif layer == 16:
                assert joint[7, 4, 5] == 15
            joint, first, second = step(joint), step(first), step(second)


def draw(frames):
    """Diagram all incoming cells, the embedded 15 and its odd contacts."""
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.patches import FancyBboxPatch
    plt.rcParams.update({"font.family": "Lato"})
    fig, axes = plt.subplots(1, 4, figsize=(13.4, 4.5))
    bg, ink, orange = "#faf9f5", "#153e44", "#b34b20"
    fig.patch.set_facecolor(bg)
    fig.subplots_adjust(left=.04, right=.988, top=.76, bottom=.23, wspace=.15)
    fig.text(.04, .925, "One cycle of the 18-unit traveller", fontsize=23, weight="bold", color=ink)
    fig.text(.04, .855, "Numbers are arrivals. Each ring marks one extra unit above the 15-unit traveller.",
             fontsize=13, color=ink)
    for ax, (layer, whole, small, extra, contact) in zip(axes, frames):
        ax.set_aspect("equal")
        ax.set_xlim(.45, 5.55)
        ax.set_ylim(.45, 5.55)
        ax.set_facecolor(bg)
        ax.set_title(f"Layer {layer}", loc="left", fontsize=15, weight="bold", color=ink, pad=8)
        ax.set_xticks(range(1, 6))
        ax.set_yticks(range(1, 6))
        ax.tick_params(length=0, labelsize=10, colors="#637778")
        for spine in ax.spines.values():
            spine.set_visible(False)
        for x, y in product(range(1,6), repeat=2):
            if x+y <= layer:
                ax.plot(x, y, ".", color="#c4ceca", ms=3, zorder=0)
        for (x, y, z), value in whole.items():
            p = (x,y,z)
            fc = "#f3d9c8" if p == contact else ("#d9e9e4" if small[p] >= 2 else "#eef1ed")
            ax.add_patch(FancyBboxPatch((x-.39,y-.39),.78,.78,boxstyle="round,pad=0.015,rounding_size=0.17",
                                        facecolor=fc, edgecolor=orange if p in extra else "#b5c8c4",
                                        linewidth=2 if p in extra else .75))
            ax.text(x,y,str(value),ha="center", va="center",fontsize=15,weight="bold",color=ink)
        ax.set_xlabel("x", loc="right", labelpad=-8, fontsize=10, color=ink)
    axes[0].set_ylabel("y", rotation=0, loc="top", labelpad=-10, fontsize=10, color=ink)
    fig.text(.04,.125, "Peach fill marks the one extra unit that makes a new pair. The other two extras settle.",
             fontsize=12,color=orange)
    fig.text(.04,.055, "Read the third coordinate as z = layer − x − y. Layer 8 is layer 5 shifted by (+1, +1, +1).",
             fontsize=12,color=ink)
    fig.savefig(HERE / "cycle.png", dpi=160, facecolor=bg)
    plt.close(fig)


if __name__ == "__main__":
    frames = cycle()
    collisions()
    dimension_switch()
    one_unit(frames[1][2])
    equality_cases(frames)
    handed_collision(frames[0][2])
    draw(frames)
    print("Verified all three phases, both translated returns, both spacings and the dimension switches.")

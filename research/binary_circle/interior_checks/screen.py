"""Check distances from the ordinary clock using the eight-layer UI and independent squares.

Use one copy per occupied time cell, zero past the nominated time depth.
Optional six-layer time census costs minutes on one core. Defaults to three.
"""

from argparse import ArgumentParser
from array import array
from collections import Counter
from pathlib import Path
import struct
import subprocess
import time

from circle import add, cut, sweep
from interior import encode
from motion import HOME, compose
from rows import row_turn
from shape import native_chord, squared_chord
from velocity import combine


ENGINE = r"""
const v=require('./velocity.js'),m=+process.argv[1],mixed=+process.argv[2]
const w=v.makeWalk(mixed?['1','-2','3','-1']:['1'],8)
function power(s,i){return i===0?'':s+(i===1?'':'^'+i)}
const names=[]
for(let j=0;j<m;j++)for(let y=0;y<=j;y++)names.push(power('X',j-y)+power('Y',y)||'1')
const out=Buffer.alloc(4096*10)
function bits(a){
  let word=0
  for(let j=35;j>=0;--j)word=2*word+a[j]
  return word
}
async function stream(){
  const total=2**names.length
  for(let code=0;code<total;code++){
    const expression=names.filter((s,i)=>code&(1<<i)).join('+')||'0'
    const p=v.atTime(w.omega,expression,8)
    const i=(code%4096)*10
    out.writeUIntLE(bits(p.a),i,5)
    out.writeUIntLE(bits(p.b),i+5,5)
    if(i+10===out.length||code+1===total){
      if(!process.stdout.write(Buffer.from(out.subarray(0,i+10))))
        await new Promise(done=>process.stdout.once('drain',done))
    }
  }
}
stream().catch(e=>{console.error(e);process.exitCode=1})
"""


def decode(bits, places):
    """Unpack X-first diagonals from the time experiment."""
    return {site: 1 for i, site in enumerate(places) if bits >> i & 1}


def native_key(pair, base):
    """Calculate the shortest safe input prefixes for eight squared-chord layers."""
    a, b = (add(x, y, -1) for x, y in zip(pair, base))
    assert not cut(a, 3) and not cut(b, 2)
    return tuple(encode(sweep(z, 2, 2, n)[0]) for z, n in ((a, 4), (b, 5)))


def points(depth, mixed):
    """Stream each mask and both coordinates via the real time control."""
    total = 1 << (depth*(depth+1)//2)
    places = [(d-y, y) for d in range(8) for y in range(d+1)]
    with subprocess.Popen(['node', '-e', ENGINE, str(depth), str(int(mixed))],
                          stdout=subprocess.PIPE, cwd=Path(__file__).resolve().parents[1]) as node:
        print('Node PID', node.pid, flush=True)
        for block in range(0, total, 4096):
            size = min(4096, total-block)
            buf = node.stdout.read(size*10)
            assert len(buf) == size*10
            for j in range(size):
                mask = block+j
                pair = tuple(decode(int.from_bytes(buf[i:i+5], 'little'), places)
                             for i in (10*j, 10*j+5))
                yield mask, pair
        assert not node.stdout.read(1)
        assert node.wait(timeout=5) == 0


def run(depth, mixed, probe, output):
    """Form direct chords and compare the reflected samples without an angle prediction."""
    start = time.monotonic()
    places = [(d-y, y) for d in range(8) for y in range(d+1)]
    active = depth*(depth+1)//2
    total = 1 << active
    m = [places.index((y, x)) for x, y in places[:active]]
    turns = [row_turn(j, 8) for j in (0, -1, 1, 2)]
    turn = combine(turns, [1, -2, 3, -1] if mixed else [1, 0, 0, 0], 8)
    ordinary = [HOME]
    for _ in range(active):
        ordinary.append(compose(ordinary[-1], turn, 8)[0])
    cache, hist = {}, Counter()
    chords = array('Q')
    print('depth', depth, 'mixed', bool(mixed), 'cases', total, flush=True)
    for mask, pair in points(depth, mixed):
        base = ordinary[mask.bit_count()]
        d, tail = squared_chord(pair, base, 8)
        assert all(sum(cell) >= 8 for cell in tail)
        key = native_key(pair, base)
        if key not in cache:
            args = tuple(decode(v, places) for v in key)
            if probe:
                cache[key] = native_chord(probe, args, ({}, {}), 8)
            else:
                cache[key] = squared_chord(args, ({}, {}), 8)[0]
        assert d == cache[key], (mask, key)
        code = encode(d)
        chords.append(code)
        reflected = sum(1 << mirror for i, mirror in enumerate(m) if mask >> i & 1)
        if reflected <= mask:
            xor = code ^ chords[reflected]
            layer = 'equal' if not xor else sum(places[(xor & -xor).bit_length()-1])
            hist[str(layer)] += 1 if reflected == mask else 2
        if not (mask+1) % 65536 or mask+1 == total:
            print('checked', mask+1, 'of', total, 'elapsed', round(time.monotonic()-start, 2),
                  's, chord inputs', len(cache), flush=True)
    print('First chord difference layers', sorted(hist.items()), flush=True)
    assert sum(hist.values()) == total
    if depth == 6:
        assert hist == {'6': 524288, '7': 524288, 'equal': 1048576}
    if output:
        with output.open('xb') as dst:
            for low in range(0, total, 4096):
                piece = chords[low:low+4096]
                dst.write(struct.pack('<'+'Q'*len(piece), *piece))


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('--depth', type=int, choices=range(2, 7), default=3)
    parser.add_argument('--mixed', action='store_true')
    parser.add_argument('--native', type=Path)
    parser.add_argument('--output', type=Path)
    args = parser.parse_args()
    run(args.depth, args.mixed, args.native.resolve() if args.native else None, args.output)

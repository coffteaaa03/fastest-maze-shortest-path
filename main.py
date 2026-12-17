import os

# Fastest Python 3.13 Maze Shortest-Path Solver.
# For each maze in the input file (mazes separated by one empty line), write
# the number of 4-directional moves in a shortest S->E path, or -1.
#
# Design (winner of a timing tournament over 8 mechanisms plus hybrid
# variants, alternating order, on synthetic suites mimicking the hidden
# kinds; fuzzed against a plain BFS oracle):
# - The maze bytes are translated once (C speed) to a state bytearray:
#   wall/newline 0, open 1, visited-from-S 2, visited-from-E 3. Rows keep
#   their newline as a wall column, so the stride is C+1 and left/right
#   moves can never wrap (they land on the newline wall); one zero row is
#   padded above and below, so up/down moves off the grid land on walls.
#   No bounds checks anywhere in the search.
# - Bidirectional BFS, one whole level at a time, expanding the smaller
#   frontier (biased 1.5x toward S). No distance arrays: the first time an
#   expansion touches a cell holding the other side's mark, da+db is the
#   exact shortest distance. (If that cell's true distance from the other
#   end were below the other side's current level, the expanding cell
#   itself would already have been reached from the other side, and the
#   contact would have fired one expansion earlier.) A frontier running
#   empty means no path.
# - Wall-dense mazes (>42% walls: perfect mazes, serpentine corridors,
#   dense no-path) run plain unidirectional level BFS instead: there the
#   second frontier mostly re-explores ground, and on no-path mazes it
#   explores E's whole component for nothing. The wall count that decides
#   this is one C-speed bytes.count, which also gives the zero-wall case:
#   answer is the Manhattan distance, no search at all. One-row/one-column
#   mazes are decided by a wall check between S and E.

T = bytes.maketrans(b'#.SE\n', bytes([0, 1, 2, 3, 0]))


def main():
    in_dir = os.environ.get('MAKEFUN_INPUT_DIR') or '/input'
    out_dir = os.environ.get('MAKEFUN_OUTPUT_DIR') or '/output'
    # Pick the input deterministically: first regular *.in file in
    # sorted order (listdir order is arbitrary and could surface a
    # stray non-input file first); fall back to the first regular file.
    names = sorted(n for n in os.listdir(in_dir)
                   if os.path.isfile(os.path.join(in_dir, n)))
    name = next((n for n in names if n.endswith('.in')), names[0])
    with open(os.path.join(in_dir, name), 'rb') as f:
        data = f.read()
    if b'\r' in data:  # tolerate CRLF / CR line endings
        data = data.replace(b'\r\n', b'\n').replace(b'\r', b'\n')
    data = data.rstrip(b'\n')  # any number of trailing blank lines
    out = []
    ap_out = out.append
    for mb in data.split(b'\n\n'):
        # Repeated blank lines leave a stray '\n' on a chunk edge;
        # maze rows are never empty, so stripping chunk-edge newlines
        # is safe and keeps the stride arithmetic below exact.
        mb = mb.strip(b'\n')
        if not mb:
            continue
        nl = mb.find(b'\n')
        C = nl if nl >= 0 else len(mb)
        W = C + 1
        si = mb.find(b'S')
        ei = mb.find(b'E')
        walls = mb.count(b'#')
        if walls == 0:
            sr, sc = divmod(si, W)
            er, ec = divmod(ei, W)
            ap_out(str(abs(sr - er) + abs(sc - ec)))
            continue
        if nl < 0 or C == 1:
            lo, hi = (si, ei) if si < ei else (ei, si)
            ap_out('-1' if b'#' in mb[lo:hi]
                   else str(abs(si - ei) // (W if C == 1 else 1)))
            continue
        g = bytearray(W)
        g += mb.translate(T)
        g += bytes(W + 1)
        # Integer form of walls > 42% of cells: exact at the boundary,
        # no float rounding deciding which (both correct) search runs.
        if walls * 100 > 42 * len(mb):
            # Unidirectional level BFS from S; E keeps mark 3.
            start = W + si
            g[start] = 0
            frontier = [start]
            d = 0
            ans = -1
            while frontier:
                nxt = []
                ap = nxt.append
                d += 1
                for p in frontier:
                    q = p - 1
                    v = g[q]
                    if v == 1:
                        g[q] = 0
                        ap(q)
                    elif v == 3:
                        ans = d
                        break
                    q = p + 1
                    v = g[q]
                    if v == 1:
                        g[q] = 0
                        ap(q)
                    elif v == 3:
                        ans = d
                        break
                    q = p - W
                    v = g[q]
                    if v == 1:
                        g[q] = 0
                        ap(q)
                    elif v == 3:
                        ans = d
                        break
                    q = p + W
                    v = g[q]
                    if v == 1:
                        g[q] = 0
                        ap(q)
                    elif v == 3:
                        ans = d
                        break
                if ans >= 0:
                    break
                frontier = nxt
            ap_out(str(ans))
            continue
        # Bidirectional level BFS, smaller frontier first (1.5x bias to S,
        # compared in integers: 2*len(fa) <= 3*len(fb) is the same test
        # without a float multiply on every level).
        fa = [W + si]
        fb = [W + ei]
        da = db = 0
        ans = -1
        while fa and fb:
            if 2 * len(fa) <= 3 * len(fb):
                nxt = []
                ap = nxt.append
                da += 1
                for p in fa:
                    q = p - 1
                    v = g[q]
                    if v == 1:
                        g[q] = 2
                        ap(q)
                    elif v == 3:
                        ans = da + db
                        break
                    q = p + 1
                    v = g[q]
                    if v == 1:
                        g[q] = 2
                        ap(q)
                    elif v == 3:
                        ans = da + db
                        break
                    q = p - W
                    v = g[q]
                    if v == 1:
                        g[q] = 2
                        ap(q)
                    elif v == 3:
                        ans = da + db
                        break
                    q = p + W
                    v = g[q]
                    if v == 1:
                        g[q] = 2
                        ap(q)
                    elif v == 3:
                        ans = da + db
                        break
                if ans >= 0:
                    break
                fa = nxt
            else:
                nxt = []
                ap = nxt.append
                db += 1
                for p in fb:
                    q = p - 1
                    v = g[q]
                    if v == 1:
                        g[q] = 3
                        ap(q)
                    elif v == 2:
                        ans = da + db
                        break
                    q = p + 1
                    v = g[q]
                    if v == 1:
                        g[q] = 3
                        ap(q)
                    elif v == 2:
                        ans = da + db
                        break
                    q = p - W
                    v = g[q]
                    if v == 1:
                        g[q] = 3
                        ap(q)
                    elif v == 2:
                        ans = da + db
                        break
                    q = p + W
                    v = g[q]
                    if v == 1:
                        g[q] = 3
                        ap(q)
                    elif v == 2:
                        ans = da + db
                        break
                if ans >= 0:
                    break
                fb = nxt
        ap_out(str(ans))
    stem = name[:-3] if name.endswith('.in') else name
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, stem + '.out'), 'w') as f:
        f.write('\n'.join(out) + '\n')


main()

import os
import sys

WALL = 35  # ord('#')
START = 83  # ord('S')
EXIT = 69  # ord('E')
# bytes.translate table: '#' -> 1 (blocked), everything else -> 0 (open)
_WALL_TABLE = bytes(1 if i == WALL else 0 for i in range(256))


def solve_one(rows, r, c):
    """BFS on a flat grid padded with walls. rows: list of bytes rows.
    Returns min steps S->E or -1."""
    w = c + 2
    flat = b'#' * w + b''.join(b'#' + row + b'#' for row in rows) + b'#' * w
    vis = bytearray(flat.translate(_WALL_TABLE))
    start = flat.find(b'S')
    target = flat.find(b'E')
    vis[start] = 1
    vis[target] = 2  # sentinel: reaching it ends the search
    cur = [start]
    nxt = []
    ap = nxt.append
    dist = 0
    while cur:
        dist += 1
        for u in cur:
            v = u - 1
            t = vis[v]
            if t == 0:
                vis[v] = 1
                ap(v)
            elif t == 2:
                return dist
            v = u + 1
            t = vis[v]
            if t == 0:
                vis[v] = 1
                ap(v)
            elif t == 2:
                return dist
            v = u - w
            t = vis[v]
            if t == 0:
                vis[v] = 1
                ap(v)
            elif t == 2:
                return dist
            v = u + w
            t = vis[v]
            if t == 0:
                vis[v] = 1
                ap(v)
            elif t == 2:
                return dist
        cur, nxt = nxt, cur
        nxt.clear()
        ap = nxt.append
    return -1


def solve(data):
    toks = data.split()
    t = int(toks[0])
    pos = 1
    out = []
    for _ in range(t):
        r = int(toks[pos])
        c = int(toks[pos + 1])
        pos += 2
        rows = toks[pos:pos + r]
        pos += r
        out.append(str(solve_one(rows, r, c)))
    return '\n'.join(out) + '\n'


def main():
    in_dir = '/input'
    data = None
    out_path = None
    try:
        names = os.listdir(in_dir)
    except OSError:
        names = []
    for name in names:
        if name.endswith('.in'):
            in_path = os.path.join(in_dir, name)
            with open(in_path, 'rb') as f:
                data = f.read()
            out_path = os.path.join('/output', name[:-3] + '.out')
            break
    if data is None:
        data = sys.stdin.buffer.read()
    result = solve(data)
    if out_path is not None:
        os.makedirs('/output', exist_ok=True)
        with open(out_path, 'wb') as f:
            f.write(result.encode())
    else:
        sys.stdout.write(result)


if __name__ == '__main__':
    main()

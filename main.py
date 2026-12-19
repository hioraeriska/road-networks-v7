import os
from _heapq import heappush, heappop


_WS_TO_COMMA = bytes.maketrans(b' \n', b',,')


class _Ctx:
    object_hook = None
    object_pairs_hook = None
    parse_float = float
    parse_int = int
    parse_constant = None
    strict = True
    memo = {}


def solve():
    indir = os.environ.get('MAKEFUN_INPUT_DIR', '/input')
    outdir = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
    try:
        name = os.listdir(indir)[0]
        with open(indir + '/' + name, 'rb') as f:
            data = f.read()
        outpath = outdir + '/' + name[:-3] + '.out'
    except Exception:
        import sys
        data = sys.stdin.buffer.read()
        outpath = None
    t = data.translate(_WS_TO_COMMA)
    if t[-1:] == b',':
        t = t[:-1]
    try:
        from _json import make_scanner
        a = make_scanner(_Ctx())('[' + t.decode('latin1') + ']', 0)[0]
    except Exception:
        a = list(map(int, data.split()))
    push = heappush
    pop = heappop
    out = []
    i = 1
    for _ in range(a[0]):
        n = a[i]
        m = a[i + 1]
        s = a[i + 2]
        i += 3
        hubs = a[i:i + s]
        i += s
        end = i + 3 * m
        adj = [[] for _ in range(n)]
        for u, v, w in zip(a[i:end:3], a[i + 1:end:3], a[i + 2:end:3]):
            adj[u].append(v)
            adj[u].append(w)
        maxw = None
        if m and max(a[i + 2:i + 194:3]) <= 32:
            mw = max(a[i + 2:end:3])
            if mw <= 32:
                maxw = mw
        i = end
        dist = [1 << 62] * n
        cnt = 0
        tot = 0
        if maxw is not None:
            size = maxw + 1
            buckets = [[] for _ in range(size)]
            for h in hubs:
                dist[h] = 0
                buckets[0].append(h)
            d = 0
            idx = 0
            left = s
            while left:
                bucket = buckets[idx]
                if not bucket:
                    d += 1
                    idx += 1
                    if idx == size:
                        idx = 0
                    continue
                v = bucket.pop()
                left -= 1
                if dist[v] != d:
                    continue
                cnt += 1
                tot += d
                it = iter(adj[v])
                for to, w in zip(it, it):
                    nd = d + w
                    if nd < dist[to]:
                        dist[to] = nd
                        buckets[nd % size].append(to)
                        left += 1
        else:
            heap = sorted(hubs)
            for h in hubs:
                dist[h] = 0
            while heap:
                key = pop(heap)
                d = key >> 13
                v = key & 8191
                if d != dist[v]:
                    continue
                cnt += 1
                tot += d
                it = iter(adj[v])
                for to, w in zip(it, it):
                    nd = d + w
                    if nd < dist[to]:
                        dist[to] = nd
                        push(heap, nd << 13 | to)
        out.append(str(cnt) + ' ' + str(tot))
    text = '\n'.join(out) + '\n'
    if outpath is None:
        import sys
        sys.stdout.write(text)
    else:
        with open(outpath, 'wb') as f:
            f.write(text.encode())


solve()

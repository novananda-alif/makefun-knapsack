import os, glob
from array import array
from bisect import bisect_right
def solve_case(W, ws, vs):
    base = 0
    items = []
    for w, v in zip(ws, vs):
        if v <= 0:
            continue
        if w <= 0:
            base += v
        elif w <= W:
            items.append((w, v))
    if not items:
        return base
    tw = sum(w for w, v in items)
    tv = sum(v for w, v in items)
    if tw <= W:
        return base + tv
    n = len(items)
    cap_cost = n * (W + 1)
    val_cost = n * (tv + 1)
    mitm_cost = (1 << ((n + 1) // 2)) * 4 if n <= 44 else 1 << 62
    if cap_cost <= val_cost and cap_cost <= mitm_cost:
        dp = array('q', [0]) * (W + 1)
        for w, v in items:
            for c in range(W, w - 1, -1):
                nv = dp[c - w] + v
                if nv > dp[c]:
                    dp[c] = nv
        return base + dp[W]
    if val_cost <= mitm_cost:
        INF = W + 1
        dp = array('q', [INF]) * (tv + 1)
        dp[0] = 0
        for w, v in items:
            for x in range(tv, v - 1, -1):
                nw = dp[x - v] + w
                if nw < dp[x]:
                    dp[x] = nw if nw <= W else INF
        best = 0
        for x in range(tv, -1, -1):
            if dp[x] <= W:
                best = x
                break
        return base + best
    half = n // 2
    left = [(0, 0)]
    for w, v in items[:half]:
        left += [(x + w, y + v) for x, y in left if x + w <= W]
    left.sort()
    pw = []
    pv = []
    for x, y in left:
        if not pv or y > pv[-1]:
            if pw and pw[-1] == x:
                pv[-1] = y
            else:
                pw.append(x)
                pv.append(y)
    right = [(0, 0)]
    for w, v in items[half:]:
        right += [(x + w, y + v) for x, y in right if x + w <= W]
    best = 0
    for x, y in right:
        i = bisect_right(pw, W - x) - 1
        if i >= 0 and y + pv[i] > best:
            best = y + pv[i]
    return base + best
def main():
    os.makedirs('/output', exist_ok=True)
    for path in sorted(glob.glob('/input/*.in')):
        with open(path, 'rb') as f:
            data = list(map(int, f.read().split()))
        out = []
        if data:
            t = data[0]
            p = 1
            for _ in range(t):
                n, W = data[p], data[p + 1]
                p += 2
                ws = data[p:p + 2 * n:2]
                vs = data[p + 1:p + 2 * n:2]
                p += 2 * n
                out.append(str(solve_case(W, ws, vs)))
        name = os.path.basename(path)[:-3] + '.out'
        with open('/output/' + name, 'w') as f:
            f.write('\n'.join(out) + ('\n' if out else ''))
main()

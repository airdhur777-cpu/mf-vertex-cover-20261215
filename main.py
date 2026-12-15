import os
import sys


def mis_size(adj, n):
    """Exact maximum independent set size via max-clique branch-and-bound
    (Tomita-style greedy colouring bound) on the complement graph.
    adj[i] is a bitmask of neighbours of i (i not included)."""
    if n == 0:
        return 0
    full = (1 << n) - 1
    # Complement adjacency.
    cadj = [full ^ adj[i] ^ (1 << i) for i in range(n)]

    # Greedy lower bound: repeatedly take a minimum-degree vertex of the
    # original graph (equivalently build a clique in the complement).
    best = 0
    cand = full
    cnt = 0
    while cand:
        # pick vertex with fewest neighbours inside cand
        bv = -1
        bd = 100
        m = cand
        while m:
            lsb = m & -m
            v = lsb.bit_length() - 1
            d = (adj[v] & cand).bit_count()
            if d < bd:
                bd = d
                bv = v
                if d == 0:
                    break
            m ^= lsb
        cnt += 1
        cand &= ~(adj[bv] | (1 << bv))
    best = cnt

    # Colour-sort: partition mask into colour classes (independent sets in
    # the complement = cliques in the original).  Returns vertices grouped
    # by colour with non-decreasing colour numbers; colours[i] bounds how
    # many of verts[0..i] can join a clique.
    def colour_sort(mask):
        verts = []
        colours = []
        colour = 0
        p = mask
        va = verts.append
        ca = colours.append
        while p:
            colour += 1
            q = p
            while q:
                lsb = q & -q
                v = lsb.bit_length() - 1
                va(v)
                ca(colour)
                p ^= lsb
                q ^= lsb
                q &= ~cadj[v]
        return verts, colours

    sys.setrecursionlimit(10000)

    def expand(rsize, verts, colours):
        nonlocal best
        for i in range(len(verts) - 1, -1, -1):
            if rsize + colours[i] <= best:
                return
            v = verts[i]
            av = cadj[v]
            new_mask = 0
            for j in range(i):
                u = verts[j]
                if (av >> u) & 1:
                    new_mask |= 1 << u
            if new_mask:
                nv, nc = colour_sort(new_mask)
                expand(rsize + 1, nv, nc)
            elif rsize + 1 > best:
                best = rsize + 1

    verts, colours = colour_sort(full)
    expand(0, verts, colours)
    return best


def cover_size(n, adj):
    active = 0
    for i in range(n):
        if adj[i]:
            active |= 1 << i
    total = 0
    while active:
        # Extract one connected component.
        lsb = active & -active
        comp = lsb
        frontier = lsb
        while frontier:
            nxt = 0
            m = frontier
            while m:
                b = m & -m
                nxt |= adj[b.bit_length() - 1]
                m ^= b
            frontier = nxt & active & ~comp
            comp |= frontier
        active &= ~comp
        verts = []
        m = comp
        while m:
            b = m & -m
            verts.append(b.bit_length() - 1)
            m ^= b
        k = len(verts)
        if k == 1:
            continue
        if k == 2:
            total += 1
            continue
        # Leaf stripping: a leaf belongs to some maximum independent set;
        # take it and delete it together with its neighbour.  Repeat.
        # Work on local masks.
        index = {v: i for i, v in enumerate(verts)}
        ladj = []
        for v in verts:
            mask = 0
            mm = adj[v] & comp
            while mm:
                b = mm & -mm
                mask |= 1 << index[b.bit_length() - 1]
                mm ^= b
            ladj.append(mask)
        alive = (1 << k) - 1
        taken = 0
        changed = True
        while changed:
            changed = False
            m = alive
            while m:
                b = m & -m
                m ^= b
                if not alive & b:
                    continue
                v = b.bit_length() - 1
                nbrs = ladj[v] & alive
                deg = nbrs.bit_count()
                if deg == 0:
                    taken += 1
                    alive ^= b
                    changed = True
                elif deg == 1:
                    taken += 1
                    alive &= ~(b | nbrs)
                    changed = True
        rest = []
        m = alive
        while m:
            b = m & -m
            rest.append(b.bit_length() - 1)
            m ^= b
        r = len(rest)
        if r == 0:
            mis = taken
        elif r == 1:
            mis = taken + 1
        else:
            rindex = {v: i for i, v in enumerate(rest)}
            radj = []
            for v in rest:
                mask = 0
                mm = ladj[v] & alive
                while mm:
                    b = mm & -mm
                    mask |= 1 << rindex[b.bit_length() - 1]
                    mm ^= b
                radj.append(mask)
            # Order by degree ascending so colouring picks low-degree
            # (in the original) vertices first.
            order = sorted(range(r), key=lambda i: radj[i].bit_count())
            pos = [0] * r
            for new_i, old_i in enumerate(order):
                pos[old_i] = new_i
            sadj = [0] * r
            for new_i, old_i in enumerate(order):
                mask = 0
                mm = radj[old_i]
                while mm:
                    b = mm & -mm
                    mask |= 1 << pos[b.bit_length() - 1]
                    mm ^= b
                sadj[new_i] = mask
            mis = taken + mis_size(sadj, r)
        total += k - mis
    return total


def solve(data):
    nums = list(map(int, data.split()))
    if not nums:
        return b""
    t = nums[0]
    p = 1
    out = []
    for _ in range(t):
        n = nums[p]
        m = nums[p + 1]
        p += 2
        adj = [0] * n
        for _ in range(m):
            u = nums[p]
            v = nums[p + 1]
            p += 2
            adj[u] |= 1 << v
            adj[v] |= 1 << u
        out.append(str(cover_size(n, adj)))
    return ("\n".join(out) + "\n").encode()


def main():
    if len(sys.argv) > 1:  # local testing: python3 main.py <file>
        with open(sys.argv[1], "rb") as f:
            sys.stdout.buffer.write(solve(f.read()))
        return
    try:
        names = os.listdir("/input")
    except OSError:
        names = []
    if names:
        name = names[0]
        with open(os.path.join("/input", name), "rb") as f:
            data = f.read()
        result = solve(data)
        os.makedirs("/output", exist_ok=True)
        out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
        with open(os.path.join("/output", out_name), "wb") as f:
            f.write(result)
    else:
        sys.stdout.buffer.write(solve(sys.stdin.buffer.read()))


if __name__ == "__main__":
    main()

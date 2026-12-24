"""The graph constructions of the paper.

A multigraph is a pair (n, edges): vertices 0,...,n-1 and a list of pairs, no loops.
  gamma(n, edges)       the 6-regular graph Gamma(F) of Section 6 for a simple graph F
  regular(n, edges, k)  the simple k-regular graph G^(k) of Section 7 for a multigraph G, k >= 3
  extend(...)           transports a quantum perfect matching of G to G^(k), as in Section 7
Running the file checks sizes and degrees, and compares, for d = 1 and random G, the existence of
perfect matchings of G and G^(k) (this last test needs networkx).
"""
from itertools import combinations


def degrees(n, edges):
    d = [0] * n
    for a, b in edges:
        assert a != b
        d[a] += 1
        d[b] += 1
    return d


def is_simple(edges):
    return len({frozenset(e) for e in edges}) == len(edges)


def is_connected(n, edges):
    adj = [[] for _ in range(n)]
    for a, b in edges:
        adj[a].append(b)
        adj[b].append(a)
    seen, stack = {0}, [0]
    while stack:
        for b in adj[stack.pop()]:
            if b not in seen:
                seen.add(b)
                stack.append(b)
    return len(seen) == n


# ---------------------------------------------------------------- Sections 5 and 6

def linked_multigraph(n, arcs):
    """(M(F), L(F)) for the simple graph F with n vertices and the oriented edges arcs."""
    out, inn = [0] * n, [0] * n
    for u, v in arcs:
        out[u] += 1
        inn[v] += 1
    N, M, seg, bun = 2 * n, [], {}, {}
    for v in range(n):
        for c in range(3):
            for i in range(2):
                prev, seg[v, c, i], bun[v, c, i] = 2 * v, [], []
                for _ in range(8 * out[v] + 2 * inn[v]):
                    u, w = N, N + 1
                    N += 2
                    seg[v, c, i].append(len(M))
                    M.append((prev, u))
                    bun[v, c, i].append(list(range(len(M), len(M) + 5)))
                    M += [(u, w)] * 5
                    prev = w
                seg[v, c, i].append(len(M))
                M.append((prev, 2 * v + 1))
    links, su, bu = [], dict.fromkeys(seg, 0), dict.fromkeys(seg, 0)
    for u, v in arcs:
        for c in range(3):
            for i in range(2):
                for j in range(2):
                    p, q = (u, c, i), (v, c, j)
                    links += list(zip(seg[p][su[p]:su[p] + 4], bun[q][bu[q]][:4]))
                    su[p] += 4
                    bu[q] += 1
    return N, M, links


def replace_by_blocks(N, M, links):
    edges, linked = [], {e for l in links for e in l}
    for group in [(e,) for e in range(len(M)) if e not in linked] + links:
        cut = [(0, 1), (2, 3)][:len(group)]
        edges += [(N + a, N + b) for a, b in combinations(range(7), 2) if (a, b) not in cut]
        for (x, y), e in zip(cut, group):
            edges += [(M[e][0], N + x), (M[e][1], N + y)]
        N += 7
    return N, edges


def gamma(n, arcs):
    return replace_by_blocks(*linked_multigraph(n, arcs))


# ---------------------------------------------------------------- Section 7
# Every step returns the new graph and, for every new edge, a recipe for its projection:
#   ("sum", S)  sum of the projections on the old edges in S,   ("co", S)  I minus this sum.

def split(n, edges):
    """Step 1: split all vertices of degree at least 4."""
    inc = [[] for _ in range(n)]
    for e, (a, b) in enumerate(edges):
        inc[a].append(e)
        inc[b].append(e)
    N, end, new, rec = 0, {}, [], []
    for v in range(n):
        m = len(inc[v])
        if m <= 3:
            for e in inc[v]:
                end[e, v] = N
            N += 1
            continue
        p = [N + 2 * i for i in range(m - 2)]         # p_1,w_1,p_2,w_2,...,p_{m-2}
        for pos, e in enumerate(inc[v]):
            end[e, v] = p[min(max(pos - 1, 0), m - 3)]
        for i in range(m - 3):
            new += [(p[i], p[i] + 1), (p[i] + 1, p[i + 1])]
            rec += [("co", inc[v][:i + 2]), ("sum", inc[v][:i + 2])]
        N += 2 * m - 5
    old = [(end[e, a], end[e, b]) for e, (a, b) in enumerate(edges)]
    return N, old + new, [("sum", [e]) for e in range(len(edges))] + rec


def regularize(n, edges, k):
    """Step 2: two copies, joined by gadgets that force zero projections."""
    deg, m = degrees(n, edges), len(edges)
    assert max(deg) <= k
    new = edges + [(a + n, b + n) for a, b in edges]
    rec = [("sum", [e]) for e in range(m)] * 2
    N = 2 * n
    for v in range(n):
        for _ in range(k - deg[v]):
            z, s, a, b = range(N, N + 4)
            N += 4
            new += [(z, v), (z, v + n)] + [(z, s)] * (k - 2) + [(s, a), (s, b)] + [(a, b)] * (k - 1)
            rec += [("sum", [])] * 2 + [("co", [])] + [("sum", [])] * (k - 3) + [("sum", [])] * 2
            rec += [("co", [])] + [("sum", [])] * (k - 2)
    return N, new, rec


def simplify(n, edges, k):
    """Step 3: replace every vertex by a copy of K_{k,k-1}."""
    w, slot, new, rec = 2 * k - 1, [[] for _ in range(n)], [], []
    for e, (a, b) in enumerate(edges):
        new.append((a * w + len(slot[a]), b * w + len(slot[b])))
        rec.append(("sum", [e]))
        slot[a].append(e)
        slot[b].append(e)
    for v in range(n):
        assert len(slot[v]) == k
        for i in range(k):
            for j in range(1, k):
                new.append((v * w + i, v * w + k + j - 1))
                rec.append(("sum", [slot[v][(i + j) % k]]))
    return n * w, new, rec


def regular(n, edges, k):
    n, edges, r1 = split(n, edges)
    n, edges, r2 = regularize(n, edges, k)
    n, edges, r3 = simplify(n, edges, k)
    return n, edges, (r1, r2, r3)


def extend(P, recipes, unit, nil, plus, minus):
    for rec in recipes:
        new = []
        for kind, S in rec:
            q = nil
            for e in S:
                q = plus(q, P[e])
            new.append(q if kind == "sum" else minus(unit, q))
        P = new
    return P


def size_from_6_regular(n, k):
    return 2 * (2 * k - 1) * (14 * k - 29) * n


if __name__ == "__main__":
    import random
    for name, n, arcs in [("K_1", 1, []), ("K_2", 2, [(0, 1)]), ("K_3", 3, [(0, 1), (1, 2), (0, 2)]),
                          ("K_4", 4, list(combinations(range(4), 2)))]:
        N, E = gamma(n, arcs)
        assert N == 44 * n + 2304 * len(arcs) and set(degrees(N, E)) == {6} and is_simple(E)
        print(f"Gamma({name}): {N} vertices, simple, 6-regular", end="")
        for k in (3, 4, 5):
            if len(arcs) <= 1:
                M, D, _ = regular(N, E, k)
                assert M == size_from_6_regular(N, k) and set(degrees(M, D)) == {k} and is_simple(D)
                print(f"; k={k}: {M}", end="")
        print()
    try:
        import networkx as nx
    except ImportError:
        raise SystemExit("networkx not found: random test skipped")

    def has_pm(n, edges):
        g = nx.Graph(edges)
        g.add_nodes_from(range(n))
        return 2 * len(nx.max_weight_matching(g, maxcardinality=True)) == n

    random.seed(1)
    count = {True: 0, False: 0}
    for t in range(60):
        n = random.randint(2, 6)
        G = [tuple(random.sample(range(n), 2)) for _ in range(random.randint(n - 1, 2 * n))]
        k = 3 + t % 3
        M, D, _ = regular(n, G, k)
        assert set(degrees(M, D)) == {k} and is_simple(D)
        a = has_pm(n, G)
        assert a == has_pm(M, D)
        count[a] += 1
    print("d = 1: G and G^(k) agree on 60 random multigraphs, k = 3,4,5; with/without perfect matching:",
          count[True], count[False])

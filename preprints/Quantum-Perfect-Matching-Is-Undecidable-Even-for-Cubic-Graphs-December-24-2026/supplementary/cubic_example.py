"""The cubic graph with 910 vertices of Corollary 1.4.

Checks, exactly: the graph is simple, cubic and connected; the 1365 matrices obtained from the
quantum perfect matching of K_7 on C^6 are projections that sum to the identity at every vertex;
and removing an explicit set S of 63 vertices leaves 65 components of odd order.
The edge list is written to cubic910.txt.
"""
from itertools import combinations
from exact import identity, zero, madd, is_projection
from graphs import regular, degrees, is_simple, is_connected, extend
from k7_vectors import k7

E7 = list(combinations(range(7), 2))
n, E, recipes = regular(7, E7, 3)
assert n == 910 and len(E) == 1365
assert is_simple(E) and set(degrees(n, E)) == {3} and is_connected(n, E)

P7 = k7()
P = extend([P7[e] for e in E7], recipes, identity(6), zero(6), madd, lambda p, q: madd(p, q, -1))
total = [zero(6) for _ in range(n)]
for (a, b), p in zip(E, P):
    assert is_projection(p)
    total[a], total[b] = madd(total[a], p), madd(total[b], p)
assert all(t == identity(6) for t in total)

# Vertices of the multigraph before Step 3: 0..48 and 49..97 are the two copies of the split K_7,
# and 98+4j, ..., 101+4j are the vertices z,s,a,b of the j-th gadget (0 <= j <= 20).
# Vertex x of the multigraph becomes 5x,...,5x+4; the side with three vertices is 5x,5x+1,5x+2.
S = {5 * (98 + 4 * j) + i for j in range(21) for i in range(3)}
adj = [[] for _ in range(n)]
for a, b in E:
    adj[a].append(b)
    adj[b].append(a)
seen, orders = set(S), []
for v in range(n):
    if v not in seen:
        comp, stack = 1, [v]
        seen.add(v)
        while stack:
            for b in adj[stack.pop()]:
                if b not in seen:
                    seen.add(b)
                    stack.append(b)
                    comp += 1
        orders.append(comp)
odd = sum(c % 2 for c in orders)
assert len(S) == 63 and odd == 65
with open("cubic910.txt", "w") as f:
    f.writelines(f"{a} {b}\n" for a, b in E)
print("910 vertices, 1365 edges: simple, cubic, connected")
print("quantum perfect matching on C^6: all 1365 projections and 910 vertex equations are exact")
print("|S| =", len(S), " odd components of G-S:", odd,
      " orders:", {c: orders.count(c) for c in sorted(set(orders))})
try:
    import networkx as nx
    print("maximum matching:", len(nx.max_weight_matching(nx.Graph(E), maxcardinality=True)), "edges")
except ImportError:
    pass

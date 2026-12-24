"""Exact verification of the quantum perfect matching of K_7 on C^6 (Lemma 3.2),
and of the relations PQP = P/4 for all pairs of disjoint edges (Lemma 3.1)."""
from fractions import Fraction
from itertools import combinations
from exact import ZERO, ONE, OMEGA, identity, zero, madd, mmul, scale, is_projection, ray

INF, STAR = 5, 6                                      # vertices 0,...,4 are the elements of F_5


def hat(i):
    return (1, 0) if i == INF else (i, 1)


def det(i, j):
    (a, b), (c, d) = hat(i), hat(j)
    return (a * d - b * c) % 5


def vector(i, j):
    """The vector w_ij of Lemma 3.2; coordinates are indexed by 0,...,4,INF."""
    if j == STAR:
        return [ONE if k == i else ZERO for k in range(6)]
    chi = {1: 1, 4: 1, 2: -1, 3: -1}
    return [ZERO if k in (i, j) else OMEGA[chi[det(i, j) * det(j, k) * det(k, i) % 5] % 3]
            for k in range(6)]


def k7():
    """The projections of the quantum perfect matching, indexed by the edges (i, j), i < j."""
    return {(i, j): ray(vector(i, j)) for i, j in combinations(range(7), 2)}


if __name__ == "__main__":
    P = k7()
    assert len(P) == 21 and all(is_projection(p) for p in P.values())
    for v in range(7):
        s = zero(6)
        for e, p in P.items():
            if v in e:
                s = madd(s, p)
        assert s == identity(6)
    pairs = [(e, f) for e, f in combinations(P, 2) if not set(e) & set(f)]
    for e, f in pairs:
        assert mmul(mmul(P[e], P[f]), P[e]) == scale(P[e], Fraction(1, 4))
        assert mmul(mmul(P[f], P[e]), P[f]) == scale(P[f], Fraction(1, 4))
    print("K_7: 21 projections, all 7 vertex equations hold exactly;")
    print("PQP = P/4 and QPQ = Q/4 for all", len(pairs), "pairs of disjoint edges.")

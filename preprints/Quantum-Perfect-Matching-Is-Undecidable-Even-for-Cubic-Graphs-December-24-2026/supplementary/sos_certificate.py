"""Exact verification of the identities in the proof of Lemma 4.4 and in Appendix A.

The projections on the ports and on the four edges between {x0,x1} and {y0,y1} generate an
algebra in which a word is 0 if it contains two neighbouring letters that are orthogonal, and
two equal neighbouring letters may be merged.  Traces of words are compared up to cyclic
rotation and, since only real parts occur, up to reversal.  All coefficients are rational.
"""
from collections import defaultdict
from fractions import Fraction as Fr

LETTERS = ["X0", "X1", "Y0", "Y1", "C00", "C01", "C10", "C11"]


def ends(a):                                          # the vertices among x0,x1,y0,y1 on the edge
    if a[0] == "C":
        return {"x" + a[1], "y" + a[2]}
    return {a[0].lower() + a[1]}


ORTH = {(a, b) for a in LETTERS for b in LETTERS if a != b and ends(a) & ends(b)}


def join(u, v):
    if u and v:
        if (u[-1], v[0]) in ORTH:
            return None
        if u[-1] == v[0]:
            return u + v[1:]
    return u + v


class Poly(dict):
    def __add__(p, q):
        r = defaultdict(Fr, p)
        for w, c in q.items():
            r[w] += c
        return Poly({w: c for w, c in r.items() if c})

    def __rmul__(p, c):
        return Poly({w: Fr(c) * x for w, x in p.items() if c})

    def __neg__(p):
        return -1 * p

    def __sub__(p, q):
        return p + (-1) * q

    def __mul__(p, q):
        r = defaultdict(Fr)
        for u, c in p.items():
            for v, d in q.items():
                w = join(u, v)
                if w is not None:
                    r[w] += c * d
        return Poly({w: c for w, c in r.items() if c})

    def adj(p):
        return Poly({w[::-1]: c for w, c in p.items()})


def tr(p):
    """Re tr(p), as a linear form in the traces of cyclic words."""
    r = defaultdict(Fr)
    for w, c in p.items():
        while len(w) > 1 and w[0] == w[-1]:
            w = w[:-1]
        if len(w) > 1 and (w[-1], w[0]) in ORTH:
            continue
        rot = [w[i:] + w[:i] for i in range(max(1, len(w)))]
        r[min(rot + [x[::-1] for x in rot])] += c
    return Poly({w: c for w, c in r.items() if c})


def ip(v, w):                                         # Re tr(v* w), summed over components
    if isinstance(v, tuple):
        return ip(v[0], w[0]) + ip(v[1], w[1])
    return tr(v.adj() * w)


def comb(*terms):                                     # linear combination of pairs of matrices
    r = (Poly(), Poly())
    for c, v in terms:
        r = (r[0] + c * v[0], r[1] + c * v[1])
    return r


def sq(v):
    return ip(v, v)


g = {a: Poly({(a,): Fr(1)}) for a in LETTERS}
I = Poly({(): Fr(1)})
Ax, Dx = g["X0"] + g["X1"], g["X0"] - g["X1"]
Ay, Dy = g["Y0"] + g["Y1"], g["Y0"] - g["Y1"]
C = g["C00"] + g["C01"] + g["C10"] + g["C11"]
Cx = g["C00"] + g["C01"] - g["C10"] - g["C11"]
Cy = g["C00"] + g["C10"] - g["C01"] - g["C11"]
U = Ax + Ay + 2 * C - 2 * I
delta, alpha = (Dx, Dy), (Dx * (Ax - I), Dy * (Ay - I))
beta, gamma, lam = (Dx * Ay, Dy * Ax), (Dx * C, Dy * C), (Cx * Ay, Cy * Ax)
S, T, Z = Dx * Dy, Dx * Cy + Cx * Dy, Dx * Dx + Dy * Dy
Phi = sq(delta) + 3 * ip(delta, beta) + 4 * ip(delta, lam)


def check(name, p, q=Poly()):
    assert p - q == {}, name
    print("ok  ", name)


if __name__ == "__main__":
    for A, D in ((Ax, Dx), (Ay, Dy)):
        check("(4.5)", A * A + D * D, 2 * A)
        check("(4.5)", A * D + D * A, 2 * D)
    for K in (Cx, Cy):
        check("(4.6)", C * C + K * K, 2 * C)
    for A, D, K in ((Ax, Dx, Cx), (Ay, Dy, Cy)):
        check("(4.7)", A * C, -(D * K))
        check("(4.7)", A * K, -(D * C))
    check("Phi = 4 tr(Ax+Ay) - 2 tr(Ax-Ay)^2 - tr((Ax+Ay)U^2)", Phi,
          4 * tr(Ax + Ay) - 2 * tr((Ax - Ay) * (Ax - Ay)) - tr((Ax + Ay) * U * U))
    e = {}
    e["i'"] = ip(delta, alpha)
    e["i"] = sq(alpha) - sq(delta) - 2 * sq(S) + sq(Z)
    e["ii"] = sq(beta) - 2 * ip(delta, beta) + 2 * sq(S)
    e["iii"] = sq(lam) - sq(gamma)
    e["iv"] = ip(beta, gamma) + ip(S, T)
    e["v"] = ip(alpha, lam) - ip(delta, lam) + ip(S, T)
    e["vi"] = ip(beta, lam) - 2 * ip(delta, lam) + ip(S, T)
    e["vii"] = sq(T) - 2 * ip(delta, gamma) + sq(gamma) + ip(gamma, lam)
    for n, p in e.items():
        check("relation (%s)" % n, p)
    u = comb((-1, delta), (1, alpha), (1, beta), (2, gamma))
    check("(viii): first component is Dx U", u[0], Dx * U)
    check("(viii): second component is Dy U", u[1], Dy * U)
    rhs = (2 * sq(comb((-4, delta), (3, alpha), (2, beta), (4, gamma), (1, lam)))
           + sq(comb((2, delta), (2, beta), (-2, gamma), (1, lam)))
           + 3 * sq(comb((3, beta), (2, lam))) + 9 * sq(comb((2, beta), (1, lam)))
           + 12 * sq(3 * S + T) + 6 * sq(S) + 6 * sq(Z))
    check("sum of squares (4.14), using |u| = |delta|", 42 * Phi + 12 * (sq(u) - sq(delta)), rhs)

    # The multipliers of Appendix A, checked for formal Gram matrices (no relation is used here).
    names = ["d", "a", "b", "c", "l"]

    def quad(v, scalar=1):                            # |sum v_i e_i|^2 as a form in <e_i,e_j>
        r = defaultdict(Fr)
        for i, x in enumerate(v):
            for j, y in enumerate(v):
                r[tuple(sorted((names[i], names[j])))] += Fr(scalar * x * y)
        return Poly({k: c for k, c in r.items() if c})

    G = lambda x, y: Poly({tuple(sorted((x, y))): Fr(1)})
    F = G("d", "d") + 3 * G("d", "b") + 4 * G("d", "l")
    SS, ST, TT, ZZ = G("S", "S"), G("S", "T"), G("T", "T"), G("Z", "Z")
    R = (quad((-4, 3, 2, 4, 1), 2) + quad((2, 0, 2, -2, 1)) + quad((0, 0, 3, 0, 2), 3)
         + quad((0, 0, 2, 0, 1), 9) + 12 * (9 * SS + 6 * ST + TT) + 6 * SS + 6 * ZZ)
    rel = {
        "i'": G("d", "a"),
        "i": G("a", "a") - G("d", "d") - 2 * SS + ZZ,
        "ii": G("b", "b") - 2 * G("d", "b") + 2 * SS,
        "iii": G("l", "l") - G("c", "c"),
        "iv": G("b", "c") + ST,
        "v": G("a", "l") - G("d", "l") + ST,
        "vi": G("b", "l") - 2 * G("d", "l") + ST,
        "vii": TT - 2 * G("d", "c") + G("c", "c") + G("c", "l"),
        "viii": quad((-1, 1, 1, 2, 0)) - G("d", "d"),
    }
    m = {"i'": -24, "i": 6, "ii": 63, "iii": 24, "iv": -24, "v": 12, "vi": 84, "vii": 12, "viii": 12}
    total = 42 * F
    for n in m:
        total = total + m[n] * rel[n]
    check("multipliers of Appendix A: %s" % m, total, R)

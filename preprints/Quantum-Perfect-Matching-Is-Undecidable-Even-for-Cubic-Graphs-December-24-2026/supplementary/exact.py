"""Exact arithmetic with matrices over Q(w), w = exp(2 pi i/3).

An element a + b*w is stored as the pair (a, b).  Only the standard library is used.
"""
from fractions import Fraction

ZERO, ONE = (0, 0), (1, 0)
OMEGA = {0: (1, 0), 1: (0, 1), 2: (-1, -1)}          # powers of w


def add(x, y):
    return (x[0] + y[0], x[1] + y[1])


def mul(x, y):                                        # w^2 = -1 - w
    a, b = x
    c, d = y
    return (a * c - b * d, a * d + b * c - b * d)


def conj(x):                                          # conjugate of w is -1 - w
    return (x[0] - x[1], -x[1])


def identity(n):
    return [[ONE if i == j else ZERO for j in range(n)] for i in range(n)]


def zero(n):
    return [[ZERO] * n for _ in range(n)]


def madd(p, q, c=1):
    """p + c*q for a rational number c."""
    return [[(x[0] + c * y[0], x[1] + c * y[1]) for x, y in zip(r, s)] for r, s in zip(p, q)]


def mmul(p, q):
    n, out = len(p), []
    for r in p:
        row = []
        for j in range(n):
            s = ZERO
            for k in range(n):
                if r[k] != ZERO and q[k][j] != ZERO:
                    s = add(s, mul(r[k], q[k][j]))
            row.append(s)
        out.append(row)
    return out


def scale(p, c):
    return [[(c * x[0], c * x[1]) for x in r] for r in p]


def is_projection(p):
    n = len(p)
    return all(p[i][j] == conj(p[j][i]) for i in range(n) for j in range(n)) and mmul(p, p) == p


def ray(v):
    """The projection onto the line spanned by the vector v."""
    norm = ZERO
    for x in v:
        norm = add(norm, mul(x, conj(x)))
    assert norm[1] == 0 and norm[0] > 0
    return [[tuple(Fraction(t) / norm[0] for t in mul(x, conj(y))) for y in v] for x in v]

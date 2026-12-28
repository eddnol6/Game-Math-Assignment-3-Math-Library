# Comparison helpers used by the tests. Floating point results are rarely
# exact, so rotations/inverse/etc. are checked with a small tolerance.

EPSILON = 0.00001


def f_equal(a, b, tol=0.0001):
    return abs(a - b) < tol


def near_equal(v0, v1, eps=EPSILON):
    # eps can be a single number or one tolerance per component.
    def tol(i):
        return eps[i] if hasattr(eps, "__len__") else eps

    return all(abs(v0[i] - v1[i]) <= tol(i) for i in range(len(v0)))


def mat_near_equal(a, b, eps=EPSILON):
    return all(near_equal(a[i], b[i], eps) for i in range(4))

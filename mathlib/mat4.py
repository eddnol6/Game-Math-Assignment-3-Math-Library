# Homogeneous 4x4 matrix.
#
# Matrices are stored in row-major order: m[i] is row i (a Vec4), and
# m[i][j] is the value in row i, column j.
#
# The transforms use the row-vector convention from the lab, so a point is
# transformed with M * p and the translation sits in the last row, m[3].
# See the README for the exact multiplication formulas.

from .vec4 import Vec4


class Mat4:
    __slots__ = ("rows",)

    def __init__(self, r0=None, r1=None, r2=None, r3=None):
        # With no arguments, build the identity matrix.
        # With four Vec4 rows, build the matrix from copies of those rows
        # (store them as a list of four Vec4 in self.rows).
        raise NotImplementedError

    def __repr__(self):
        return "Mat4(\n  " + ",\n  ".join(repr(r) for r in self.rows) + "\n)"

    def __hash__(self):
        return hash(tuple(self.rows))

    def __getitem__(self, i):
        # Return row i as a Vec4.
        raise NotImplementedError

    def __setitem__(self, i, value):
        # Set row i to the given Vec4.
        raise NotImplementedError

    def __mul__(self, rhs):
        # Two cases:
        #   Mat4 * Mat4  -> a new Mat4 (the combined transform)
        #   Mat4 * Vec4  -> a new Vec4 (the transformed vector)
        # Use isinstance(rhs, Mat4) to tell them apart.
        raise NotImplementedError

    def __eq__(self, rhs):
        raise NotImplementedError

    def __ne__(self, rhs):
        raise NotImplementedError

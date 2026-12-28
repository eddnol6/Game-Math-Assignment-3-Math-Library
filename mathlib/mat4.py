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
        # Identity leaves points unchanged. Otherwise copy each supplied row.
        if r0 is None and r1 is None and r2 is None and r3 is None:
            self.rows = [Vec4(1, 0, 0, 0), Vec4(0, 1, 0, 0),
                         Vec4(0, 0, 1, 0), Vec4(0, 0, 0, 1)]
        else:
            self.rows = [Vec4(r.x, r.y, r.z, r.w) for r in (r0, r1, r2, r3)]

    def __repr__(self):
        return "Mat4(\n  " + ",\n  ".join(repr(r) for r in self.rows) + "\n)"

    def __hash__(self):
        return hash(tuple(self.rows))

    def __getitem__(self, i):
        # Return the requested row.
        return self.rows[i]

    def __setitem__(self, i, value):
        # Copy the supplied row so later edits do not affect it.
        self.rows[i] = Vec4(value.x, value.y, value.z, value.w)

    def __mul__(self, rhs):
        # The lab uses row-vector mathematics despite writing M * v.
        if isinstance(rhs, Vec4):
            result = Vec4()
            for j in range(4):
                # Dot product of the vector and column j of this matrix.
                for i in range(4):
                    result[j] += self[i][j] * rhs[i]
            return result
        if isinstance(rhs, Mat4):
            result = Mat4()
            for i in range(4):
                for j in range(4):
                    # Lab convention: stored product is rhs times self.
                    result[i][j] = 0.0
                    for k in range(4):
                        result[i][j] += rhs[i][k] * self[k][j]
            return result
        return NotImplemented

    def __eq__(self, rhs):
        # Every row must match.
        if not isinstance(rhs, Mat4):
            return NotImplemented
        return self.rows == rhs.rows

    def __ne__(self, rhs):
        return not (self == rhs)

# Homogeneous 4D vector.
#
# Same idea as Vec3 but with a fourth component, w.
# Fill in every method that raises NotImplementedError.


class Vec4:
    __slots__ = ("x", "y", "z", "w")

    def __init__(self, x=0.0, y=0.0, z=0.0, w=0.0):
        # No arguments should give the zero vector.
        raise NotImplementedError

    def __repr__(self):
        return f"Vec4({self.x}, {self.y}, {self.z}, {self.w})"

    def __len__(self):
        return 4

    def __iter__(self):
        yield self.x
        yield self.y
        yield self.z
        yield self.w

    def __hash__(self):
        return hash((self.x, self.y, self.z, self.w))

    def __getitem__(self, i):
        # Return component i (0 = x, 1 = y, 2 = z, 3 = w).
        raise NotImplementedError

    def __setitem__(self, i, value):
        raise NotImplementedError

    def __neg__(self):
        raise NotImplementedError

    def __add__(self, rhs):
        raise NotImplementedError

    def __iadd__(self, rhs):
        raise NotImplementedError

    def __sub__(self, rhs):
        raise NotImplementedError

    def __isub__(self, rhs):
        raise NotImplementedError

    def __mul__(self, scalar):
        raise NotImplementedError

    __rmul__ = __mul__

    def __imul__(self, scalar):
        raise NotImplementedError

    def __eq__(self, rhs):
        raise NotImplementedError

    def __ne__(self, rhs):
        raise NotImplementedError

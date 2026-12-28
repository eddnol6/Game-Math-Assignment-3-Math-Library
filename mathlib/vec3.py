# 3D vector.
#
# Fill in every method that currently raises NotImplementedError.
# The helper methods further down (__repr__, __len__, __iter__, __hash__)
# are already done for you - they just read self.x, self.y and self.z.


class Vec3:
    __slots__ = ("x", "y", "z")

    def __init__(self, x=0.0, y=0.0, z=0.0):
        # No arguments should give the zero vector (0, 0, 0).
        # Store the components in self.x, self.y and self.z.
        raise NotImplementedError

    def __repr__(self):
        return f"Vec3({self.x}, {self.y}, {self.z})"

    def __len__(self):
        return 3

    def __iter__(self):
        yield self.x
        yield self.y
        yield self.z

    def __hash__(self):
        return hash((self.x, self.y, self.z))

    def __getitem__(self, i):
        # Return component i (0 = x, 1 = y, 2 = z).
        raise NotImplementedError

    def __setitem__(self, i, value):
        # Set component i (0 = x, 1 = y, 2 = z).
        raise NotImplementedError

    def __neg__(self):
        # Return -self.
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
        # Multiply the vector by a single number.
        raise NotImplementedError

    __rmul__ = __mul__

    def __imul__(self, scalar):
        raise NotImplementedError

    def __eq__(self, rhs):
        # Two vectors are equal when all their components match.
        raise NotImplementedError

    def __ne__(self, rhs):
        raise NotImplementedError

# 3D vector.
#
# Fill in every method that currently raises NotImplementedError.
# The helper methods further down (__repr__, __len__, __iter__, __hash__)
# are already done for you - they just read self.x, self.y and self.z.


class Vec3:
    __slots__ = ("x", "y", "z")

    def __init__(self, x=0.0, y=0.0, z=0.0):
        # Store independent components for this object.
        self.x = x
        self.y = y
        self.z = z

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
        # Index 0 is x, index 1 is y, and so on.
        return (self.x, self.y, self.z)[i]

    def __setitem__(self, i, value):
        # Select the component by index and update its value.
        if i == 0:
            self.x = value
        elif i == 1:
            self.y = value
        elif i == 2:
            self.z = value
        else:
            raise IndexError("Vector index out of range")

    def __neg__(self):
        # Reverse direction without changing the original vector.
        return Vec3(-self.x, -self.y, -self.z)

    def __add__(self, rhs):
        # Calculate each component and return a new vector.
        return Vec3(self.x + rhs.x, self.y + rhs.y, self.z + rhs.z)

    def __iadd__(self, rhs):
        # In-place operation: update this object and return it.
        self.x += rhs.x
        self.y += rhs.y
        self.z += rhs.z
        return self

    def __sub__(self, rhs):
        # Calculate each component and return a new vector.
        return Vec3(self.x - rhs.x, self.y - rhs.y, self.z - rhs.z)

    def __isub__(self, rhs):
        # In-place operation: update this object and return it.
        self.x -= rhs.x
        self.y -= rhs.y
        self.z -= rhs.z
        return self

    def __mul__(self, scalar):
        # Calculate each component and return a new vector.
        return Vec3(self.x * scalar, self.y * scalar, self.z * scalar)

    __rmul__ = __mul__

    def __imul__(self, scalar):
        # In-place operation: update this object and return it.
        self.x *= scalar
        self.y *= scalar
        self.z *= scalar
        return self

    def __eq__(self, rhs):
        # Compare all corresponding components exactly.
        if not isinstance(rhs, Vec3):
            return NotImplemented
        return self.x == rhs.x and self.y == rhs.y and self.z == rhs.z

    def __ne__(self, rhs):
        # Reuse equality and reverse the result.
        return not (self == rhs)

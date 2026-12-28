# Homogeneous 4D vector.
#
# Same idea as Vec3 but with a fourth component, w.
# Fill in every method that raises NotImplementedError.


class Vec4:
    __slots__ = ("x", "y", "z", "w")

    def __init__(self, x=0.0, y=0.0, z=0.0, w=0.0):
        # Store independent components for this object.
        self.x = x
        self.y = y
        self.z = z
        self.w = w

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
        # Index 0 is x, index 1 is y, and so on.
        return (self.x, self.y, self.z, self.w)[i]

    def __setitem__(self, i, value):
        # Select the component by index and update its value.
        if i == 0:
            self.x = value
        elif i == 1:
            self.y = value
        elif i == 2:
            self.z = value
        elif i == 3:
            self.w = value
        else:
            raise IndexError("Vector index out of range")

    def __neg__(self):
        # Reverse direction without changing the original vector.
        return Vec4(-self.x, -self.y, -self.z, -self.w)

    def __add__(self, rhs):
        # Calculate each component and return a new vector.
        return Vec4(self.x + rhs.x, self.y + rhs.y, self.z + rhs.z, self.w + rhs.w)

    def __iadd__(self, rhs):
        # In-place operation: update this object and return it.
        self.x += rhs.x
        self.y += rhs.y
        self.z += rhs.z
        self.w += rhs.w
        return self

    def __sub__(self, rhs):
        # Calculate each component and return a new vector.
        return Vec4(self.x - rhs.x, self.y - rhs.y, self.z - rhs.z, self.w - rhs.w)

    def __isub__(self, rhs):
        # In-place operation: update this object and return it.
        self.x -= rhs.x
        self.y -= rhs.y
        self.z -= rhs.z
        self.w -= rhs.w
        return self

    def __mul__(self, scalar):
        # Calculate each component and return a new vector.
        return Vec4(self.x * scalar, self.y * scalar, self.z * scalar, self.w * scalar)

    __rmul__ = __mul__

    def __imul__(self, scalar):
        # In-place operation: update this object and return it.
        self.x *= scalar
        self.y *= scalar
        self.z *= scalar
        self.w *= scalar
        return self

    def __eq__(self, rhs):
        # Compare all corresponding components exactly.
        if not isinstance(rhs, Vec4):
            return NotImplemented
        return self.x == rhs.x and self.y == rhs.y and self.z == rhs.z and self.w == rhs.w

    def __ne__(self, rhs):
        # Reuse equality and reverse the result.
        return not (self == rhs)

# Functions that are not part of the vector/matrix classes.

from .vec3 import Vec3
from .vec4 import Vec4
from .mat4 import Mat4


# --- vectors (dot, length and normalize work for Vec3 and Vec4) ---

def dot(a, b):
    raise NotImplementedError


def length(v):
    raise NotImplementedError


def normalize(v):
    # Return a vector pointing the same way but with length 1.
    raise NotImplementedError


def cross(a, b):
    # Cross product of two Vec3.
    raise NotImplementedError


# --- matrices ---

def transpose(m):
    raise NotImplementedError


def determinant(m):
    raise NotImplementedError


def inverse(m):
    # Return the inverse of m. If m cannot be inverted (determinant is 0),
    # return the identity matrix instead.
    raise NotImplementedError


def rotationx(rad):
    # Rotation around the X axis, angle in radians.
    raise NotImplementedError


def rotationy(rad):
    raise NotImplementedError


def rotationz(rad):
    raise NotImplementedError


# --- optional (not required to pass the lab) ---

def rotationaxis(v, rad):
    # Rotation around an arbitrary axis v (expected to be normalized).
    raise NotImplementedError


def perspective(fovy, aspect, near, far):
    # Right-handed perspective projection. fovy is in radians.
    raise NotImplementedError


def lookat(eye, at, up):
    # Right-handed view matrix looking from eye towards at.
    raise NotImplementedError

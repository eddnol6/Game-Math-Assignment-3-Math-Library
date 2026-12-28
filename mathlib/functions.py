import math

# Functions that are not part of the vector/matrix classes.

from .vec3 import Vec3
from .vec4 import Vec4
from .mat4 import Mat4


# --- vectors (dot, length and normalize work for Vec3 and Vec4) ---

def dot(a, b):
    # Multiply matching components and add the products.
    if len(a) != len(b):
        raise ValueError("Vector dimensions must match")
    result = 0.0
    for i in range(len(a)):
        result += a[i] * b[i]
    return result


def length(v):
    # Pythagoras: sqrt(x squared + y squared + ...).
    return math.sqrt(dot(v, v))


def normalize(v):
    # Divide every component by the length to obtain length 1.
    magnitude = length(v)
    if magnitude == 0:
        # The zero vector has no direction; leave it zero.
        return v * 0.0
    return v * (1.0 / magnitude)


def cross(a, b):
    # The result is perpendicular to both input vectors.
    return Vec3(a.y * b.z - a.z * b.y,
                a.z * b.x - a.x * b.z,
                a.x * b.y - a.y * b.x)


# --- matrices ---

def transpose(m):
    # Swap row and column indices across the diagonal.
    result = Mat4()
    for i in range(4):
        for j in range(4):
            result[i][j] = m[j][i]
    return result


def determinant(m):
    # Eliminate entries below the diagonal on a copy of the matrix.
    rows = [list(m[i]) for i in range(4)]
    result = 1.0
    for i in range(4):
        # Choose the largest available pivot to reduce rounding errors.
        pivot = max(range(i, 4), key=lambda r: abs(rows[r][i]))
        if rows[pivot][i] == 0:
            return 0.0
        if pivot != i:
            rows[i], rows[pivot] = rows[pivot], rows[i]
            result = -result  # Swapping rows changes determinant sign.
        result *= rows[i][i]
        for r in range(i + 1, 4):
            factor = rows[r][i] / rows[i][i]
            for j in range(i, 4):
                rows[r][j] -= factor * rows[i][j]
    # A triangular matrix has determinant equal to its diagonal product.
    return result


def inverse(m):
    # Gauss-Jordan elimination: attach identity to the right of m.
    # Perform the same row operations on both halves until [I | inverse].
    rows = [list(m[i]) + list(Mat4()[i]) for i in range(4)]
    for i in range(4):
        # Find a nonzero pivot in this column, swapping rows if needed.
        pivot = max(range(i, 4), key=lambda r: abs(rows[r][i]))
        if rows[pivot][i] == 0:
            return Mat4()  # Singular matrix: lab requires identity.
        rows[i], rows[pivot] = rows[pivot], rows[i]
        divisor = rows[i][i]
        # Divide the whole pivot row so its diagonal entry becomes 1.
        for j in range(8):
            rows[i][j] /= divisor
        # Subtract multiples of the pivot row to make other entries zero.
        for r in range(4):
            if r != i:
                factor = rows[r][i]
                for j in range(8):
                    rows[r][j] -= factor * rows[i][j]
    # The right half now contains the inverse.
    return Mat4(*(Vec4(*row[4:]) for row in rows))


def rotationx(rad):
    # X stays fixed; rotate the Y and Z coordinates.
    c = math.cos(rad)
    s = math.sin(rad)
    return Mat4(Vec4(1, 0, 0, 0), Vec4(0, c, s, 0),
                Vec4(0, -s, c, 0), Vec4(0, 0, 0, 1))


def rotationy(rad):
    # Y stays fixed; rotate the X and Z coordinates.
    c = math.cos(rad)
    s = math.sin(rad)
    return Mat4(Vec4(c, 0, -s, 0), Vec4(0, 1, 0, 0),
                Vec4(s, 0, c, 0), Vec4(0, 0, 0, 1))


def rotationz(rad):
    # Z stays fixed; rotate the X and Y coordinates.
    c = math.cos(rad)
    s = math.sin(rad)
    return Mat4(Vec4(c, s, 0, 0), Vec4(-s, c, 0, 0),
                Vec4(0, 0, 1, 0), Vec4(0, 0, 0, 1))


# --- optional (not required to pass the lab) ---

def rotationaxis(v, rad):
    # Rodrigues rotation formula, transposed for row-vector storage.
    x, y, z = v
    c = math.cos(rad)
    s = math.sin(rad)
    t = 1 - c
    return Mat4(Vec4(c+x*x*t, x*y*t+z*s, x*z*t-y*s, 0),
                Vec4(y*x*t-z*s, c+y*y*t, y*z*t+x*s, 0),
                Vec4(z*x*t+y*s, z*y*t-x*s, c+z*z*t, 0),
                Vec4(0, 0, 0, 1))


def perspective(fovy, aspect, near, far):
    # Convert view-space coordinates into homogeneous clip coordinates.
    # The field of view is in radians, as specified by the lab.
    f = 1 / math.tan(fovy / 2)
    return Mat4(Vec4(f/aspect, 0, 0, 0), Vec4(0, f, 0, 0),
                Vec4(0, 0, (far+near)/(near-far), -1),
                Vec4(0, 0, 2*far*near/(near-far), 0))


def lookat(eye, at, up):
    # Construct the camera's three perpendicular unit axes.
    z = normalize(eye - at)
    x = normalize(cross(up, z))
    y = cross(z, x)
    # The final row moves the camera position to the origin.
    return Mat4(Vec4(x.x, y.x, z.x, 0), Vec4(x.y, y.y, z.y, 0),
                Vec4(x.z, y.z, z.z, 0),
                Vec4(-dot(x, eye), -dot(y, eye), -dot(z, eye), 1))

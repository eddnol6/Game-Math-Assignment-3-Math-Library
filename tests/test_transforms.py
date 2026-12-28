"""Tests that mix vectors and matrices together."""

from mathlib import Vec4, Mat4
from tests.helpers import near_equal


def test_transform_point_and_vector():
    m = Mat4(
        Vec4(1.0, 0.0, 0.0, 0.0),
        Vec4(0.0, 1.0, 0.0, 0.0),
        Vec4(0.0, 0.0, 1.0, 0.0),
        Vec4(1.0, 2.0, 3.0, 1.0),
    )
    v0 = Vec4(1.0, 0.0, 0.0, 1.0)
    assert m * v0 == Vec4(2.0, 2.0, 3.0, 1.0)

    v0 = Vec4(1.0, 0.0, 0.0, 0.0)
    _ = m * v0
    assert v0 == Vec4(1.0, 0.0, 0.0, 0.0)

    m0 = Mat4(
        Vec4(1.0, 0.0, 0.0, 0.0),
        Vec4(0.0, 1.0, 0.0, 0.0),
        Vec4(0.0, 0.0, 1.0, 0.0),
        Vec4(1.0, 2.0, 3.0, 1.0),
    )
    out = m0 * Vec4(0.0, 0.0, 0.0, 1.0)
    assert near_equal(out, Vec4(1.0, 2.0, 3.0, 1.0), Vec4(1e-5, 1e-5, 1e-5, 1e-5))

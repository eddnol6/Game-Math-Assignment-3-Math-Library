"""Tests for the Vec3 class and the vector functions."""

from mathlib import Vec3, dot, cross, length, normalize
from tests.helpers import f_equal, near_equal


def test_construction_and_equality():
    v0 = Vec3(1.0, 2.0, 3.0)
    v1 = Vec3(4.0, 3.0, 2.0)
    v2 = Vec3(v0.x, v0.y, v0.z)
    v3 = Vec3(v1.x, v1.y, v1.z)
    assert v0 == v2
    assert v1 == v3
    assert v0 != v1
    assert v2 != v3
    assert v0 == Vec3(1.0, 2.0, 3.0)


def test_assignment():
    v0 = Vec3(1.0, 2.0, 3.0)
    v1 = Vec3(4.0, 3.0, 2.0)
    v2 = v1
    assert v2 == v1
    v2 = v0
    assert v2 == v0


def test_negation():
    v0 = Vec3(1.0, 2.0, 3.0)
    v2 = Vec3(1.0, 2.0, 3.0)
    v0 = -v0
    assert v0 == Vec3(-1.0, -2.0, -3.0)
    v0 = -v0
    assert v0 == v2


def test_compound_assignment():
    v0 = Vec3(1.0, 2.0, 3.0)
    v3 = Vec3(4.0, 3.0, 2.0)
    v2 = Vec3(1.0, 2.0, 3.0)
    v2 += v3
    assert v2 == Vec3(5.0, 5.0, 5.0)
    v2 -= v3
    assert v2 == v0
    v2 *= 2.0
    assert v2 == Vec3(2.0, 4.0, 6.0)


def test_binary_operators():
    v0 = Vec3(1.0, 2.0, 3.0)
    v1 = Vec3(4.0, 3.0, 2.0)
    assert v0 + v1 == Vec3(5.0, 5.0, 5.0)
    assert v0 - v1 == Vec3(-3.0, -1.0, 1.0)
    assert v0 * 2.0 == Vec3(2.0, 4.0, 6.0)


def test_component_access():
    v2 = Vec3(2.0, 3.0, 4.0)
    assert v2.x == 2.0
    assert v2.y == 3.0
    assert v2.z == 4.0
    assert v2 == Vec3(2.0, 3.0, 4.0)
    v2.x, v2.y, v2.z = 1.0, 2.0, 3.0
    assert v2[0] == 1.0
    assert v2[1] == 2.0
    assert v2[2] == 3.0
    assert v2 == Vec3(1.0, 2.0, 3.0)
    v2[0], v2[1], v2[2] = 5.0, 6.0, 7.0
    assert v2 == Vec3(5.0, 6.0, 7.0)


def test_length():
    v2 = Vec3(1.0, 2.0, 3.0)
    assert f_equal(length(v2), 3.74165738, 0.0001)


def test_cross():
    v0 = Vec3(1.0, 0.0, 0.0)
    v1 = Vec3(0.0, 0.0, 1.0)
    assert near_equal(cross(v0, v1), Vec3(0.0, -1.0, 0.0), Vec3(1e-5, 1e-5, 1e-5))


def test_dot():
    v0 = Vec3(1.0, 0.0, 0.0)
    assert dot(v0, Vec3(1.0, 0.0, 0.0)) == 1.0
    assert dot(v0, Vec3(-1.0, 0.0, 0.0)) == -1.0
    assert dot(v0, Vec3(0.0, 1.0, 0.0)) == 0.0


def test_normalize():
    v0 = Vec3(2.5, 0.0, 0.0)
    assert normalize(v0) == Vec3(1.0, 0.0, 0.0)

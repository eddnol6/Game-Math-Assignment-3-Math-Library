"""Tests for the Vec4 class and the vector functions."""

from mathlib import Vec4, dot, length, normalize
from tests.helpers import f_equal


def test_construction_and_equality():
    v0 = Vec4(1.0, 2.0, 3.0, 4.0)
    v1 = Vec4(4.0, 3.0, 2.0, 1.0)
    v2 = Vec4(v0.x, v0.y, v0.z, v0.w)
    v3 = Vec4(v1.x, v1.y, v1.z, v1.w)
    assert v0 == v2
    assert v1 == v3
    assert v0 != v1
    assert v2 != v3
    assert v0 == Vec4(1.0, 2.0, 3.0, 4.0)


def test_assignment():
    v0 = Vec4(1.0, 2.0, 3.0, 4.0)
    v1 = Vec4(4.0, 3.0, 2.0, 1.0)
    v2 = v1
    assert v2 == v1
    v2 = v0
    assert v2 == v0


def test_negation():
    v0 = Vec4(1.0, 2.0, 3.0, 4.0)
    v2 = Vec4(1.0, 2.0, 3.0, 4.0)
    v0 = -v0
    assert v0 == Vec4(-1.0, -2.0, -3.0, -4.0)
    v0 = -v0
    assert v0 == v2


def test_compound_assignment():
    v0 = Vec4(1.0, 2.0, 3.0, 4.0)
    v3 = Vec4(4.0, 3.0, 2.0, 1.0)
    v2 = Vec4(1.0, 2.0, 3.0, 4.0)
    v2 += v3
    assert v2 == Vec4(5.0, 5.0, 5.0, 5.0)
    v2 -= v3
    assert v2 == v0
    v2 *= 2.0
    assert v2 == Vec4(2.0, 4.0, 6.0, 8.0)


def test_binary_operators():
    v0 = Vec4(1.0, 2.0, 3.0, 4.0)
    v1 = Vec4(4.0, 3.0, 2.0, 1.0)
    assert v0 + v1 == Vec4(5.0, 5.0, 5.0, 5.0)
    assert v0 - v1 == Vec4(-3.0, -1.0, 1.0, 3.0)
    assert v0 * 2.0 == Vec4(2.0, 4.0, 6.0, 8.0)


def test_component_access():
    v2 = Vec4(2.0, 3.0, 4.0, 5.0)
    assert v2.x == 2.0
    assert v2.y == 3.0
    assert v2.z == 4.0
    assert v2.w == 5.0
    assert v2 == Vec4(2.0, 3.0, 4.0, 5.0)
    v2.x, v2.y, v2.z, v2.w = 1.0, 2.0, 3.0, 4.0
    assert v2[0] == 1.0
    assert v2[1] == 2.0
    assert v2[2] == 3.0
    assert v2[3] == 4.0
    assert v2 == Vec4(1.0, 2.0, 3.0, 4.0)
    v2[0], v2[1], v2[2], v2[3] = 5.0, 6.0, 7.0, 8.0
    assert v2 == Vec4(5.0, 6.0, 7.0, 8.0)


def test_length():
    v2 = Vec4(1.0, 2.0, 3.0, 5.0)
    assert f_equal(length(v2), 6.244997998, 0.0001)


def test_dot():
    v0 = Vec4(1.0, 0.0, 0.0, 0.0)
    assert dot(v0, Vec4(1.0, 0.0, 0.0, 0.0)) == 1.0
    assert dot(v0, Vec4(-1.0, 0.0, 0.0, 0.0)) == -1.0
    assert dot(v0, Vec4(0.0, 1.0, 0.0, 0.0)) == 0.0


def test_normalize():
    v0 = Vec4(2.5, 0.0, 0.0, 0.0)
    assert normalize(v0) == Vec4(1.0, 0.0, 0.0, 0.0)

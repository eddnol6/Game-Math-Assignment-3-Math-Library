"""Tests for the Mat4 class and the matrix functions."""

import pytest

from mathlib import (
    Vec3,
    Vec4,
    Mat4,
    normalize,
    inverse,
    transpose,
    determinant,
    rotationx,
    rotationy,
    rotationz,
    rotationaxis,
)
from tests.helpers import f_equal, near_equal, mat_near_equal


def _e4():
    return Vec4(1e-5, 1e-5, 1e-5, 1e-5)


def _p_one_two_three():
    return Vec4(1.0, 2.0, 3.0, 1.0)


def _trans123():
    return Mat4(
        Vec4(1.0, 0.0, 0.0, 0.0),
        Vec4(0.0, 1.0, 0.0, 0.0),
        Vec4(0.0, 0.0, 1.0, 0.0),
        _p_one_two_three(),
    )


def _rot_one_x_trans123():
    return _trans123() * rotationx(1.0)


def test_identity_and_construction():
    identity = Mat4()
    m0 = Mat4(identity[0], identity[1], identity[2], identity[3])
    assert m0 == Mat4()
    assert m0 == identity


def test_multiply_by_identity():
    assert _trans123() * Mat4() == _trans123()


def test_point_transform():
    result = _trans123() * Vec4(0.0, 0.0, 0.0, 1.0)
    assert result == _p_one_two_three()


def test_multiplication_order():
    m = _rot_one_x_trans123()
    e4 = _e4()
    assert mat_near_equal(
        m,
        Mat4(
            Vec4(1.0, 0.0, 0.0, 0.0),
            Vec4(0.0, 0.540302, 0.841471, 0.0),
            Vec4(0.0, -0.841471, 0.540302, 0.0),
            Vec4(1.0, 2.0, 3.0, 1.0),
        ),
    )
    assert near_equal(m * Vec4(0.0, 0.0, 0.0, 1.0), _p_one_two_three(), e4)
    assert near_equal(m * Vec4(1.0, 0.0, 0.0, 1.0), Vec4(2.0, 2.0, 3.0, 1.0), e4)
    assert near_equal(
        m * Vec4(0.0, 1.0, 0.0, 1.0), Vec4(1.0, 2.540302, 3.841471, 1.0), e4
    )


def test_inverse():
    m0 = inverse(_rot_one_x_trans123())
    assert mat_near_equal(
        m0,
        Mat4(
            Vec4(1.0, 0.0, 0.0, 0.0),
            Vec4(0.0, 0.540302, -0.841471, 0.0),
            Vec4(0.0, 0.841471, 0.540302, 0.0),
            Vec4(-1.0, -3.605018, 0.062035, 1.0),
        ),
    )


def test_transpose():
    m0 = transpose(_rot_one_x_trans123())
    assert mat_near_equal(
        m0,
        Mat4(
            Vec4(1.0, 0.0, 0.0, 1.0),
            Vec4(0.0, 0.540302, -0.841471, 2.0),
            Vec4(0.0, 0.841471, 0.540302, 3.0),
            Vec4(0.0, 0.0, 0.0, 1.0),
        ),
    )


def test_rotationx():
    assert mat_near_equal(
        rotationx(2.0),
        Mat4(
            Vec4(1.0, 0.0, 0.0, 0.0),
            Vec4(0.0, -0.416147, 0.909297, 0.0),
            Vec4(0.0, -0.909297, -0.416147, 0.0),
            Vec4(0.0, 0.0, 0.0, 1.0),
        ),
    )


def test_rotationy():
    assert mat_near_equal(
        rotationy(-1.7),
        Mat4(
            Vec4(-0.128845, 0.0, 0.991665, 0.0),
            Vec4(0.0, 1.0, 0.0, 0.0),
            Vec4(-0.991665, 0.0, -0.128845, 0.0),
            Vec4(0.0, 0.0, 0.0, 1.0),
        ),
    )


def test_rotationz():
    assert mat_near_equal(
        rotationz(3.1),
        Mat4(
            Vec4(-0.999135, 0.041581, 0.0, 0.0),
            Vec4(-0.041581, -0.999135, 0.0, 0.0),
            Vec4(0.0, 0.0, 1.0, 0.0),
            Vec4(0.0, 0.0, 0.0, 1.0),
        ),
    )


@pytest.mark.optional
def test_rotationaxis():
    axis = normalize(Vec3(1.0, 0.2, 2.0))
    assert mat_near_equal(
        rotationaxis(axis, -2.53652),
        Mat4(
            Vec4(-0.460861, -0.434427, 0.773873, 0.0),
            Vec4(0.579067, -0.807997, -0.108734, 0.0),
            Vec4(0.672524, 0.398013, 0.623936, 0.0),
            Vec4(0.0, 0.0, 0.0, 1.0),
        ),
    )


def test_component_access():
    m0 = Mat4(
        Vec4(2.0, 0.0, 0.0, 0.0),
        Vec4(0.0, 2.0, 0.0, 0.0),
        Vec4(0.0, 0.0, 2.0, 0.0),
        Vec4(0.0, 0.0, 0.0, 1.0),
    )
    m1 = Mat4()
    m1[0] = Vec4(2.0, 0.0, 0.0, 0.0)
    m1[1] = Vec4(0.0, 2.0, 0.0, 0.0)
    m1[2] = Vec4(0.0, 0.0, 2.0, 0.0)
    m1[3] = Vec4(0.0, 0.0, 0.0, 1.0)
    assert m0 == m1
    assert m0[0] == Vec4(2.0, 0.0, 0.0, 0.0)
    assert m0[1] == Vec4(0.0, 2.0, 0.0, 0.0)
    assert m0[2] == Vec4(0.0, 0.0, 2.0, 0.0)
    assert m0[3] == Vec4(0.0, 0.0, 0.0, 1.0)


def test_determinant():
    assert f_equal(1.0, determinant(_rot_one_x_trans123()), 0.0001)

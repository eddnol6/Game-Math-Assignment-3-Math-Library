"""Optional tests for perspective and lookat. These are not required to
pass the lab. Skip them with:  pytest -m "not optional"
"""

import pytest

from mathlib import Vec3, Vec4, Mat4, perspective, lookat
from tests.helpers import mat_near_equal

pytestmark = pytest.mark.optional


def test_lookat_rh():
    eye = Vec3(3.0, 2.0, 10.0)
    at = Vec3(3.0, 2.0, 2.0)
    up = Vec3(0.0, 1.0, 0.0)
    assert mat_near_equal(
        lookat(eye, at, up),
        Mat4(
            Vec4(1.0, 0.0, 0.0, 0.0),
            Vec4(0.0, 1.0, 0.0, 0.0),
            Vec4(0.0, 0.0, 1.0, 0.0),
            Vec4(-3.0, -2.0, -10.0, 1.0),
        ),
    )


def test_perspective_rh():
    assert mat_near_equal(
        perspective(70.0, 3.0 / 4.0, 0.1, 50.0),
        Mat4(
            Vec4(2.814039, 0.0, 0.0, 0.0),
            Vec4(0.0, 2.11053, 0.0, 0.0),
            Vec4(0.0, 0.0, -1.004008, -1.0),
            Vec4(0.0, 0.0, -0.2004008, 0.0),
        ),
    )

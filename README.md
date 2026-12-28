# Lab 3 - Maths library

A small 3D maths library in Python: 3D vectors, homogeneous 4D vectors, and
4x4 matrices, plus the operations you need for basic graphics transforms. This
is the kind of thing every game or rendering project needs.

The lab is graded by the tests. When they all pass, you are done.


## What to do

Open the files in the `mathlib/` folder and replace every

```python
raise NotImplementedError
```

with a working implementation. The method and function names are already there,
so don't rename them or change their arguments - the tests rely on them.

You don't need to write a report.

Files to complete:

* `mathlib/vec3.py` - the `Vec3` class
* `mathlib/vec4.py` - the `Vec4` class
* `mathlib/mat4.py` - the `Mat4` class
* `mathlib/functions.py` - the standalone functions (dot, length, normalize,
  cross, transpose, determinant, inverse, the rotation matrices, ...)

`perspective`, `lookat` and `rotationaxis` are optional (see the bottom of this
file).


## Running the tests

You need pytest. From the project folder:

```
pip install -r requirements.txt
pytest
```

When everything works you should see `34 passed`. While you are still working,
most will fail - that is expected.

You can also run one file or one test at a time, which is handy when you are
working through them:

```
pytest tests/test_vec3.py
pytest tests/test_mat4.py::test_inverse
```

To leave out the optional tests:

```
pytest -m "not optional"
```

In PyCharm / IntelliJ you can also right-click the `tests` folder and choose
"Run pytest in tests".


## Things to watch out for

These are the rules the tests expect, so read them before you start.

* Matrices are stored row by row. `m[i]` is row `i` (a `Vec4`) and `m[i][j]`
  is the value in row `i`, column `j`.
* Transforms use the row-vector convention from the original lab. A point is
  transformed with `M * p`, and the translation part sits in the last row,
  `m[3]`. Concretely:
  * `M * v` (vector): `out[j] = sum over i of m[i][j] * v[i]`
  * `A * B` (matrix): `out[i][j] = sum over k of B[i][k] * A[k][j]`, which
    means `A * B` applies `A` first and then `B`.
* `==` compares components exactly, like the C++ `operator==` did. You don't
  need any tolerance in it - the tests already allow for rounding where it
  matters (rotations, inverse, and so on).
* Angles are in radians.
* `inverse` should return the identity matrix if the matrix can't be inverted
  (its determinant is 0).


## What each class and function does

### Vec3 (`vec3.py`)

Components: `x`, `y`, `z`.

* `Vec3()` / `Vec3(x, y, z)` - construct a vector (no args = zero vector)
* `v[i]` and `v[i] = value` - read/write a component (0..2)
* `-v`, `a + b`, `a - b`, `a * scalar` and the in-place `+=`, `-=`, `*=`
* `a == b`, `a != b`

### Vec4 (`vec4.py`)

Same as `Vec3` but with four components `x, y, z, w` and indices 0..3.

### Mat4 (`mat4.py`)

Four `Vec4` rows.

* `Mat4()` - identity matrix
* `Mat4(r0, r1, r2, r3)` - build from four rows
* `m[i]` and `m[i] = row` - read/write a row (0..3)
* `A * B` - matrix product
* `M * v` - transform a vector
* `A == B`, `A != B`

### Functions (`functions.py`)

* `dot(a, b)` - dot product (works for `Vec3` and `Vec4`)
* `length(v)` - length of a vector
* `normalize(v)` - same direction, length 1
* `cross(a, b)` - cross product of two `Vec3`
* `transpose(m)`
* `determinant(m)`
* `inverse(m)` - inverse, or identity on failure
* `rotationx(rad)`, `rotationy(rad)`, `rotationz(rad)` - rotation about an axis
* `rotationaxis(v, rad)` - rotation about an arbitrary (normalized) axis -
  optional
* `perspective(fovy, aspect, near, far)` - optional
* `lookat(eye, at, up)` - optional
* `rotationaxis(v, rad)` - optional (listed above, under the matrix functions)

Everything can be imported from the package directly:

```python
from mathlib import Vec3, Vec4, Mat4, dot, cross, length, normalize, inverse
```


## Optional part

`perspective`, `lookat` and `rotationaxis` aren't required. Their tests are
marked `optional` and are skipped if you run `pytest -m "not optional"`. Do them
if you want the extra practice; `perspective` and `lookat` are both
right-handed.


## Layout

```
mathlib/   the library you fill in
tests/     the tests (please don't edit these)
```

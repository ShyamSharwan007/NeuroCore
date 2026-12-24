import operator

import numpy as np
import pytest

from neurocore import Tensor


def assert_tensor(actual, expected):
    expected = np.asarray(expected, dtype=np.float64)
    assert isinstance(actual, Tensor)
    assert isinstance(actual.data, np.ndarray)
    assert actual.shape == expected.shape
    assert actual.ndim == expected.ndim
    assert actual.dtype == np.float64
    np.testing.assert_array_equal(actual.data, expected)


@pytest.mark.parametrize("value", [3, [3], [[1, 2], [3, 4]], np.arange(4, dtype=np.float32)])
def test_construction(value):
    x = Tensor(value)
    assert_tensor(x, value)
    assert "Tensor(" in repr(x)
    assert f"shape={x.shape}" in repr(x)
    assert "dtype=float64" in repr(x)


def test_independent_writable_storage():
    source = np.array([1.0, 2.0])
    x = Tensor(source)
    source[0] = 99
    assert_tensor(x, [1, 2])
    clone = Tensor(x)
    result = x + 1
    x.data[1] = 8
    assert_tensor(x, [1, 8])
    assert_tensor(clone, [1, 2])
    assert_tensor(result, [2, 3])
    assert source[1] == 2


@pytest.mark.parametrize("op", [operator.add, operator.sub, operator.mul, operator.truediv])
@pytest.mark.parametrize("value", [2.0, [[2, 4], [5, 8]]])
def test_operand_order(op, value):
    a = np.asarray(value, dtype=np.float64)
    x = Tensor(a)
    for scalar in (10, 10.0, np.float64(10), Tensor(10)):
        assert_tensor(op(x, scalar), op(a, 10.0))
        assert_tensor(op(scalar, x), op(10.0, a))


@pytest.mark.parametrize("op", [operator.add, operator.sub, operator.mul, operator.truediv])
def test_batch_and_bias(op):
    batch = np.array([[1., 2.], [3., 4.]])
    bias = np.array([10., 20.])
    assert_tensor(op(Tensor(batch), Tensor(bias)), op(batch, bias))
    with pytest.raises(ValueError):
        op(Tensor(batch), Tensor([1, 2, 3]))


def test_negation():
    for a in (np.array(3.), np.array([1., -2.])):
        assert_tensor(-Tensor(a), -a)


def test_rectangular_product_and_bias():
    x = np.array([[1., 2., 3.], [4., 5., 6.]])
    w = np.array([[1., 0.], [0., 1.], [1., 1.]])
    b = np.array([10., 20.])
    assert_tensor(Tensor(x) @ Tensor(w), x @ w)
    assert_tensor(Tensor(x) @ Tensor(w) + Tensor(b), x @ w + b)
    assert_tensor(Tensor(w) @ Tensor(x), w @ x)
    assert_tensor(x @ Tensor(w), x @ w)


def test_batched_product_broadcasts_leading_axes():
    x = np.arange(12, dtype=np.float64).reshape(2, 2, 3)
    w = np.arange(12, dtype=np.float64).reshape(1, 3, 4)
    assert_tensor(Tensor(x) @ Tensor(w), x @ w)


@pytest.mark.parametrize("low_rank", [2, [1, 2]])
def test_matmul_requires_two_matrix_axes(low_rank):
    matrix = Tensor(np.eye(2))
    with pytest.raises(ValueError, match="rank"):
        matrix @ Tensor(low_rank)
    with pytest.raises(ValueError, match="rank"):
        Tensor(low_rank) @ matrix


@pytest.mark.parametrize("right", [(2, 4), (5, 3, 4)])
def test_incompatible_inner_or_batch_dimensions(right):
    with pytest.raises(ValueError):
        Tensor(np.ones((2, 2, 3))) @ Tensor(np.ones(right))

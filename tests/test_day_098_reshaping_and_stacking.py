import numpy as np
import pytest
from learning.numpy.day_098_reshaping_and_stacking import (
    combine_features,
    safe_reshape,
    stack_datasets,
)


def test_safe_reshape_valid():
    arr = np.arange(12)
    reshaped = safe_reshape(arr, (3, 4))
    assert reshaped.shape == (3, 4)
    assert np.array_equal(reshaped.flatten(), arr)


def test_safe_reshape_infer_dimension():
    arr = np.arange(12)
    reshaped = safe_reshape(arr, (3, -1))
    assert reshaped.shape == (3, 4)


def test_safe_reshape_invalid_shape():
    arr = np.arange(10)
    with pytest.raises(ValueError, match="Cannot reshape array"):
        safe_reshape(arr, (3, 4))


def test_combine_features():
    f1 = np.array([1.0, 2.0, 3.0])
    f2 = np.array([4.0, 5.0, 6.0])
    target = np.array([10.0, 20.0, 30.0])

    X, y = combine_features([f1, f2], target)

    assert X.shape == (3, 2)
    assert y.shape == (3, 1)
    np.testing.assert_array_equal(X[:, 0], f1)
    np.testing.assert_array_equal(X[:, 1], f2)
    np.testing.assert_array_equal(y.ravel(), target)


def test_stack_datasets_vstack():
    a = np.array([1, 2, 3])
    b = np.array([4, 5, 6])
    result = stack_datasets([a, b], method="vstack")
    assert result.shape == (2, 3)
    np.testing.assert_array_equal(result[0], a)
    np.testing.assert_array_equal(result[1], b)


def test_stack_datasets_hstack():
    a = np.array([[1], [2]])
    b = np.array([[3], [4]])
    result = stack_datasets([a, b], method="hstack")
    assert result.shape == (2, 2)


def test_stack_datasets_dstack():
    a = np.ones((2, 2))
    b = np.zeros((2, 2))
    result = stack_datasets([a, b], method="dstack")
    assert result.shape == (2, 2, 2)


def test_stack_datasets_invalid():
    with pytest.raises(ValueError, match="Array list cannot be empty"):
        stack_datasets([])

    with pytest.raises(ValueError, match="Unsupported stacking method"):
        stack_datasets([np.array([1])], method="invalid_method")

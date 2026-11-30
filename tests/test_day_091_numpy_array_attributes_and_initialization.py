import numpy as np
import pytest
from learning.numpy.day_091_numpy_array_attributes_and_initialization import NumPyArrayAnalyzer


def test_create_filled_array():
    arr = NumPyArrayAnalyzer.create_filled_array((2, 3), 7.5, dtype=np.float32)
    assert arr.shape == (2, 3)
    assert arr.dtype == np.float32
    assert np.all(arr == 7.5)


def test_create_linear_grid():
    grid = NumPyArrayAnalyzer.create_linear_grid(0.0, 1.0, 5)
    expected = np.array([0.0, 0.25, 0.5, 0.75, 1.0])
    assert grid.shape == (5,)
    assert np.allclose(grid, expected)


def test_create_identity_matrix():
    eye_mat = NumPyArrayAnalyzer.create_identity_matrix(3)
    assert eye_mat.shape == (3, 3)
    assert np.array_equal(eye_mat, np.array([[1.0, 0.0, 0.0], [0.0, 1.0, 0.0], [0.0, 0.0, 1.0]]))


def test_get_array_attributes():
    arr = np.array([[1, 2, 3], [4, 5, 6]], dtype=np.int32)
    attrs = NumPyArrayAnalyzer.get_array_attributes(arr)

    assert attrs["ndim"] == 2
    assert attrs["shape"] == (2, 3)
    assert attrs["size"] == 6
    assert attrs["dtype"] == "int32"
    assert attrs["itemsize"] == 4
    assert attrs["nbytes"] == 24
    assert attrs["strides"] == (12, 4)


def test_reshape_and_cast_valid():
    arr = np.arange(12, dtype=np.int64)
    reshaped = NumPyArrayAnalyzer.reshape_and_cast(arr, (3, 4), np.float64)
    assert reshaped.shape == (3, 4)
    assert reshaped.dtype == np.float64
    assert np.array_equal(reshaped[0], [0.0, 1.0, 2.0, 3.0])


def test_reshape_and_cast_invalid():
    arr = np.arange(10)
    with pytest.raises(ValueError, match="Cannot reshape array"):
        NumPyArrayAnalyzer.reshape_and_cast(arr, (3, 4), np.int32)

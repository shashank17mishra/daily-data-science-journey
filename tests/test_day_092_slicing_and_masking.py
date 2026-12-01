import pytest
import numpy as np
from learning.numpy.day_092_slicing_and_masking import (
    filter_by_range,
    replace_outliers,
    extract_subgrid,
    conditional_update
)

def test_filter_by_range():
    arr = np.array([1, 5, 10, 15, 20])
    filtered = filter_by_range(arr, 5, 15)
    np.testing.assert_array_equal(filtered, np.array([5, 10, 15]))

def test_replace_outliers():
    arr = np.array([1, 10, 100, 5, -50])
    cleaned = replace_outliers(arr, 0, 20, 0.0)
    expected = np.array([1, 10, 0, 5, 0])
    np.testing.assert_array_equal(cleaned, expected)

def test_extract_subgrid():
    matrix = np.arange(16).reshape(4, 4)
    sub = extract_subgrid(matrix, 1, 3, 1, 3)
    expected = np.array([
        [5, 6],
        [9, 10]
    ])
    np.testing.assert_array_equal(sub, expected)

def test_extract_subgrid_invalid_ndim():
    arr = np.array([1, 2, 3])
    with pytest.raises(ValueError, match="Input array must be 2-dimensional."):
        extract_subgrid(arr, 0, 1, 0, 1)

def test_conditional_update():
    matrix = np.array([
        [1, 5],
        [10, 20]
    ])
    updated = conditional_update(matrix, 8, 2)
    expected = np.array([
        [1, 5],
        [20, 40]
    ])
    np.testing.assert_array_equal(updated, expected)

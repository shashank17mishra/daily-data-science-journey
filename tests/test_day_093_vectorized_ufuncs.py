import numpy as np
import pytest
from learning.numpy.day_093_vectorized_ufuncs import (
    compute_scaled_sigmoid,
    aggregate_statistics,
    cumulative_operations,
    apply_custom_ufunc,
)

def test_compute_scaled_sigmoid():
    arr = np.array([0.0, 1.0, -1.0])
    res = compute_scaled_sigmoid(arr, scale=1.0)
    expected = 1.0 / (1.0 + np.exp(-arr))
    np.testing.assert_allclose(res, expected, rtol=1e-5)

    # Test zero scaling
    res_zero = compute_scaled_sigmoid(arr, scale=0.0)
    np.testing.assert_allclose(res_zero, [0.5, 0.5, 0.5])


def test_aggregate_statistics():
    arr = np.array([[1, 2], [3, 4]])
    total_sum, total_prod, mean_val, std_val = aggregate_statistics(arr)
    assert total_sum == 10.0
    assert total_prod == 24.0
    assert mean_val == 2.5
    assert pytest.approx(std_val, 0.01) == 1.118


def test_cumulative_operations():
    arr = np.array([1, 2, 3, 4])
    cum_sum, cum_prod = cumulative_operations(arr)
    np.testing.assert_array_equal(cum_sum, [1, 3, 6, 10])
    np.testing.assert_array_equal(cum_prod, [1, 2, 6, 24])


def test_apply_custom_ufunc():
    arr = np.array([0, 1, 2, 3])
    res = apply_custom_ufunc(arr)
    # x^2 - 2x + 1 -> (0)=1, (1)=0, (2)=1, (3)=4
    expected = np.array([1, 0, 1, 4])
    np.testing.assert_array_equal(res, expected)

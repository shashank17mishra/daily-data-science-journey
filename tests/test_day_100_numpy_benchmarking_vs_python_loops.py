"""
Tests for Day 100: NumPy Benchmarking vs Python Loops
"""

import numpy as np
import pytest
from learning.numpy.day_100_numpy_benchmarking_vs_python_loops import (
    measure_execution_time,
    numpy_apply_threshold,
    numpy_dot_product,
    numpy_elementwise_add,
    python_apply_threshold,
    python_dot_product,
    python_elementwise_add,
    run_benchmark_suite,
)


def test_elementwise_addition_equivalence():
    py_a = [1.0, 2.5, 3.2]
    py_b = [4.0, 5.5, 6.8]
    np_a = np.array(py_a)
    np_b = np.array(py_b)

    py_res = python_elementwise_add(py_a, py_b)
    np_res = numpy_elementwise_add(np_a, np_b)

    assert py_res == pytest.approx([5.0, 8.0, 10.0])
    np.testing.assert_allclose(py_res, np_res)


def test_elementwise_addition_mismatch_raises():
    with pytest.raises(ValueError, match="identical lengths"):
        python_elementwise_add([1.0, 2.0], [3.0])

    with pytest.raises(ValueError, match="identical shapes"):
        numpy_elementwise_add(np.array([1.0, 2.0]), np.array([3.0]))


def test_dot_product_equivalence():
    py_a = [1.0, 2.0, 3.0]
    py_b = [4.0, 5.0, 6.0]
    np_a = np.array(py_a)
    np_b = np.array(py_b)

    py_res = python_dot_product(py_a, py_b)
    np_res = numpy_dot_product(np_a, np_b)

    expected = 32.0
    assert py_res == pytest.approx(expected)
    assert np_res == pytest.approx(expected)


def test_dot_product_mismatch_raises():
    with pytest.raises(ValueError, match="identical lengths"):
        python_dot_product([1.0], [2.0, 3.0])

    with pytest.raises(ValueError, match="identical shapes"):
        numpy_dot_product(np.array([1.0]), np.array([2.0, 3.0]))


def test_apply_threshold_equivalence():
    py_data = [0.1, 0.7, 0.4, 0.9, 0.5]
    np_data = np.array(py_data)
    threshold = 0.5

    py_res = python_apply_threshold(py_data, threshold)
    np_res = numpy_apply_threshold(np_data, threshold)

    expected = [0.7, 0.9]
    assert py_res == expected
    np.testing.assert_allclose(py_res, np_res)


def test_measure_execution_time():
    def dummy_func():
        return sum(range(100))

    exec_time = measure_execution_time(dummy_func, runs=3)
    assert isinstance(exec_time, float)
    assert exec_time > 0.0


def test_run_benchmark_suite():
    results = run_benchmark_suite(size=1000, runs=2)
    expected_keys = ["elementwise_addition", "dot_product", "threshold_filtering"]

    for key in expected_keys:
        assert key in results
        assert "python_sec" in results[key]
        assert "numpy_sec" in results[key]
        assert "speedup" in results[key]
        assert results[key]["python_sec"] > 0
        assert results[key]["numpy_sec"] > 0
        assert results[key]["speedup"] > 0

"""
Day 100: NumPy Benchmarking vs Python Loops

This module demonstrates performance benchmarking of vectorized NumPy operations
versus standard Python loop constructs across common computational tasks:
element-wise addition, dot product, and array filtering.
"""

import time
from typing import Dict, List
import numpy as np


def python_elementwise_add(a: List[float], b: List[float]) -> List[float]:
    """Perform element-wise addition using standard Python list comprehension."""
    if len(a) != len(b):
        raise ValueError("Input lists must have identical lengths.")
    return [x + y for x, y in zip(a, b)]


def numpy_elementwise_add(a: np.ndarray, b: np.ndarray) -> np.ndarray:
    """Perform element-wise addition using NumPy vectorization."""
    if a.shape != b.shape:
        raise ValueError("Input arrays must have identical shapes.")
    return a + b


def python_dot_product(a: List[float], b: List[float]) -> float:
    """Calculate the dot product of two vectors using standard Python loops."""
    if len(a) != len(b):
        raise ValueError("Input lists must have identical lengths.")
    return sum(x * y for x, y in zip(a, b))


def numpy_dot_product(a: np.ndarray, b: np.ndarray) -> float:
    """Calculate the dot product of two vectors using NumPy vectorization."""
    if a.shape != b.shape:
        raise ValueError("Input arrays must have identical shapes.")
    return float(np.dot(a, b))


def python_apply_threshold(data: List[float], threshold: float) -> List[float]:
    """Filter elements greater than threshold using standard Python list comprehension."""
    return [x for x in data if x > threshold]


def numpy_apply_threshold(data: np.ndarray, threshold: float) -> np.ndarray:
    """Filter elements greater than threshold using NumPy boolean indexing."""
    return data[data > threshold]


def measure_execution_time(func, *args, runs: int = 5) -> float:
    """
    Measure the minimum execution time of a callable across multiple runs.

    Args:
        func: Callable to benchmark.
        *args: Arguments to pass to the callable.
        runs: Number of benchmark repetitions.

    Returns:
        Minimum execution time in seconds.
    """
    best_time = float("inf")
    for _ in range(runs):
        start = time.perf_counter()
        func(*args)
        elapsed = time.perf_counter() - start
        if elapsed < best_time:
            best_time = elapsed
    return best_time


def run_benchmark_suite(size: int = 10000, runs: int = 3) -> Dict[str, Dict[str, float]]:
    """
    Run benchmark comparison between standard Python loops and NumPy vectorized functions.

    Args:
        size: Number of elements in the test dataset.
        runs: Number of iterations per operation timer.

    Returns:
        Dictionary containing execution times and speedup multipliers for each operation.
    """
    rng = np.random.default_rng(42)
    np_a = rng.random(size)
    np_b = rng.random(size)
    py_a = np_a.tolist()
    py_b = np_b.tolist()

    results = {}

    # 1. Element-wise Addition
    t_py_add = measure_execution_time(python_elementwise_add, py_a, py_b, runs=runs)
    t_np_add = measure_execution_time(numpy_elementwise_add, np_a, np_b, runs=runs)
    add_py_out = python_elementwise_add(py_a, py_b)
    add_np_out = numpy_elementwise_add(np_a, np_b)
    np.testing.assert_allclose(add_py_out, add_np_out, rtol=1e-5, atol=1e-8)

    results["elementwise_addition"] = {
        "python_sec": t_py_add,
        "numpy_sec": t_np_add,
        "speedup": t_py_add / t_np_add if t_np_add > 0 else 0.0,
    }

    # 2. Dot Product
    t_py_dot = measure_execution_time(python_dot_product, py_a, py_b, runs=runs)
    t_np_dot = measure_execution_time(numpy_dot_product, np_a, np_b, runs=runs)
    dot_py_out = python_dot_product(py_a, py_b)
    dot_np_out = numpy_dot_product(np_a, np_b)
    np.testing.assert_allclose(dot_py_out, dot_np_out, rtol=1e-5, atol=1e-8)

    results["dot_product"] = {
        "python_sec": t_py_dot,
        "numpy_sec": t_np_dot,
        "speedup": t_py_dot / t_np_dot if t_np_dot > 0 else 0.0,
    }

    # 3. Threshold Filtering
    threshold = 0.5
    t_py_thresh = measure_execution_time(python_apply_threshold, py_a, threshold, runs=runs)
    t_np_thresh = measure_execution_time(numpy_apply_threshold, np_a, threshold, runs=runs)
    thresh_py_out = python_apply_threshold(py_a, threshold)
    thresh_np_out = numpy_apply_threshold(np_a, threshold)
    np.testing.assert_allclose(thresh_py_out, thresh_np_out, rtol=1e-5, atol=1e-8)

    results["threshold_filtering"] = {
        "python_sec": t_py_thresh,
        "numpy_sec": t_np_thresh,
        "speedup": t_py_thresh / t_np_thresh if t_np_thresh > 0 else 0.0,
    }

    return results

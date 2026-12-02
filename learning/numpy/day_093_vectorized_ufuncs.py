import numpy as np
from typing import Tuple

def compute_scaled_sigmoid(arr: np.ndarray, scale: float = 1.0) -> np.ndarray:
    """Compute a scaled sigmoid activation function vectorially using ufuncs."""
    # Prevent overflow by clipping large negative values
    clipped = np.clip(arr * scale, -500.0, 500.0)
    return 1.0 / (1.0 + np.exp(-clipped))


def aggregate_statistics(arr: np.ndarray) -> Tuple[float, float, float, float]:
    """Compute sum, product, mean, and standard deviation using ufunc methods."""
    flat = arr.ravel()
    total_sum = np.add.reduce(flat)
    total_prod = np.multiply.reduce(flat)
    mean_val = np.mean(flat)
    std_val = np.std(flat)
    return float(total_sum), float(total_prod), float(mean_val), float(std_val)


def cumulative_operations(arr: np.ndarray) -> Tuple[np.ndarray, np.ndarray]:
    """Compute cumulative sum and cumulative product."""
    flat = arr.ravel()
    cum_sum = np.add.accumulate(flat)
    cum_prod = np.multiply.accumulate(flat)
    return cum_sum, cum_prod


def apply_custom_ufunc(arr: np.ndarray) -> np.ndarray:
    """Apply a custom python function using np.frompyfunc or np.vectorize."""
    # Custom quadratic function: f(x) = x^2 - 2x + 1
    quad_func = np.vectorize(lambda x: x**2 - 2 * x + 1)
    return quad_func(arr)

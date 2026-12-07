"""
Day 97: NumPy Axis-wise Aggregations

This module demonstrates axis-wise aggregations in NumPy, including sums,
means, standard deviations, min/max, and normalization along specific axes using keepdims.
"""

from typing import Dict, Union, Tuple
import numpy as np


def compute_feature_stats(data: np.ndarray) -> Dict[str, np.ndarray]:
    """
    Computes statistical aggregations along axis 0 (across samples)
    and axis 1 (across features) for a 2D array.

    Parameters:
        data (np.ndarray): 2D array of shape (n_samples, n_features).

    Returns:
        Dict[str, np.ndarray]: Dictionary containing feature_means, feature_stds,
                               sample_means, and sample_stds.
    """
    if not isinstance(data, np.ndarray):
        raise TypeError("Input data must be a numpy.ndarray.")
    if data.ndim != 2:
        raise ValueError("Input data must be a 2D numpy array.")

    return {
        "feature_means": np.mean(data, axis=0),
        "feature_stds": np.std(data, axis=0),
        "sample_means": np.mean(data, axis=1),
        "sample_stds": np.std(data, axis=1),
    }


def normalize_features_zscore(data: np.ndarray, axis: int = 0, eps: float = 1e-8) -> np.ndarray:
    """
    Performs Z-score normalization along a specified axis using keepdims=True.

    Parameters:
        data (np.ndarray): N-dimensional input array.
        axis (int): Axis along which to calculate mean and std.
        eps (float): Small float added to std to prevent division by zero.

    Returns:
        np.ndarray: Normalized array of the same shape as input data.
    """
    if not isinstance(data, np.ndarray):
        raise TypeError("Input data must be a numpy.ndarray.")

    mean = np.mean(data, axis=axis, keepdims=True)
    std = np.std(data, axis=axis, keepdims=True)

    return (data - mean) / (std + eps)


def aggregate_multidimensional(data: np.ndarray, axes: Union[int, Tuple[int, ...]]) -> Dict[str, np.ndarray]:
    """
    Performs sum, mean, min, and max aggregations over specified axis or axes.

    Parameters:
        data (np.ndarray): N-dimensional input array.
        axes (Union[int, Tuple[int, ...]]): Axis or axes along which to aggregate.

    Returns:
        Dict[str, np.ndarray]: Aggregated metrics (sum, mean, min, max).
    """
    if not isinstance(data, np.ndarray):
        raise TypeError("Input data must be a numpy.ndarray.")

    return {
        "sum": np.sum(data, axis=axes),
        "mean": np.mean(data, axis=axes),
        "min": np.min(data, axis=axes),
        "max": np.max(data, axis=axes),
    }

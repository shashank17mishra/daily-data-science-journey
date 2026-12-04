import numpy as np
from typing import Tuple, Optional


def normalize_features(data: np.ndarray, mean: np.ndarray, std: np.ndarray) -> np.ndarray:
    """Standardizes input data using per-feature mean and standard deviation via broadcasting.

    Args:
        data: Input array of shape (N, F) or (N, H, W, C).
        mean: Mean array compatible with data features.
        std: Standard deviation array compatible with data features.

    Returns:
        Normalized array with zero mean and unit variance per feature/channel.
    """
    safe_std = np.where(std == 0, 1e-8, std)
    return (data - mean) / safe_std


def compute_pairwise_distances(X: np.ndarray, Y: np.ndarray) -> np.ndarray:
    """Computes pairwise Euclidean distances between points in X and Y using broadcasting.

    Args:
        X: Array of shape (M, D) representing M points of dimension D.
        Y: Array of shape (N, D) representing N points of dimension D.

    Returns:
        Distance matrix of shape (M, N) containing pairwise Euclidean distances.
    """
    diff = X[:, np.newaxis, :] - Y[np.newaxis, :, :]
    return np.sqrt(np.sum(diff ** 2, axis=-1))


def apply_channel_weights(images: np.ndarray, weights: np.ndarray) -> np.ndarray:
    """Applies 1D channel weights to a 4D batch of images (N, H, W, C) via broadcasting.

    Args:
        images: Array of shape (N, H, W, C).
        weights: Array of shape (C,) representing weights per channel.

    Returns:
        Weighted images array of shape (N, H, W, C).
    """
    if weights.ndim != 1 or weights.shape[0] != images.shape[-1]:
        raise ValueError("Weights dimension must match channel count of images.")
    reshaped_weights = weights.reshape((1, 1, 1, -1))
    return images * reshaped_weights


def check_broadcast_compatible(shape1: Tuple[int, ...], shape2: Tuple[int, ...]) -> Tuple[bool, Optional[Tuple[int, ...]]]:
    """Determines whether two array shapes are broadcast compatible according to NumPy rules
    and returns the resulting broadcast shape.

    Args:
        shape1: Shape tuple of the first array.
        shape2: Shape tuple of the second array.

    Returns:
        Tuple of (is_compatible, output_shape). If incompatible, output_shape is None.
    """
    len1, len2 = len(shape1), len(shape2)
    max_len = max(len1, len2)

    padded1 = (1,) * (max_len - len1) + shape1
    padded2 = (1,) * (max_len - len2) + shape2

    result_shape = []
    for d1, d2 in zip(padded1, padded2):
        if d1 == d2:
            result_shape.append(d1)
        elif d1 == 1:
            result_shape.append(d2)
        elif d2 == 1:
            result_shape.append(d1)
        else:
            return False, None

    return True, tuple(result_shape)

"""
Day 095: NumPy Linear Algebra & Matrix Dot Product

This module provides basic linear algebra operations using NumPy, including vector dot products,
matrix multiplication, feature linear transformations, and square matrix property analysis.
"""

from typing import Any, Dict, Optional, Union
import numpy as np


def compute_dot_product(v1: np.ndarray, v2: np.ndarray) -> float:
    """Compute the scalar dot product of two 1D vectors.

    Args:
        v1: First input vector (1D array).
        v2: Second input vector (1D array).

    Returns:
        Scalar result of the dot product as a float.

    Raises:
        ValueError: If inputs are not 1D vectors or have different lengths.
    """
    v1_arr = np.asarray(v1, dtype=np.float64)
    v2_arr = np.asarray(v2, dtype=np.float64)

    if v1_arr.ndim != 1 or v2_arr.ndim != 1:
        raise ValueError("Both inputs must be 1D vectors.")
    if v1_arr.shape[0] != v2_arr.shape[0]:
        raise ValueError(
            f"Vector dimensions mismatch: {v1_arr.shape} vs {v2_arr.shape}."
        )

    return float(np.dot(v1_arr, v2_arr))


def matrix_multiply(a: np.ndarray, b: np.ndarray) -> np.ndarray:
    """Perform matrix multiplication (dot product) between two 2D matrices.

    Args:
        a: Left matrix of shape (M, K).
        b: Right matrix of shape (K, N).

    Returns:
        Resulting matrix of shape (M, N).

    Raises:
        ValueError: If inputs are not 2D matrices or inner dimensions do not match.
    """
    a_arr = np.asarray(a, dtype=np.float64)
    b_arr = np.asarray(b, dtype=np.float64)

    if a_arr.ndim != 2 or b_arr.ndim != 2:
        raise ValueError("Both inputs must be 2D matrices.")
    if a_arr.shape[1] != b_arr.shape[0]:
        raise ValueError(
            f"Cannot multiply matrices with inner shape mismatch: {a_arr.shape} and {b_arr.shape}."
        )

    return np.matmul(a_arr, b_arr)


def transform_features(
    features: np.ndarray,
    weights: np.ndarray,
    bias: Optional[np.ndarray] = None,
) -> np.ndarray:
    """Transform feature vectors using a weight matrix and optional bias vector.

    Computes Output = Features @ Weights^T + Bias

    Args:
        features: Batch of feature vectors of shape (N, D_in).
        weights: Transformation weight matrix of shape (D_out, D_in).
        bias: Optional bias vector of shape (D_out,).

    Returns:
        Transformed array of shape (N, D_out).

    Raises:
        ValueError: If dimensions of features, weights, or bias do not match expected shapes.
    """
    f_arr = np.asarray(features, dtype=np.float64)
    w_arr = np.asarray(weights, dtype=np.float64)

    if f_arr.ndim != 2 or w_arr.ndim != 2:
        raise ValueError("features and weights must both be 2D matrices.")
    if f_arr.shape[1] != w_arr.shape[1]:
        raise ValueError(
            f"Feature dimension mismatch: features dim {f_arr.shape[1]} vs weights dim {w_arr.shape[1]}."
        )

    output = np.matmul(f_arr, w_arr.T)

    if bias is not None:
        b_arr = np.asarray(bias, dtype=np.float64)
        if b_arr.ndim != 1 or b_arr.shape[0] != w_arr.shape[0]:
            raise ValueError(
                f"Bias dimension mismatch: expected ({w_arr.shape[0]},), got {b_arr.shape}."
            )
        output = output + b_arr

    return output


def analyze_matrix(matrix: np.ndarray) -> Dict[str, Any]:
    """Compute fundamental linear algebra properties of a square matrix.

    Args:
        matrix: Square 2D numpy array of shape (N, N).

    Returns:
        Dictionary containing:
            - 'trace': Sum of diagonal elements.
            - 'determinant': Matrix determinant.
            - 'frobenius_norm': Matrix Frobenius norm.
            - 'is_invertible': Boolean flag indicating invertibility.
            - 'inverse': Inverse matrix if invertible, else None.

    Raises:
        ValueError: If matrix is not a 2D square matrix.
    """
    m_arr = np.asarray(matrix, dtype=np.float64)
    if m_arr.ndim != 2 or m_arr.shape[0] != m_arr.shape[1]:
        raise ValueError("Input matrix must be a 2D square matrix.")

    det = float(np.linalg.det(m_arr))
    trace = float(np.trace(m_arr))
    fro_norm = float(np.linalg.norm(m_arr, ord="fro"))
    is_inv = not np.isclose(det, 0.0)

    inv_matrix = np.linalg.inv(m_arr) if is_inv else None

    return {
        "trace": trace,
        "determinant": det,
        "frobenius_norm": fro_norm,
        "is_invertible": is_inv,
        "inverse": inv_matrix,
    }

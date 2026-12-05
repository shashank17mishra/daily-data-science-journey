"""
Tests for Day 095: NumPy Linear Algebra & Matrix Dot Product
"""

import numpy as np
import pytest
from learning.numpy.day_095_matrix_dot_product import (
    analyze_matrix,
    compute_dot_product,
    matrix_multiply,
    transform_features,
)


def test_compute_dot_product_success():
    v1 = np.array([1.0, 2.0, 3.0])
    v2 = np.array([4.0, 5.0, 6.0])
    result = compute_dot_product(v1, v2)
    assert result == pytest.approx(32.0)


def test_compute_dot_product_invalid_dimensions():
    v1 = np.array([1.0, 2.0])
    v2 = np.array([1.0, 2.0, 3.0])
    with pytest.raises(ValueError, match="Vector dimensions mismatch"):
        compute_dot_product(v1, v2)

    v3_2d = np.array([[1.0, 2.0], [3.0, 4.0]])
    with pytest.raises(ValueError, match="Both inputs must be 1D vectors"):
        compute_dot_product(v3_2d, v1)


def test_matrix_multiply_success():
    a = np.array([[1.0, 2.0], [3.0, 4.0]])
    b = np.array([[2.0, 0.0], [1.0, 3.0]])
    expected = np.array([[4.0, 6.0], [10.0, 12.0]])
    result = matrix_multiply(a, b)
    np.testing.assert_allclose(result, expected)


def test_matrix_multiply_shape_mismatch():
    a = np.array([[1.0, 2.0, 3.0], [4.0, 5.0, 6.0]])
    b = np.array([[1.0, 2.0], [3.0, 4.0]])
    with pytest.raises(ValueError, match="Cannot multiply matrices"):
        matrix_multiply(a, b)


def test_transform_features_without_bias():
    features = np.array([[1.0, 2.0], [3.0, 4.0]])
    weights = np.array([[0.5, -0.5], [1.0, 2.0]])
    expected = np.array([[-0.5, 5.0], [-0.5, 11.0]])
    result = transform_features(features, weights)
    np.testing.assert_allclose(result, expected)


def test_transform_features_with_bias():
    features = np.array([[1.0, 2.0]])
    weights = np.array([[2.0, 1.0], [0.0, 3.0]])
    bias = np.array([1.0, -2.0])
    expected = np.array([[5.0, 4.0]])
    result = transform_features(features, weights, bias)
    np.testing.assert_allclose(result, expected)


def test_transform_features_invalid_bias_shape():
    features = np.array([[1.0, 2.0]])
    weights = np.array([[2.0, 1.0], [0.0, 3.0]])
    invalid_bias = np.array([1.0, 2.0, 3.0])
    with pytest.raises(ValueError, match="Bias dimension mismatch"):
        transform_features(features, weights, invalid_bias)


def test_analyze_matrix_invertible():
    matrix = np.array([[4.0, 7.0], [2.0, 6.0]])
    analysis = analyze_matrix(matrix)

    assert analysis["trace"] == pytest.approx(10.0)
    assert analysis["determinant"] == pytest.approx(10.0)
    assert analysis["is_invertible"] is True
    assert analysis["inverse"] is not None

    identity = np.eye(2)
    reconstructed = np.matmul(matrix, analysis["inverse"])
    np.testing.assert_allclose(reconstructed, identity, atol=1e-7)


def test_analyze_matrix_singular():
    matrix = np.array([[1.0, 2.0], [2.0, 4.0]])
    analysis = analyze_matrix(matrix)

    assert analysis["trace"] == pytest.approx(5.0)
    assert analysis["determinant"] == pytest.approx(0.0)
    assert analysis["is_invertible"] is False
    assert analysis["inverse"] is None

import numpy as np
import pytest
from learning.numpy.day_097_axis_wise_aggregations import (
    compute_feature_stats,
    normalize_features_zscore,
    aggregate_multidimensional,
)


def test_compute_feature_stats_shape_and_values():
    data = np.array([
        [1.0, 2.0, 3.0],
        [4.0, 5.0, 6.0]
    ])
    stats = compute_feature_stats(data)

    np.testing.assert_allclose(stats["feature_means"], np.array([2.5, 3.5, 4.5]))
    np.testing.assert_allclose(stats["sample_means"], np.array([2.0, 5.0]))
    assert stats["feature_means"].shape == (3,)
    assert stats["sample_means"].shape == (2,)


def test_compute_feature_stats_invalid_type_and_dim():
    with pytest.raises(TypeError):
        compute_feature_stats([[1, 2], [3, 4]])

    with pytest.raises(ValueError):
        compute_feature_stats(np.array([1, 2, 3]))


def test_normalize_features_zscore():
    data = np.array([
        [10.0, 100.0],
        [20.0, 200.0],
        [30.0, 300.0]
    ])
    normalized = normalize_features_zscore(data, axis=0)

    assert normalized.shape == data.shape
    np.testing.assert_allclose(np.mean(normalized, axis=0), np.zeros(2), atol=1e-6)
    np.testing.assert_allclose(np.std(normalized, axis=0), np.ones(2), atol=1e-6)


def test_normalize_features_zscore_zero_std():
    data = np.ones((4, 4))
    normalized = normalize_features_zscore(data, axis=0)
    assert not np.isnan(normalized).any()
    np.testing.assert_allclose(normalized, np.zeros((4, 4)), atol=1e-5)


def test_aggregate_multidimensional_3d():
    data = np.arange(24).reshape((2, 3, 4))
    res = aggregate_multidimensional(data, axes=(0, 2))

    assert res["sum"].shape == (3,)
    assert res["mean"].shape == (3,)
    assert res["min"].shape == (3,)
    assert res["max"].shape == (3,)
    np.testing.assert_allclose(res["mean"], np.mean(data, axis=(0, 2)))


def test_aggregate_multidimensional_type_error():
    with pytest.raises(TypeError):
        aggregate_multidimensional([1, 2, 3], axes=0)

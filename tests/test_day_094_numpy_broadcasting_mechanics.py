import pytest
import numpy as np
from learning.numpy.day_094_numpy_broadcasting_mechanics import (
    normalize_features,
    compute_pairwise_distances,
    apply_channel_weights,
    check_broadcast_compatible,
)


def test_normalize_features_2d():
    data = np.array([[10.0, 20.0], [20.0, 40.0], [30.0, 60.0]])
    mean = np.array([20.0, 40.0])
    std = np.array([10.0, 20.0])
    expected = np.array([[-1.0, -1.0], [0.0, 0.0], [1.0, 1.0]])

    result = normalize_features(data, mean, std)
    np.testing.assert_allclose(result, expected)


def test_compute_pairwise_distances():
    X = np.array([[0.0, 0.0], [3.0, 4.0]])
    Y = np.array([[0.0, 0.0], [0.0, 4.0], [3.0, 0.0]])
    
    result = compute_pairwise_distances(X, Y)
    assert result.shape == (2, 3)
    
    expected = np.array([
        [0.0, 4.0, 3.0],
        [5.0, 3.0, 4.0]
    ])
    np.testing.assert_allclose(result, expected)


def test_apply_channel_weights():
    images = np.ones((2, 4, 4, 3))
    weights = np.array([0.5, 1.0, 2.0])
    
    result = apply_channel_weights(images, weights)
    assert result.shape == (2, 4, 4, 3)
    assert np.all(result[:, :, :, 0] == 0.5)
    assert np.all(result[:, :, :, 1] == 1.0)
    assert np.all(result[:, :, :, 2] == 2.0)


def test_apply_channel_weights_mismatch():
    images = np.ones((2, 4, 4, 3))
    weights = np.array([0.5, 1.0])
    with pytest.raises(ValueError):
        apply_channel_weights(images, weights)


def test_check_broadcast_compatible():
    assert check_broadcast_compatible((3, 1, 5), (4, 5)) == (True, (3, 4, 5))
    assert check_broadcast_compatible((8, 1, 6, 1), (7, 1, 5)) == (True, (8, 7, 6, 5))
    assert check_broadcast_compatible((3, 4), (3, 5)) == (False, None)

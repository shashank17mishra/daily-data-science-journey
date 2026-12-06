import numpy as np
import pytest

from learning.numpy.day_096_numpy_numpy_random_sampling_and_seeds import (
    bootstrap_resample,
    create_rng,
    generate_synthetic_dataset,
    reproducible_train_test_split,
)


def test_create_rng_reproducibility():
    rng1 = create_rng(42)
    rng2 = create_rng(42)

    val1 = rng1.random(5)
    val2 = rng2.random(5)

    np.testing.assert_array_equal(val1, val2)


def test_create_rng_different_seeds():
    rng1 = create_rng(42)
    rng2 = create_rng(99)

    val1 = rng1.random(5)
    val2 = rng2.random(5)

    assert not np.array_equal(val1, val2)


def test_generate_synthetic_dataset():
    dataset = generate_synthetic_dataset(n_samples=50, seed=123)

    assert "features" in dataset
    assert "categories" in dataset
    assert "labels" in dataset

    assert dataset["features"].shape == (50, 3)
    assert dataset["categories"].shape == (50,)
    assert dataset["labels"].shape == (50,)

    # Test reproducibility
    dataset2 = generate_synthetic_dataset(n_samples=50, seed=123)
    np.testing.assert_array_equal(dataset["features"], dataset2["features"])
    np.testing.assert_array_equal(dataset["categories"], dataset2["categories"])
    np.testing.assert_array_equal(dataset["labels"], dataset2["labels"])


def test_generate_synthetic_dataset_invalid():
    with pytest.raises(ValueError, match="n_samples must be a positive integer"):
        generate_synthetic_dataset(n_samples=0)


def test_reproducible_train_test_split():
    X = np.arange(100).reshape(50, 2)
    y = np.arange(50)

    X_tr1, X_te1, y_tr1, y_te1 = reproducible_train_test_split(
        X, y, test_ratio=0.2, seed=42
    )
    X_tr2, X_te2, y_tr2, y_te2 = reproducible_train_test_split(
        X, y, test_ratio=0.2, seed=42
    )

    assert len(X_te1) == 10
    assert len(X_tr1) == 40

    np.testing.assert_array_equal(X_tr1, X_tr2)
    np.testing.assert_array_equal(X_te1, X_te2)
    np.testing.assert_array_equal(y_tr1, y_tr2)
    np.testing.assert_array_equal(y_te1, y_te2)


def test_reproducible_train_test_split_invalid_inputs():
    X = np.ones((10, 2))
    y = np.ones(8)

    with pytest.raises(ValueError, match="X and y must have the same length"):
        reproducible_train_test_split(X, y)

    y_valid = np.ones(10)
    with pytest.raises(ValueError, match="test_ratio must be strictly between 0 and 1"):
        reproducible_train_test_split(X, y_valid, test_ratio=1.5)


def test_bootstrap_resample():
    data = np.array([10.0, 20.0, 30.0, 40.0, 50.0])
    bootstraps = bootstrap_resample(data, n_bootstraps=50, sample_size=5, seed=7)

    assert bootstraps.shape == (50, 5)
    assert np.all(np.isin(bootstraps, data))

    # Check reproducibility
    bootstraps_repeat = bootstrap_resample(
        data, n_bootstraps=50, sample_size=5, seed=7
    )
    np.testing.assert_array_equal(bootstraps, bootstraps_repeat)


def test_bootstrap_resample_invalid():
    data_2d = np.ones((5, 5))
    with pytest.raises(ValueError, match="data must be a 1D numpy array"):
        bootstrap_resample(data_2d)

    data_1d = np.array([1, 2, 3])
    with pytest.raises(ValueError, match="n_bootstraps must be a positive integer"):
        bootstrap_resample(data_1d, n_bootstraps=0)

    with pytest.raises(ValueError, match="sample_size must be a positive integer"):
        bootstrap_resample(data_1d, sample_size=0)

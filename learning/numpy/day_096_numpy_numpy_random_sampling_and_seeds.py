"""NumPy Random Sampling & Seeds Module.

This module demonstrates modern NumPy random number generation using
np.random.default_rng, reproducible sampling, dataset creation, train-test splits,
and bootstrapping techniques.
"""

import numpy as np


def create_rng(seed: int | None = None) -> np.random.Generator:
    """Create a NumPy Random Number Generator (BitGenerator instance).

    Args:
        seed: Seed value for reproducible random number generation.

    Returns:
        np.random.Generator instance initialized with the specified seed.
    """
    return np.random.default_rng(seed)


def generate_synthetic_dataset(
    n_samples: int = 100,
    seed: int | None = None,
) -> dict[str, np.ndarray]:
    """Generate a reproducible synthetic dataset with continuous and categorical features.

    Args:
        n_samples: Number of data rows to generate.
        seed: Seed value for reproducibility.

    Returns:
        Dict containing arrays for 'features', 'categories', and 'labels'.
    """
    if n_samples <= 0:
        raise ValueError("n_samples must be a positive integer.")

    rng = create_rng(seed)

    # Continuous feature matrix (Normal distribution: mean=0, std=1)
    features = rng.normal(loc=0.0, scale=1.0, size=(n_samples, 3))

    # Categorical IDs sampled with replacement from fixed choices
    category_pool = np.array([10, 20, 30, 40])
    categories = rng.choice(category_pool, size=n_samples, replace=True)

    # Binary labels (Bernoulli trial / Binomial with n=1)
    labels = rng.binomial(n=1, p=0.5, size=n_samples)

    return {
        "features": features,
        "categories": categories,
        "labels": labels,
    }


def reproducible_train_test_split(
    X: np.ndarray,
    y: np.ndarray,
    test_ratio: float = 0.2,
    seed: int | None = None,
) -> tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
    """Perform a reproducible random train/test split.

    Args:
        X: Feature matrix of shape (N, ...).
        y: Target array of shape (N, ...).
        test_ratio: Fraction of dataset reserved for testing (0 < test_ratio < 1).
        seed: Seed value for reproducibility.

    Returns:
        Tuple of (X_train, X_test, y_train, y_test).
    """
    if len(X) != len(y):
        raise ValueError("X and y must have the same length.")
    if not (0.0 < test_ratio < 1.0):
        raise ValueError("test_ratio must be strictly between 0 and 1.")

    n_samples = len(X)
    rng = create_rng(seed)

    # Generate shuffled array of indices
    shuffled_indices = rng.permutation(n_samples)

    n_test = int(n_samples * test_ratio)
    test_idx = shuffled_indices[:n_test]
    train_idx = shuffled_indices[n_test:]

    return X[train_idx], X[test_idx], y[train_idx], y[test_idx]


def bootstrap_resample(
    data: np.ndarray,
    n_bootstraps: int = 1000,
    sample_size: int | None = None,
    seed: int | None = None,
) -> np.ndarray:
    """Generate bootstrap resamples from a 1D array of data.

    Args:
        data: 1D array of observations.
        n_bootstraps: Number of bootstrap samples to generate.
        sample_size: Size of each bootstrap sample (defaults to len(data)).
        seed: Seed value for reproducibility.

    Returns:
        2D array of shape (n_bootstraps, sample_size).
    """
    if data.ndim != 1:
        raise ValueError("data must be a 1D numpy array.")
    if n_bootstraps <= 0:
        raise ValueError("n_bootstraps must be a positive integer.")

    if sample_size is None:
        sample_size = len(data)

    if sample_size <= 0:
        raise ValueError("sample_size must be a positive integer.")

    rng = create_rng(seed)

    # Random indices with replacement
    indices = rng.integers(0, len(data), size=(n_bootstraps, sample_size))
    return data[indices]

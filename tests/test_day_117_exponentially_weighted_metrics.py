"""Unit tests for Pandas Exponentially Weighted Metrics module."""

import numpy as np
import pandas as pd
import pytest
from learning.pandas.day_117_exponentially_weighted_metrics import (
    calculate_alpha,
    compute_ewm_mean,
    compute_ewm_std_var,
    compute_ewm_correlation,
    compute_ewm_volatility_bands,
)


@pytest.fixture
def sample_price_series() -> pd.Series:
    """Fixture providing a synthetic financial price time series."""
    np.random.seed(42)
    dates = pd.date_range(start="2023-01-01", periods=50, freq="D")
    returns = np.random.normal(0.001, 0.02, size=50)
    price = 100.0 * np.cumprod(1 + returns)
    return pd.Series(price, index=dates, name="price")


def test_calculate_alpha_valid():
    """Test decay parameter conversion math."""
    assert pytest.approx(calculate_alpha(span=3), abs=1e-6) == 0.5
    assert pytest.approx(calculate_alpha(com=1), abs=1e-6) == 0.5
    assert pytest.approx(calculate_alpha(halflife=1.0), abs=1e-6) == 0.5


def test_calculate_alpha_invalid():
    """Test error handling for invalid decay parameters."""
    with pytest.raises(ValueError, match="Exactly one of span, com, or halflife"):
        calculate_alpha()

    with pytest.raises(ValueError, match="Exactly one of span, com, or halflife"):
        calculate_alpha(span=10, com=5)

    with pytest.raises(ValueError, match="span must be >= 1"):
        calculate_alpha(span=0.5)

    with pytest.raises(ValueError, match="com must be >= 0"):
        calculate_alpha(com=-1.0)

    with pytest.raises(ValueError, match="halflife must be > 0"):
        calculate_alpha(halflife=0.0)


def test_compute_ewm_mean(sample_price_series):
    """Test compute_ewm_mean across decay specifications."""
    mean_span = compute_ewm_mean(sample_price_series, span=10)
    assert len(mean_span) == len(sample_price_series)
    assert not mean_span.isna().any()

    mean_alpha = compute_ewm_mean(sample_price_series, alpha=0.2)
    assert len(mean_alpha) == len(sample_price_series)

    empty_series = pd.Series(dtype=float)
    assert compute_ewm_mean(empty_series, span=10).empty

    with pytest.raises(ValueError, match="One of span, com, halflife, or alpha"):
        compute_ewm_mean(sample_price_series)


def test_compute_ewm_std_var(sample_price_series):
    """Test compute_ewm_std_var consistency."""
    std, var = compute_ewm_std_var(sample_price_series, span=10)
    assert len(std) == len(sample_price_series)
    assert len(var) == len(sample_price_series)

    # Check mathematical relation: std == sqrt(var)
    valid_mask = ~std.isna()
    np.testing.assert_allclose(
        std[valid_mask].values, np.sqrt(var[valid_mask].values), rtol=1e-5
    )


def test_compute_ewm_correlation(sample_price_series):
    """Test compute_ewm_correlation logic and numerical bounds."""
    series1 = sample_price_series
    series2 = sample_price_series * 1.5 + 10.0
    corr = compute_ewm_correlation(series1, series2, span=10)

    valid_corr = corr.dropna()
    assert len(valid_corr) > 0
    # Verify correlation values are within [-1.0, 1.0] with floating point tolerance
    assert (valid_corr >= -1.0 - 1e-6).all()
    assert (valid_corr <= 1.0 + 1e-6).all()
    # Perfectly correlated series should have correlation equal to 1.0
    np.testing.assert_allclose(valid_corr.values, 1.0, rtol=1e-5)


def test_compute_ewm_volatility_bands(sample_price_series):
    """Test compute_ewm_volatility_bands outputs and structure."""
    df = compute_ewm_volatility_bands(sample_price_series, span=20, num_stds=2.0)

    assert list(df.columns) == ["mean", "upper_band", "lower_band", "bandwidth"]
    assert len(df) == len(sample_price_series)

    valid_df = df.dropna()
    assert (valid_df["upper_band"] >= valid_df["mean"]).all()
    assert (valid_df["lower_band"] <= valid_df["mean"]).all()
    np.testing.assert_allclose(
        valid_df["bandwidth"].values,
        (valid_df["upper_band"] - valid_df["lower_band"]).values,
        rtol=1e-6,
    )

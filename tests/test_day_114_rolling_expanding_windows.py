import pytest
import pandas as pd
import numpy as np
from learning.pandas.day_114_rolling_expanding_windows import WindowMetricsCalculator


@pytest.fixture
def sample_df():
    dates = pd.date_range(start="2023-01-01", periods=5, freq="D")
    data = {"price": [10.0, 20.0, 30.0, 40.0, 50.0]}
    return pd.DataFrame(data, index=dates)


def test_init_validation():
    with pytest.raises(TypeError):
        WindowMetricsCalculator([10, 20, 30])


def test_compute_rolling_stats(sample_df):
    calc = WindowMetricsCalculator(sample_df)
    result = calc.compute_rolling_stats(column="price", window=3, min_periods=1)

    assert "price_rolling_mean_3" in result.columns
    assert result["price_rolling_mean_3"].iloc[0] == 10.0
    assert result["price_rolling_mean_3"].iloc[1] == 15.0
    assert result["price_rolling_mean_3"].iloc[2] == 20.0
    assert result["price_rolling_sum_3"].iloc[2] == 60.0
    assert result["price_rolling_max_3"].iloc[2] == 30.0


def test_compute_rolling_stats_invalid_column(sample_df):
    calc = WindowMetricsCalculator(sample_df)
    with pytest.raises(KeyError):
        calc.compute_rolling_stats(column="non_existent", window=3)


def test_compute_rolling_stats_invalid_window(sample_df):
    calc = WindowMetricsCalculator(sample_df)
    with pytest.raises(ValueError):
        calc.compute_rolling_stats(column="price", window=0)


def test_compute_expanding_stats(sample_df):
    calc = WindowMetricsCalculator(sample_df)
    result = calc.compute_expanding_stats(column="price", min_periods=1)

    assert "price_expanding_mean" in result.columns
    assert result["price_expanding_mean"].iloc[0] == 10.0
    assert result["price_expanding_mean"].iloc[4] == 30.0
    assert result["price_expanding_sum"].iloc[4] == 150.0
    assert result["price_expanding_max"].iloc[4] == 50.0


def test_compute_rolling_zscore(sample_df):
    calc = WindowMetricsCalculator(sample_df)
    zscore = calc.compute_rolling_zscore(column="price", window=3, min_periods=3)

    # At index 2: values are [10, 20, 30], mean=20, std=10. Value=30, Z-score = (30-20)/10 = 1.0
    assert np.isnan(zscore.iloc[0])
    assert np.isnan(zscore.iloc[1])
    pytest.approx(zscore.iloc[2], 1.0)


def test_compute_moving_average_crossover():
    dates = pd.date_range(start="2023-01-01", periods=6, freq="D")
    data = {"price": [10.0, 5.0, 15.0, 25.0, 20.0, 10.0]}
    df = pd.DataFrame(data, index=dates)

    calc = WindowMetricsCalculator(df)
    crossover = calc.compute_moving_average_crossover(column="price", fast_window=2, slow_window=3)

    assert "fast_ma_2" in crossover.columns
    assert "slow_ma_3" in crossover.columns
    assert "signal" in crossover.columns

    # Test fast vs slow window constraint
    with pytest.raises(ValueError):
        calc.compute_moving_average_crossover(column="price", fast_window=3, slow_window=2)

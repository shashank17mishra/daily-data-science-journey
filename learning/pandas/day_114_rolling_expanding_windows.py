import pandas as pd
import numpy as np
from typing import Dict, Union


class WindowMetricsCalculator:
    """Calculates rolling and expanding window statistics for time-series data."""

    def __init__(self, data: pd.DataFrame):
        if not isinstance(data, pd.DataFrame):
            raise TypeError("Input data must be a pandas DataFrame.")
        self.df = data.copy()

    def compute_rolling_stats(
        self, column: str, window: int, min_periods: int = 1
    ) -> pd.DataFrame:
        """Compute rolling summary statistics (mean, std, min, max, sum) for a given column."""
        if column not in self.df.columns:
            raise KeyError(f"Column '{column}' not found in DataFrame.")
        if window <= 0:
            raise ValueError("Window size must be a positive integer.")

        rolling_obj = self.df[column].rolling(window=window, min_periods=min_periods)
        return pd.DataFrame(
            {
                f"{column}_rolling_mean_{window}": rolling_obj.mean(),
                f"{column}_rolling_std_{window}": rolling_obj.std(),
                f"{column}_rolling_min_{window}": rolling_obj.min(),
                f"{column}_rolling_max_{window}": rolling_obj.max(),
                f"{column}_rolling_sum_{window}": rolling_obj.sum(),
            },
            index=self.df.index,
        )

    def compute_expanding_stats(
        self, column: str, min_periods: int = 1
    ) -> pd.DataFrame:
        """Compute expanding summary statistics (mean, std, min, max, sum) for a column."""
        if column not in self.df.columns:
            raise KeyError(f"Column '{column}' not found in DataFrame.")

        expanding_obj = self.df[column].expanding(min_periods=min_periods)
        return pd.DataFrame(
            {
                f"{column}_expanding_mean": expanding_obj.mean(),
                f"{column}_expanding_std": expanding_obj.std(),
                f"{column}_expanding_min": expanding_obj.min(),
                f"{column}_expanding_max": expanding_obj.max(),
                f"{column}_expanding_sum": expanding_obj.sum(),
            },
            index=self.df.index,
        )

    def compute_rolling_zscore(
        self, column: str, window: int, min_periods: int = 2
    ) -> pd.Series:
        """Compute rolling Z-score: (value - rolling_mean) / rolling_std."""
        if column not in self.df.columns:
            raise KeyError(f"Column '{column}' not found in DataFrame.")

        rolling_mean = self.df[column].rolling(window=window, min_periods=min_periods).mean()
        rolling_std = self.df[column].rolling(window=window, min_periods=min_periods).std()

        std_clean = rolling_std.replace(0, np.nan)
        zscore = (self.df[column] - rolling_mean) / std_clean
        zscore.name = f"{column}_rolling_zscore_{window}"
        return zscore

    def compute_moving_average_crossover(
        self, column: str, fast_window: int, slow_window: int
    ) -> pd.DataFrame:
        """Generate trend crossover signals using fast and slow rolling moving averages."""
        if fast_window >= slow_window:
            raise ValueError("fast_window must be strictly less than slow_window.")
        if column not in self.df.columns:
            raise KeyError(f"Column '{column}' not found in DataFrame.")

        fast_ma = self.df[column].rolling(window=fast_window, min_periods=fast_window).mean()
        slow_ma = self.df[column].rolling(window=slow_window, min_periods=slow_window).mean()

        signal = pd.Series(0, index=self.df.index, dtype=int)
        signal[fast_ma > slow_ma] = 1
        signal[fast_ma < slow_ma] = -1

        return pd.DataFrame(
            {
                f"fast_ma_{fast_window}": fast_ma,
                f"slow_ma_{slow_window}": slow_ma,
                "signal": signal,
            },
            index=self.df.index,
        )

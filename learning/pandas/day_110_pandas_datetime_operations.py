"""
Day 110: Pandas Datetime Operations (.dt)

This module provides tools for manipulating, feature engineering, filtering,
and aggregating temporal data using Pandas datetime accessor (.dt).
"""

from typing import Dict, List, Optional, Union
import pandas as pd


class DatetimeProcessor:
    """Utility class for temporal feature engineering and datetime manipulations."""

    @staticmethod
    def extract_features(df: pd.DataFrame, timestamp_col: str) -> pd.DataFrame:
        """Extract calendar and time features from a datetime column.

        Args:
            df: Input DataFrame containing datetime data.
            timestamp_col: Name of the column containing timestamp values.

        Returns:
            pd.DataFrame: DataFrame copy augmented with extracted datetime attributes.
        """
        result = df.copy()
        dt_series = pd.to_datetime(result[timestamp_col])

        result[f"{timestamp_col}_year"] = dt_series.dt.year
        result[f"{timestamp_col}_month"] = dt_series.dt.month
        result[f"{timestamp_col}_day"] = dt_series.dt.day
        result[f"{timestamp_col}_hour"] = dt_series.dt.hour
        result[f"{timestamp_col}_dayofweek"] = dt_series.dt.dayofweek
        result[f"{timestamp_col}_day_name"] = dt_series.dt.day_name()
        result[f"{timestamp_col}_is_weekend"] = dt_series.dt.dayofweek >= 5
        result[f"{timestamp_col}_quarter"] = dt_series.dt.quarter

        return result

    @staticmethod
    def filter_by_date_range(
        df: pd.DataFrame,
        timestamp_col: str,
        start_date: Optional[Union[str, pd.Timestamp]] = None,
        end_date: Optional[Union[str, pd.Timestamp]] = None,
    ) -> pd.DataFrame:
        """Filter a DataFrame within an inclusive start and end date range.

        Args:
            df: Input DataFrame.
            timestamp_col: Name of the column containing timestamp values.
            start_date: Start of the date filter range (inclusive).
            end_date: End of the date filter range (inclusive).

        Returns:
            pd.DataFrame: Filtered DataFrame with reset index.
        """
        result = df.copy()
        dt_series = pd.to_datetime(result[timestamp_col])

        mask = pd.Series(True, index=df.index)
        if start_date is not None:
            mask &= dt_series >= pd.to_datetime(start_date)
        if end_date is not None:
            mask &= dt_series <= pd.to_datetime(end_date)

        return result[mask].reset_index(drop=True)

    @staticmethod
    def calculate_elapsed_time(
        df: pd.DataFrame,
        start_col: str,
        end_col: str,
        unit: str = "hours",
    ) -> pd.Series:
        """Calculate elapsed time between two timestamp columns.

        Args:
            df: Input DataFrame containing start and end timestamp columns.
            start_col: Name of the column containing starting timestamps.
            end_col: Name of the column containing ending timestamps.
            unit: Unit of calculated elapsed time ('seconds', 'minutes', 'hours', 'days').

        Returns:
            pd.Series: Calculated time difference series in specified units.
        """
        start_dt = pd.to_datetime(df[start_col])
        end_dt = pd.to_datetime(df[end_col])
        time_diff = end_dt - start_dt
        total_seconds = time_diff.dt.total_seconds()

        units = {
            "seconds": 1.0,
            "minutes": 60.0,
            "hours": 3600.0,
            "days": 86400.0,
        }
        if unit not in units:
            raise ValueError(
                f"Unsupported unit '{unit}'. Valid choices: {list(units.keys())}"
            )

        return total_seconds / units[unit]

    @staticmethod
    def resample_and_aggregate(
        df: pd.DataFrame,
        timestamp_col: str,
        freq: str,
        agg_dict: Dict[str, Union[str, List[str]]],
    ) -> pd.DataFrame:
        """Resample time-indexed DataFrame and apply aggregate metrics.

        Args:
            df: Input DataFrame.
            timestamp_col: Name of column containing datetime objects.
            freq: Pandas frequency string (e.g. 'D', 'W', 'M', '1h').
            agg_dict: Mapping of column names to aggregation functions.

        Returns:
            pd.DataFrame: Resampled and aggregated DataFrame with reset index.
        """
        temp_df = df.copy()
        temp_df[timestamp_col] = pd.to_datetime(temp_df[timestamp_col])
        temp_df = temp_df.set_index(timestamp_col)
        resampled = temp_df.resample(freq).agg(agg_dict)
        return resampled.reset_index()

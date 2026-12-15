"""Pandas Handling Missing Values Pipeline module."""

from typing import List, Optional
import numpy as np
import pandas as pd


class MissingDataHandler:
    """Utility class for analyzing, imputing, and handling missing data in Pandas DataFrames."""

    @staticmethod
    def summarize_missing(df: pd.DataFrame) -> pd.DataFrame:
        """Calculate missing value counts and percentages per column.

        Args:
            df: Input DataFrame.

        Returns:
            DataFrame with columns 'missing_count', 'missing_percent', 'dtype',
            sorted by missing_count in descending order.
        """
        total_rows = len(df)
        if total_rows == 0:
            return pd.DataFrame(columns=["missing_count", "missing_percent", "dtype"])

        missing_count = df.isna().sum()
        missing_percent = (missing_count / total_rows) * 100.0
        dtypes = df.dtypes

        summary = pd.DataFrame(
            {
                "missing_count": missing_count,
                "missing_percent": missing_percent,
                "dtype": dtypes,
            }
        )

        return summary.sort_values(by="missing_count", ascending=False)

    @staticmethod
    def impute_numeric(
        df: pd.DataFrame,
        columns: Optional[List[str]] = None,
        strategy: str = "median",
        group_by: Optional[str] = None,
    ) -> pd.DataFrame:
        """Impute missing values in numeric columns.

        Args:
            df: Input DataFrame.
            columns: List of columns to impute. If None, imputes all numeric columns.
            strategy: Imputation strategy ('mean', 'median', 'zero').
            group_by: Optional column name to calculate group-wise summary statistics.

        Returns:
            A copy of DataFrame with missing numeric values imputed.
        """
        result = df.copy()
        if columns is None:
            columns = result.select_dtypes(include=[np.number]).columns.tolist()

        valid_strategies = {"mean", "median", "zero"}
        if strategy not in valid_strategies:
            raise ValueError(
                f"Invalid strategy '{strategy}'. Must be one of {valid_strategies}"
            )

        for col in columns:
            if col not in result.columns:
                continue

            if group_by and group_by in result.columns:
                if strategy == "mean":
                    result[col] = result.groupby(group_by)[col].transform(
                        lambda g: g.fillna(g.mean())
                    )
                elif strategy == "median":
                    result[col] = result.groupby(group_by)[col].transform(
                        lambda g: g.fillna(g.median())
                    )
                elif strategy == "zero":
                    result[col] = result[col].fillna(0.0)
            else:
                if strategy == "mean":
                    val = result[col].mean()
                elif strategy == "median":
                    val = result[col].median()
                elif strategy == "zero":
                    val = 0.0

                result[col] = result[col].fillna(val)

        return result

    @staticmethod
    def impute_categorical(
        df: pd.DataFrame,
        columns: Optional[List[str]] = None,
        strategy: str = "mode",
        fill_value: str = "Unknown",
    ) -> pd.DataFrame:
        """Impute missing values in categorical / object columns.

        Args:
            df: Input DataFrame.
            columns: List of columns to impute. If None, targets object/category columns.
            strategy: Strategy to use ('mode' or 'constant').
            fill_value: Value used when strategy is 'constant'.

        Returns:
            A copy of DataFrame with categorical missing values imputed.
        """
        result = df.copy()
        if columns is None:
            columns = result.select_dtypes(
                include=["object", "category"]
            ).columns.tolist()

        if strategy not in {"mode", "constant"}:
            raise ValueError(
                f"Invalid strategy '{strategy}'. Must be 'mode' or 'constant'."
            )

        for col in columns:
            if col not in result.columns:
                continue

            if strategy == "mode":
                mode_vals = result[col].mode()
                val = mode_vals.iloc[0] if not mode_vals.empty else fill_value
                result[col] = result[col].fillna(val)
            elif strategy == "constant":
                result[col] = result[col].fillna(fill_value)

        return result

    @staticmethod
    def drop_missing_data(
        df: pd.DataFrame,
        col_threshold_pct: float = 0.5,
        row_subset: Optional[List[str]] = None,
    ) -> pd.DataFrame:
        """Drop columns with missing proportion exceeding threshold, and rows with missing subset values.

        Args:
            df: Input DataFrame.
            col_threshold_pct: Drop columns where missing percentage > col_threshold_pct.
            row_subset: List of key column names where missing values force row deletion.

        Returns:
            Cleaned copy of DataFrame.
        """
        result = df.copy()
        total_rows = len(result)

        if total_rows > 0 and col_threshold_pct < 1.0:
            missing_pct = result.isna().sum() / total_rows
            cols_to_drop = missing_pct[missing_pct > col_threshold_pct].index.tolist()
            result = result.drop(columns=cols_to_drop)

        if row_subset:
            existing_subset = [c for c in row_subset if c in result.columns]
            if existing_subset:
                result = result.dropna(subset=existing_subset)

        return result

    @staticmethod
    def add_missing_indicators(
        df: pd.DataFrame, columns: Optional[List[str]] = None
    ) -> pd.DataFrame:
        """Add binary missingness indicator columns (*_isna).

        Args:
            df: Input DataFrame.
            columns: List of columns for which to add missing indicators.

        Returns:
            Copy of DataFrame augmented with missing indicator columns.
        """
        result = df.copy()
        if columns is None:
            columns = [c for c in result.columns if result[c].isna().any()]

        for col in columns:
            if col in result.columns:
                indicator_col = f"{col}_isna"
                result[indicator_col] = result[col].isna().astype(int)

        return result

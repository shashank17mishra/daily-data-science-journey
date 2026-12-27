"""Pandas Categorical Data Encoding Utilities.

This module provides an advanced categorical encoder class designed for high-performance
and leak-safe feature engineering in Pandas DataFrames.
"""

from typing import Dict, List, Optional, Union
import numpy as np
import pandas as pd


class CategoricalEncoder:
    """Advanced Pandas Categorical Data Encoder.

    Supports memory optimization via Pandas CategoricalDtype,
    Ordinal Encoding, Frequency Encoding, Target Encoding (with m-estimate smoothing),
    and One-Hot Encoding.
    """

    def __init__(self) -> None:
        self.target_means_: Dict[str, Dict[Union[str, int], float]] = {}
        self.global_target_means_: Dict[str, float] = {}

    @staticmethod
    def optimize_categorical_dtypes(
        df: pd.DataFrame,
        cols: Optional[List[str]] = None,
        ordered_categories: Optional[Dict[str, List[str]]] = None,
    ) -> pd.DataFrame:
        """Converts string/object columns to pandas CategoricalDtype to reduce memory usage.

        Args:
            df: Input DataFrame.
            cols: List of column names to convert. If None, targets all object/string columns.
            ordered_categories: Dict mapping col name to ordered list of category levels.

        Returns:
            DataFrame with optimized categorical dtypes.
        """
        df_copy = df.copy()
        if cols is None:
            cols = list(df_copy.select_dtypes(include=["object", "string"]).columns)

        ordered_categories = ordered_categories or {}

        for col in cols:
            if col in ordered_categories:
                cat_type = pd.CategoricalDtype(
                    categories=ordered_categories[col], ordered=True
                )
                df_copy[col] = df_copy[col].astype(cat_type)
            else:
                df_copy[col] = df_copy[col].astype("category")

        return df_copy

    @staticmethod
    def frequency_encode(
        df: pd.DataFrame,
        cols: List[str],
        normalize: bool = True,
    ) -> pd.DataFrame:
        """Encodes categorical columns with their category frequency or count.

        Args:
            df: Input DataFrame.
            cols: List of categorical columns to encode.
            normalize: If True, returns relative frequency (proportion), else raw counts.

        Returns:
            DataFrame with additional columns named '{col}_freq'.
        """
        df_copy = df.copy()
        for col in cols:
            freq_map = df_copy[col].value_counts(normalize=normalize, dropna=False)
            df_copy[f"{col}_freq"] = df_copy[col].map(freq_map).astype(float)
        return df_copy

    def fit_target_encode(
        self,
        df: pd.DataFrame,
        cols: List[str],
        target_col: str,
        smoothing: float = 10.0,
    ) -> "CategoricalEncoder":
        """Fits target encoding with m-estimate smoothing for categorical features.

        Formula:
            smoothed_val = (count * mean + smoothing * global_mean) / (count + smoothing)

        Args:
            df: Training DataFrame.
            cols: List of categorical columns to encode.
            target_col: Target column name (numeric continuous or binary).
            smoothing: Smoothing parameter m (weight given to global mean).

        Returns:
            Self (fitted encoder).
        """
        for col in cols:
            stats = df.groupby(col, observed=False)[target_col].agg(["count", "mean"])
            global_mean = float(df[target_col].mean())
            self.global_target_means_[col] = global_mean

            smoothed = (
                stats["count"] * stats["mean"] + smoothing * global_mean
            ) / (stats["count"] + smoothing)

            self.target_means_[col] = smoothed.to_dict()

        return self

    def transform_target_encode(
        self,
        df: pd.DataFrame,
        cols: List[str],
    ) -> pd.DataFrame:
        """Applies fitted target encoding to a DataFrame.

        Args:
            df: Input DataFrame.
            cols: List of categorical columns to encode.

        Returns:
            DataFrame with added target encoded columns named '{col}_target_enc'.
        """
        df_copy = df.copy()
        for col in cols:
            if col not in self.target_means_:
                raise ValueError(f"Column '{col}' has not been fitted for target encoding.")
            mapping = self.target_means_[col]
            global_mean = self.global_target_means_[col]

            encoded_series = df_copy[col].map(mapping).fillna(global_mean)
            df_copy[f"{col}_target_enc"] = encoded_series.astype(float)

        return df_copy

    @staticmethod
    def ordinal_encode(
        df: pd.DataFrame,
        ordering_map: Dict[str, List[str]],
        handle_unknown: str = "use_encoded_value",
        unknown_value: int = -1,
    ) -> pd.DataFrame:
        """Applies ordinal integer encoding based on explicit category ordering.

        Args:
            df: Input DataFrame.
            ordering_map: Dictionary mapping column name to ordered category list (low to high).
            handle_unknown: 'use_encoded_value' or 'error'.
            unknown_value: Integer value assigned to unknown categories if handle_unknown is 'use_encoded_value'.

        Returns:
            DataFrame with added '{col}_ordinal' columns.
        """
        df_copy = df.copy()
        for col, order in ordering_map.items():
            col_map = {category: idx for idx, category in enumerate(order)}
            encoded = df_copy[col].map(col_map)

            if encoded.isna().any():
                if handle_unknown == "error":
                    unknowns = df_copy[df_copy[col].notna() & encoded.isna()][col].unique()
                    if len(unknowns) > 0:
                        raise ValueError(f"Unknown categories {unknowns} found in column '{col}'.")
                encoded = encoded.fillna(unknown_value)

            df_copy[f"{col}_ordinal"] = encoded.astype(int)

        return df_copy

    @staticmethod
    def one_hot_encode(
        df: pd.DataFrame,
        cols: List[str],
        drop_first: bool = False,
        prefix_sep: str = "_",
    ) -> pd.DataFrame:
        """Performs one-hot encoding on specified columns using pd.get_dummies.

        Args:
            df: Input DataFrame.
            cols: Columns to one-hot encode.
            drop_first: Whether to drop first dummy level to prevent multicollinearity.
            prefix_sep: Separator between column prefix and category level.

        Returns:
            DataFrame with original columns replaced by dummy columns.
        """
        return pd.get_dummies(
            df,
            columns=cols,
            drop_first=drop_first,
            prefix_sep=prefix_sep,
            dtype=int,
        )

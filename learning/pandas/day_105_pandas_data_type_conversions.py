"""Pandas Data Type Conversions and Memory Optimization Utilities.

This module provides functions for cleaning, casting, and optimizing
Pandas DataFrames and Series data types.
"""

from typing import Dict, List, Optional, Union
import numpy as np
import pandas as pd


def clean_and_convert_numeric(
    series: pd.Series, downcast: Optional[str] = None
) -> pd.Series:
    """Clean string representations of numbers and convert to numeric type.

    Strips currency symbols, commas, and whitespace before casting.

    Args:
        series: Input Pandas Series.
        downcast: Optional downcast mode ('integer', 'signed', 'unsigned', 'float').

    Returns:
        pd.Series: Converted numeric Series.
    """
    if pd.api.types.is_object_dtype(series) or pd.api.types.is_string_dtype(series):
        cleaned = series.astype(str).str.replace(r"[\$,]", "", regex=True).str.strip()
        return pd.to_numeric(cleaned, errors="coerce", downcast=downcast)
    return pd.to_numeric(series, errors="coerce", downcast=downcast)


def convert_to_datetime(
    series: pd.Series,
    date_format: Optional[str] = None,
    errors: str = "coerce",
) -> pd.Series:
    """Convert a Series to datetime.

    Args:
        series: Input Pandas Series.
        date_format: Format specification string (e.g., '%Y-%m-%d').
        errors: Error handling strategy ('coerce', 'raise', 'ignore').

    Returns:
        pd.Series: Datetime Series.
    """
    return pd.to_datetime(series, format=date_format, errors=errors)


def convert_to_category(
    df: pd.DataFrame,
    categories: Union[List[str], Dict[str, List[str]], None] = None,
) -> pd.DataFrame:
    """Convert specified DataFrame columns to categorical dtype.

    Args:
        df: Input DataFrame.
        categories: Either a list of column names or a dictionary mapping
            column names to ordered category levels.

    Returns:
        pd.DataFrame: DataFrame with updated categorical dtypes.
    """
    df_copy = df.copy()
    if categories is None:
        return df_copy

    if isinstance(categories, list):
        for col in categories:
            if col in df_copy.columns:
                df_copy[col] = df_copy[col].astype("category")
    elif isinstance(categories, dict):
        for col, cats in categories.items():
            if col in df_copy.columns:
                cat_type = pd.CategoricalDtype(categories=cats, ordered=True)
                df_copy[col] = df_copy[col].astype(cat_type)

    return df_copy


def optimize_dataframe_memory(
    df: pd.DataFrame, categorical_threshold: float = 0.5
) -> pd.DataFrame:
    """Optimize DataFrame memory footprint via downcasting and categoricals.

    Args:
        df: Input DataFrame.
        categorical_threshold: Maximum unique-to-total ratio for converting
            string/object columns to category.

    Returns:
        pd.DataFrame: Memory-optimized DataFrame.
    """
    optimized = df.copy()
    n_rows = len(optimized)
    if n_rows == 0:
        return optimized

    for col in optimized.columns:
        col_dtype = optimized[col].dtype

        if pd.api.types.is_numeric_dtype(col_dtype) and not pd.api.types.is_bool_dtype(col_dtype):
            if pd.api.types.is_integer_dtype(col_dtype):
                optimized[col] = pd.to_numeric(optimized[col], downcast="integer")
            elif pd.api.types.is_float_dtype(col_dtype):
                optimized[col] = pd.to_numeric(optimized[col], downcast="float")
        elif pd.api.types.is_object_dtype(col_dtype) or pd.api.types.is_string_dtype(col_dtype):
            num_unique = optimized[col].nunique(dropna=True)
            if (num_unique / n_rows) <= categorical_threshold:
                optimized[col] = optimized[col].astype("category")

    return optimized

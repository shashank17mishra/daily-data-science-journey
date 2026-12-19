"""
Day 108: Pandas Reshaping - Pivot & Melt

This module provides helper utilities and clean patterns for reshaping Pandas DataFrames
between wide and long (tidy) data formats using melt(), pivot(), and pivot_table().
"""

from typing import Any, List, Optional, Union
import pandas as pd


def wide_to_long_melt(
    df: pd.DataFrame,
    id_vars: List[str],
    value_vars: List[str],
    var_name: str = "variable",
    value_name: str = "value",
    drop_na: bool = False,
) -> pd.DataFrame:
    """Transforms a wide-format DataFrame into long-format using pandas.melt.

    Args:
        df: Input wide-format DataFrame.
        id_vars: Column(s) to use as identifier variables.
        value_vars: Column(s) to unpivot.
        var_name: Name of the new column for variable names.
        value_name: Name of the new column for values.
        drop_na: Whether to drop rows containing NaN values in the unpivoted values.

    Returns:
        pd.DataFrame: Long-format DataFrame.
    """
    melted = pd.melt(
        df,
        id_vars=id_vars,
        value_vars=value_vars,
        var_name=var_name,
        value_name=value_name,
    )
    if drop_na:
        melted = melted.dropna(subset=[value_name]).reset_index(drop=True)
    return melted


def long_to_wide_pivot(
    df: pd.DataFrame,
    index: Union[str, List[str]],
    columns: Union[str, List[str]],
    values: Union[str, List[str]],
    aggfunc: Any = "mean",
    fill_value: Optional[Any] = None,
    flatten_columns: bool = True,
) -> pd.DataFrame:
    """Transforms a long-format DataFrame into wide-format using pivot_table.

    Args:
        df: Input long-format DataFrame.
        index: Column(s) to set as index (rows).
        columns: Column(s) to pivot into wide column headers.
        values: Column(s) to aggregate or populate in matrix.
        aggfunc: Aggregation function (e.g., 'sum', 'mean', 'count').
        fill_value: Value to replace missing values (NaN) with.
        flatten_columns: If True, flattens MultiIndex columns into flat string column names.

    Returns:
        pd.DataFrame: Wide-format DataFrame with index reset.
    """
    pivoted = pd.pivot_table(
        df,
        index=index,
        columns=columns,
        values=values,
        aggfunc=aggfunc,
        fill_value=fill_value,
    )

    if flatten_columns and isinstance(pivoted.columns, pd.MultiIndex):
        pivoted.columns = [
            "_".join(str(c) for c in col if str(c) != "").strip("_")
            for col in pivoted.columns.values
        ]

    pivoted = pivoted.reset_index()
    pivoted.columns.name = None
    return pivoted


def convert_quarterly_sales_to_tidy(df: pd.DataFrame) -> pd.DataFrame:
    """Converts a wide DataFrame with quarterly sales columns into tidy long format.

    Expects columns such as 'Q1_Sales', 'Q2_Sales', etc. alongside store metadata.

    Args:
        df: Input wide DataFrame with quarterly columns.

    Returns:
        pd.DataFrame: Tidy DataFrame with columns ['Store', 'Year', 'Quarter', 'Sales'].
    """
    quarter_cols = [c for c in df.columns if c.startswith("Q") and "_Sales" in c]
    id_cols = [c for c in df.columns if c not in quarter_cols]

    long_df = pd.melt(
        df,
        id_vars=id_cols,
        value_vars=quarter_cols,
        var_name="Quarter_Raw",
        value_name="Sales",
    )

    long_df["Quarter"] = long_df["Quarter_Raw"].apply(lambda x: x.split("_")[0])
    long_df = long_df.drop(columns=["Quarter_Raw"])

    sort_cols = [c for c in id_cols if c in long_df.columns] + ["Quarter"]
    long_df = long_df.sort_values(by=sort_cols).reset_index(drop=True)
    return long_df

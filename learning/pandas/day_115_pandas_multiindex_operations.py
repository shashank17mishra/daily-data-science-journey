"""Pandas MultiIndex Data Operations Module.

This module provides utility functions to construct, slice, aggregate,
and reshape hierarchical (MultiIndex) DataFrames in Pandas.
"""

from typing import List, Union
import pandas as pd


def create_hierarchical_sales_df() -> pd.DataFrame:
    """Creates a sample MultiIndex DataFrame representing sales data.

    Index levels:
        - Region (str): e.g., 'North', 'South'
        - Store (str): e.g., 'Store_A', 'Store_B'
        - Department (str): e.g., 'Electronics', 'Clothing'

    Columns:
        - Revenue (float)
        - Units_Sold (int)

    Returns:
        pd.DataFrame: A MultiIndex DataFrame sorted by index.
    """
    index = pd.MultiIndex.from_tuples(
        [
            ("North", "Store_A", "Electronics"),
            ("North", "Store_A", "Clothing"),
            ("North", "Store_B", "Electronics"),
            ("North", "Store_B", "Clothing"),
            ("South", "Store_A", "Electronics"),
            ("South", "Store_A", "Clothing"),
            ("South", "Store_B", "Electronics"),
            ("South", "Store_B", "Clothing"),
        ],
        names=["Region", "Store", "Department"],
    )

    data = {
        "Revenue": [12000.0, 8000.0, 15000.0, 9500.0, 11000.0, 7000.0, 14000.0, 8500.0],
        "Units_Sold": [120, 160, 150, 190, 110, 140, 135, 170],
    }

    df = pd.DataFrame(data, index=index)
    return df.sort_index()


def slice_with_index_slice(
    df: pd.DataFrame,
    regions: Union[str, List[str], slice],
    departments: Union[str, List[str], slice],
) -> pd.DataFrame:
    """Slices a 3-level MultiIndex DataFrame using pd.IndexSlice.

    Args:
        df (pd.DataFrame): Input MultiIndex DataFrame (Region, Store, Department).
        regions: Specific region(s) or slice(None) for all.
        departments: Specific department(s) or slice(None) for all.

    Returns:
        pd.DataFrame: Sliced DataFrame matching the requested levels.
    """
    idx = pd.IndexSlice
    return df.loc[idx[regions, :, departments], :]


def cross_section_select(
    df: pd.DataFrame, key: str, level: Union[str, int]
) -> pd.DataFrame:
    """Extracts a cross-section from a MultiIndex DataFrame using DataFrame.xs.

    Args:
        df (pd.DataFrame): Input MultiIndex DataFrame.
        key (str): Label contained in the index level.
        level (Union[str, int]): Level name or level index position.

    Returns:
        pd.DataFrame: Cross-section DataFrame with the selected level dropped by default.
    """
    return df.xs(key=key, level=level)


def aggregate_at_level(
    df: pd.DataFrame, level: Union[str, List[str]], agg_func: str = "sum"
) -> pd.DataFrame:
    """Aggregates MultiIndex DataFrame metrics at specified level(s).

    Args:
        df (pd.DataFrame): Input MultiIndex DataFrame.
        level (Union[str, List[str]]): Index level name(s) to aggregate by.
        agg_func (str): Aggregation function name (e.g., 'sum', 'mean', 'max').

    Returns:
        pd.DataFrame: Aggregated DataFrame.
    """
    return df.groupby(level=level).agg(agg_func)


def reshape_unstack_level(
    df: pd.DataFrame, level: Union[str, int], fill_value: float = 0.0
) -> pd.DataFrame:
    """Unstacks a specified index level to columns.

    Args:
        df (pd.DataFrame): Input MultiIndex DataFrame.
        level (Union[str, int]): Level to unstack to columns.
        fill_value (float): Value to use for missing combinations.

    Returns:
        pd.DataFrame: Reshaped DataFrame with level moved to column hierarchy.
    """
    return df.unstack(level=level, fill_value=fill_value)


def calculate_department_share(df: pd.DataFrame) -> pd.DataFrame:
    """Calculates each Department's percentage share of total Revenue within its Region and Store.

    Args:
        df (pd.DataFrame): Input MultiIndex DataFrame with (Region, Store, Department).

    Returns:
        pd.DataFrame: Original DataFrame with an added column 'Revenue_Share' (0.0 to 1.0).
    """
    result = df.copy()
    store_totals = result.groupby(level=["Region", "Store"])["Revenue"].transform("sum")
    result["Revenue_Share"] = (result["Revenue"] / store_totals).round(4)
    return result

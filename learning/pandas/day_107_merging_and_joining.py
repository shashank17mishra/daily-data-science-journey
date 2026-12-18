"""Pandas Merging and Joining DataFrames module.

This module provides practical functions demonstrating different DataFrame relational
operations, including inner/outer/left/right merges, index-based joins, validation checks,
and nearest-match joins (merge_asof).
"""

from typing import Optional
import pandas as pd


def merge_customer_orders(
    customers_df: pd.DataFrame,
    orders_df: pd.DataFrame,
    how: str = "inner",
    on_key: str = "customer_id",
) -> pd.DataFrame:
    """Merge customer metadata with order records.

    Args:
        customers_df: DataFrame containing customer information.
        orders_df: DataFrame containing order details.
        how: Type of merge ('inner', 'left', 'right', 'outer').
        on_key: Column name to merge on.

    Returns:
        pd.DataFrame: Merged DataFrame with custom suffixes for conflicting columns.
    """
    if on_key not in customers_df.columns or on_key not in orders_df.columns:
        raise KeyError(f"Key '{on_key}' must exist in both DataFrames.")

    return pd.merge(
        customers_df,
        orders_df,
        on=on_key,
        how=how,
        suffixes=("_customer", "_order"),
    )


def join_on_index(
    left_df: pd.DataFrame, right_df: pd.DataFrame, how: str = "left"
) -> pd.DataFrame:
    """Join two DataFrames based on their index.

    Args:
        left_df: Main DataFrame.
        right_df: Secondary DataFrame to join.
        how: Type of join ('left', 'right', 'outer', 'inner').

    Returns:
        pd.DataFrame: Joined DataFrame.
    """
    return left_df.join(right_df, how=how, lsuffix="_left", rsuffix="_right")


def validate_relational_merge(
    left_df: pd.DataFrame,
    right_df: pd.DataFrame,
    on: str,
    relationship: str = "one_to_many",
) -> pd.DataFrame:
    """Perform a merge while validating relationship integrity.

    Args:
        left_df: Left DataFrame.
        right_df: Right DataFrame.
        on: Key column name.
        relationship: Expected relationship ('one_to_one', 'one_to_many', 'many_to_one', 'many_to_many').

    Returns:
        pd.DataFrame: Merged DataFrame.

    Raises:
        pd.errors.MergeError: If relationship validation fails.
        ValueError: If an unrecognized relationship string is provided.
    """
    rel_map = {
        "one_to_one": "1:1",
        "one_to_many": "1:m",
        "many_to_one": "m:1",
        "many_to_many": "m:m",
    }
    if relationship not in rel_map:
        raise ValueError(
            f"Invalid relationship '{relationship}'. Must be one of {list(rel_map.keys())}"
        )

    return pd.merge(
        left_df, right_df, on=on, validate=rel_map[relationship], how="inner"
    )


def merge_nearest_events(
    trades_df: pd.DataFrame,
    quotes_df: pd.DataFrame,
    time_col: str = "timestamp",
    by_col: Optional[str] = "ticker",
    direction: str = "backward",
) -> pd.DataFrame:
    """Merge financial trades with quotes using fuzzy timestamp matching (merge_asof).

    Args:
        trades_df: Trades DataFrame sorted by time_col.
        quotes_df: Quotes DataFrame sorted by time_col.
        time_col: Timestamp column name.
        by_col: Optional column for exact grouping match (e.g., ticker symbol).
        direction: Matching direction ('backward', 'forward', 'nearest').

    Returns:
        pd.DataFrame: Merged DataFrame where trades pick up the latest matching quote.
    """
    trades_sorted = trades_df.sort_values(time_col)
    quotes_sorted = quotes_df.sort_values(time_col)

    return pd.merge_asof(
        trades_sorted,
        quotes_sorted,
        on=time_col,
        by=by_col,
        direction=direction,
        suffixes=("_trade", "_quote"),
    )

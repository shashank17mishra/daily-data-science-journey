"""Pandas Sorting and Ranking operations for data analysis."""

import pandas as pd


def sort_multi_column(
    df: pd.DataFrame,
    by: list[str],
    ascending: list[bool] | bool = True,
    ignore_index: bool = True,
) -> pd.DataFrame:
    """Sort DataFrame by multiple columns.

    Args:
        df: Input DataFrame.
        by: List of column names to sort by.
        ascending: Bool or list of bools for sort direction.
        ignore_index: Whether to reset index after sorting.

    Returns:
        Sorted DataFrame.
    """
    if df.empty:
        return df.copy()

    sorted_df = df.sort_values(by=by, ascending=ascending)
    if ignore_index:
        sorted_df = sorted_df.reset_index(drop=True)
    return sorted_df


def compute_ranks(
    df: pd.DataFrame,
    value_col: str,
    rank_col_name: str = "rank",
    group_col: str | None = None,
    method: str = "min",
    ascending: bool = False,
) -> pd.DataFrame:
    """Compute numerical ranks for a specified column, optionally within groups.

    Args:
        df: Input DataFrame.
        value_col: Column to compute ranks for.
        rank_col_name: Output column name for ranks.
        group_col: Optional column name to group by before ranking.
        method: Ranking method ('average', 'min', 'max', 'first', 'dense').
        ascending: Rank order direction (False = highest value gets rank 1).

    Returns:
        DataFrame with an added rank column.
    """
    result = df.copy()
    if group_col:
        result[rank_col_name] = result.groupby(group_col)[value_col].rank(
            method=method, ascending=ascending
        )
    else:
        result[rank_col_name] = result[value_col].rank(
            method=method, ascending=ascending
        )
    return result


def compute_percentile_ranks(
    df: pd.DataFrame,
    value_col: str,
    pct_col_name: str = "percentile_rank",
    group_col: str | None = None,
    ascending: bool = True,
) -> pd.DataFrame:
    """Compute percentile ranks (0.0 to 1.0 scale) for a specified column.

    Args:
        df: Input DataFrame.
        value_col: Column to compute percentile ranks for.
        pct_col_name: Output column name for percentile ranks.
        group_col: Optional column name to group by before ranking.
        ascending: Order direction (True = lowest value gets lowest percentile).

    Returns:
        DataFrame with added percentile rank column.
    """
    result = df.copy()
    if group_col:
        result[pct_col_name] = result.groupby(group_col)[value_col].rank(
            pct=True, ascending=ascending
        )
    else:
        result[pct_col_name] = result[value_col].rank(
            pct=True, ascending=ascending
        )
    return result


def get_top_k_per_group(
    df: pd.DataFrame,
    group_col: str,
    value_col: str,
    k: int = 3,
    ascending: bool = False,
) -> pd.DataFrame:
    """Retrieve top K records per group based on values in value_col.

    Args:
        df: Input DataFrame.
        group_col: Column to group by.
        value_col: Column to rank/sort by.
        k: Number of top records to retrieve per group.
        ascending: Sorting order for selecting top records.

    Returns:
        DataFrame filtered to top K records per group.
    """
    sorted_df = df.sort_values(
        by=[group_col, value_col], ascending=[True, ascending]
    )
    top_k = sorted_df.groupby(group_col).head(k).reset_index(drop=True)
    return top_k

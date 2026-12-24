"""Pandas Duplicate Removal & Deduplication module."""

from typing import Dict, List, Optional, Union
import pandas as pd


class DataDeduplicator:
    """Utility class for identifying, analyzing, and resolving duplicate records in DataFrames."""

    @staticmethod
    def identify_duplicates_summary(
        df: pd.DataFrame, subset: Optional[List[str]] = None
    ) -> Dict[str, Union[int, float]]:
        """Summarize duplicate statistics in a DataFrame.

        Args:
            df: The input pandas DataFrame.
            subset: List of column names to consider for identifying duplicates.

        Returns:
            Dictionary containing total_rows, duplicate_count, unique_count,
            and duplicate_percentage.
        """
        if df.empty:
            return {
                "total_rows": 0,
                "duplicate_count": 0,
                "unique_count": 0,
                "duplicate_percentage": 0.0,
            }

        duplicate_mask = df.duplicated(subset=subset, keep="first")
        duplicate_count = int(duplicate_mask.sum())
        total_rows = len(df)
        unique_count = total_rows - duplicate_count
        duplicate_percentage = round((duplicate_count / total_rows) * 100, 2)

        return {
            "total_rows": total_rows,
            "duplicate_count": duplicate_count,
            "unique_count": unique_count,
            "duplicate_percentage": duplicate_percentage,
        }

    @staticmethod
    def remove_simple_duplicates(
        df: pd.DataFrame,
        subset: Optional[List[str]] = None,
        keep: str = "first",
    ) -> pd.DataFrame:
        """Remove duplicate rows based on subset and keep policy.

        Args:
            df: Input DataFrame.
            subset: Columns to evaluate for duplicate checking.
            keep: Policy for keeping duplicates ('first', 'last', or False).

        Returns:
            Deduplicated DataFrame with reset index.
        """
        deduped = df.drop_duplicates(subset=subset, keep=keep)
        return deduped.reset_index(drop=True)

    @staticmethod
    def deduplicate_by_priority(
        df: pd.DataFrame,
        subset: List[str],
        priority_column: str,
        ascending: bool = False,
    ) -> pd.DataFrame:
        """Deduplicate records by keeping the record with highest/lowest priority.

        Args:
            df: Input DataFrame.
            subset: Columns defining identity/uniqueness group.
            priority_column: Column used to rank duplicates.
            ascending: If True, keep smallest priority value; if False, keep largest.

        Returns:
            Deduplicated DataFrame sorted by subset index.
        """
        if priority_column not in df.columns:
            raise ValueError(f"Priority column '{priority_column}' not found in DataFrame.")

        sorted_df = df.sort_values(
            by=subset + [priority_column],
            ascending=[True] * len(subset) + [ascending],
        )
        deduped = sorted_df.drop_duplicates(subset=subset, keep="first")
        return deduped.reset_index(drop=True)

    @staticmethod
    def merge_duplicate_records(
        df: pd.DataFrame,
        key_columns: List[str],
        aggregation_rules: Dict[str, str],
    ) -> pd.DataFrame:
        """Aggregate duplicate records based on key columns and aggregation functions.

        Args:
            df: Input DataFrame.
            key_columns: Columns identifying duplicate groups.
            aggregation_rules: Dictionary mapping column names to aggregation functions
                (e.g., {'timestamp': 'max', 'score': 'mean'}).

        Returns:
            Aggregated DataFrame with duplicates merged into single records per key combination.
        """
        if df.empty:
            return df.copy()

        merged = (
            df.groupby(key_columns, as_index=False, dropna=False)
            .agg(aggregation_rules)
        )
        return merged.reset_index(drop=True)

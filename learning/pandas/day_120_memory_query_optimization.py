"""Pandas Memory Reduction and Fast Query Engine Optimization utilities."""

from typing import Tuple, List, Optional, Dict, Any
import pandas as pd
import numpy as np


class MemoryOptimizer:
    """Utility class to analyze and reduce DataFrame memory usage."""

    @staticmethod
    def get_memory_usage_mb(df: pd.DataFrame) -> float:
        """Returns total memory usage of a DataFrame in Megabytes."""
        return float(df.memory_usage(deep=True).sum() / (1024 * 1024))

    @classmethod
    def optimize_dtypes(
        cls,
        df: pd.DataFrame,
        category_threshold: float = 0.5,
        exclude_cols: Optional[List[str]] = None
    ) -> Tuple[pd.DataFrame, Dict[str, Any]]:
        """
        Optimizes numerical and object columns to minimize memory footprint.

        Args:
            df: Input DataFrame to optimize.
            category_threshold: Unique value ratio threshold to convert object/string to category.
            exclude_cols: Columns to skip during optimization.

        Returns:
            Tuple of (Optimized DataFrame copy, stats dictionary).
        """
        if exclude_cols is None:
            exclude_cols = []

        df_optimized = df.copy()
        initial_memory = cls.get_memory_usage_mb(df)

        for col in df_optimized.columns:
            if col in exclude_cols:
                continue

            col_type = df_optimized[col].dtype

            if pd.api.types.is_integer_dtype(col_type):
                c_min = df_optimized[col].min()
                c_max = df_optimized[col].max()
                if c_min >= 0:
                    if c_max < 255:
                        df_optimized[col] = df_optimized[col].astype(np.uint8)
                    elif c_max < 65535:
                        df_optimized[col] = df_optimized[col].astype(np.uint16)
                    elif c_max < 4294967295:
                        df_optimized[col] = df_optimized[col].astype(np.uint32)
                else:
                    if c_min > np.iinfo(np.int8).min and c_max < np.iinfo(np.int8).max:
                        df_optimized[col] = df_optimized[col].astype(np.int8)
                    elif c_min > np.iinfo(np.int16).min and c_max < np.iinfo(np.int16).max:
                        df_optimized[col] = df_optimized[col].astype(np.int16)
                    elif c_min > np.iinfo(np.int32).min and c_max < np.iinfo(np.int32).max:
                        df_optimized[col] = df_optimized[col].astype(np.int32)

            elif pd.api.types.is_float_dtype(col_type):
                df_optimized[col] = pd.to_numeric(df_optimized[col], downcast="float")

            elif pd.api.types.is_object_dtype(col_type) or pd.api.types.is_string_dtype(col_type):
                num_unique = df_optimized[col].nunique()
                num_total = len(df_optimized[col])
                if num_total > 0 and (num_unique / num_total) < category_threshold:
                    df_optimized[col] = df_optimized[col].astype("category")

        final_memory = cls.get_memory_usage_mb(df_optimized)
        reduction_pct = ((initial_memory - final_memory) / initial_memory) * 100 if initial_memory > 0 else 0.0

        stats = {
            "initial_memory_mb": round(initial_memory, 4),
            "final_memory_mb": round(final_memory, 4),
            "reduction_percent": round(reduction_pct, 2)
        }

        return df_optimized, stats


class QueryOptimizer:
    """Optimized DataFrame filtering and computation using pd.eval and df.query."""

    @staticmethod
    def fast_query(df: pd.DataFrame, expr: str, engine: str = "python") -> pd.DataFrame:
        """
        Executes filtering query on DataFrame.

        Args:
            df: Target DataFrame.
            expr: Query string condition.
            engine: Execution engine ('python' or 'numexpr').

        Returns:
            Filtered DataFrame subset.
        """
        return df.query(expr, engine=engine)

    @staticmethod
    def fast_eval_column(
        df: pd.DataFrame,
        new_col: str,
        expr: str
    ) -> pd.DataFrame:
        """
        Computes a new column dynamically using pd.eval for memory-efficient vectorized operation.

        Args:
            df: Input DataFrame.
            new_col: Column name to create/assign.
            expr: Arithmetic or boolean formula string.

        Returns:
            DataFrame with computed column added.
        """
        res_df = df.copy()
        res_df[new_col] = res_df.eval(expr)
        return res_df

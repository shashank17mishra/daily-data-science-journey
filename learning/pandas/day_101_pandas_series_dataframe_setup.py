"""Pandas Series & DataFrame Setup pipeline implementation."""

from typing import Any, Dict, List, Optional
import pandas as pd
import numpy as np


class DataSchemaError(ValueError):
    """Raised when input data does not meet schema requirements."""
    pass


def create_time_indexed_series(
    values: List[Any],
    start_date: str,
    freq: str = "D",
    name: Optional[str] = None,
    dtype: Optional[Any] = None,
) -> pd.Series:
    """Create a pandas Series indexed by a DatetimeIndex.

    Args:
        values: Sequence of data values.
        start_date: ISO date string for sequence start (YYYY-MM-DD).
        freq: Frequency string for pd.date_range.
        name: Name attribute for the Series.
        dtype: Explicit NumPy/Pandas data type.

    Returns:
        pd.Series with DatetimeIndex.
    """
    if not values:
        idx = pd.DatetimeIndex([])
    else:
        idx = pd.date_range(start=start_date, periods=len(values), freq=freq)
    return pd.Series(data=values, index=idx, name=name, dtype=dtype)


class DataFrameSetupPipeline:
    """Pipeline for constructing, enforcing schemas, and attaching Series to DataFrames."""

    def __init__(self, schema: Dict[str, Dict[str, Any]]):
        """Initialize pipeline with column schema definitions.

        Schema format:
        {
            "col_name": {
                "dtype": "int64" | "float64" | "datetime64[ns]" | "category" | "object",
                "required": bool,
                "default": Any
            }
        }
        """
        self.schema = schema

    def validate_and_build(
        self, records: List[Dict[str, Any]], index_col: Optional[str] = None
    ) -> pd.DataFrame:
        """Build a structured DataFrame from dictionary records conforming to schema.

        Args:
            records: List of dictionary rows.
            index_col: Optional column name to set as index.

        Returns:
            pd.DataFrame matching specified schema.

        Raises:
            DataSchemaError: If required columns are missing or type conversion fails.
        """
        if not records:
            df = pd.DataFrame(columns=list(self.schema.keys()))
        else:
            df = pd.DataFrame(records)

        # Enforce column presence and defaults
        for col_name, rules in self.schema.items():
            if rules.get("required", False) and col_name not in df.columns:
                raise DataSchemaError(f"Missing required column: {col_name}")

            if col_name not in df.columns:
                df[col_name] = rules.get("default", np.nan)

            if "default" in rules and rules["default"] is not None:
                df[col_name] = df[col_name].fillna(rules["default"])

            target_dtype = rules.get("dtype")
            if target_dtype:
                try:
                    if target_dtype.startswith("datetime"):
                        df[col_name] = pd.to_datetime(df[col_name])
                    else:
                        df[col_name] = df[col_name].astype(target_dtype)
                except Exception as e:
                    raise DataSchemaError(
                        f"Failed converting column '{col_name}' to {target_dtype}: {e}"
                    ) from e

        # Keep schema order
        ordered_cols = [c for c in self.schema.keys() if c in df.columns]
        df = df[ordered_cols]

        if index_col:
            if index_col not in df.columns:
                raise DataSchemaError(f"Index column '{index_col}' not found in DataFrame.")
            df = df.set_index(index_col)

        return df

    def align_and_attach_series(
        self, df: pd.DataFrame, series: pd.Series, col_name: str, how: str = "left"
    ) -> pd.DataFrame:
        """Align a pandas Series with DataFrame index and attach as a column.

        Args:
            df: Input DataFrame.
            series: Series to align and attach.
            col_name: Name of new column.
            how: Join strategy ('left', 'inner', 'outer').

        Returns:
            pd.DataFrame with attached column.
        """
        temp_s = series.rename(col_name)
        if how == "left":
            result = df.copy()
            result[col_name] = temp_s.reindex(df.index)
            return result
        return df.join(temp_s, how=how)

    @staticmethod
    def summarize_dataframe(df: pd.DataFrame) -> Dict[str, Any]:
        """Extract metadata summary from a DataFrame.

        Args:
            df: Target DataFrame.

        Returns:
            Dictionary containing structural summary metrics.
        """
        return {
            "row_count": len(df),
            "column_count": len(df.columns),
            "columns": list(df.columns),
            "dtypes": {col: str(dtype) for col, dtype in df.dtypes.items()},
            "missing_counts": df.isna().sum().to_dict(),
            "memory_usage_bytes": int(df.memory_usage(deep=True).sum()),
        }

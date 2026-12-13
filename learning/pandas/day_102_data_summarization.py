import pandas as pd
import numpy as np


def summarize_numeric(df: pd.DataFrame) -> pd.DataFrame:
    """Generate comprehensive summary statistics for numeric columns in a DataFrame.

    Calculates count, mean, std, min, quantiles (25%, 50%, 75%), max,
    skewness, kurtosis, missing count, and missing percentage.
    """
    if df.empty:
        return pd.DataFrame()

    numeric_df = df.select_dtypes(include=[np.number])
    if numeric_df.empty:
        return pd.DataFrame()

    stats = []
    for col in numeric_df.columns:
        series = numeric_df[col].dropna()
        n_missing = int(df[col].isna().sum())
        missing_pct = float((n_missing / len(df)) * 100) if len(df) > 0 else 0.0

        if series.empty:
            stats.append({
                "column": col,
                "count": 0,
                "mean": np.nan,
                "std": np.nan,
                "min": np.nan,
                "25%": np.nan,
                "50%": np.nan,
                "75%": np.nan,
                "max": np.nan,
                "skewness": np.nan,
                "kurtosis": np.nan,
                "missing_count": n_missing,
                "missing_percent": missing_pct,
            })
        else:
            stats.append({
                "column": col,
                "count": int(series.count()),
                "mean": float(series.mean()),
                "std": float(series.std()) if len(series) > 1 else 0.0,
                "min": float(series.min()),
                "25%": float(series.quantile(0.25)),
                "50%": float(series.median()),
                "75%": float(series.quantile(0.75)),
                "max": float(series.max()),
                "skewness": float(series.skew()) if len(series) > 2 else 0.0,
                "kurtosis": float(series.kurtosis()) if len(series) > 3 else 0.0,
                "missing_count": n_missing,
                "missing_percent": round(missing_pct, 2),
            })

    result = pd.DataFrame(stats)
    if not result.empty:
        result.set_index("column", inplace=True)
    return result


def detect_outliers_iqr(df: pd.DataFrame, factor: float = 1.5) -> pd.DataFrame:
    """Detect outliers using the Interquartile Range (IQR) method for numeric columns.

    Returns a DataFrame containing Q1, Q3, IQR, bounds, and outlier counts per column.
    """
    if df.empty:
        return pd.DataFrame()

    numeric_df = df.select_dtypes(include=[np.number])
    if numeric_df.empty:
        return pd.DataFrame()

    outlier_summary = []
    for col in numeric_df.columns:
        series = numeric_df[col].dropna()
        if series.empty:
            continue

        q1 = float(series.quantile(0.25))
        q3 = float(series.quantile(0.75))
        iqr = q3 - q1
        lower_bound = q1 - (factor * iqr)
        upper_bound = q3 + (factor * iqr)

        outliers = series[(series < lower_bound) | (series > upper_bound)]

        outlier_summary.append({
            "column": col,
            "q1": q1,
            "q3": q3,
            "iqr": iqr,
            "lower_bound": lower_bound,
            "upper_bound": upper_bound,
            "outlier_count": len(outliers),
            "outlier_pct": round((len(outliers) / len(df)) * 100, 2),
        })

    result = pd.DataFrame(outlier_summary)
    if not result.empty:
        result.set_index("column", inplace=True)
    return result


def profile_categorical(df: pd.DataFrame) -> dict[str, dict]:
    """Generate profiling statistics for non-numeric/categorical columns.

    Returns a dictionary mapping column names to unique counts, most frequent values, and missing value counts.
    """
    if df.empty:
        return {}

    profiles = {}
    for col in df.columns:
        if (
            pd.api.types.is_object_dtype(df[col])
            or pd.api.types.is_string_dtype(df[col])
            or pd.api.types.is_categorical_dtype(df[col])
            or pd.api.types.is_bool_dtype(df[col])
        ):
            series = df[col]
            total_count = len(series)
            non_null_series = series.dropna()
            missing_count = int(series.isna().sum())

            if non_null_series.empty:
                profiles[col] = {
                    "unique_count": 0,
                    "top_category": None,
                    "top_freq": 0,
                    "top_pct": 0.0,
                    "missing_count": missing_count,
                    "missing_pct": round((missing_count / total_count) * 100, 2) if total_count > 0 else 0.0,
                }
            else:
                val_counts = non_null_series.value_counts()
                top_cat = val_counts.index[0]
                top_freq = int(val_counts.iloc[0])
                top_pct = round((top_freq / total_count) * 100, 2)

                profiles[col] = {
                    "unique_count": int(non_null_series.nunique()),
                    "top_category": top_cat,
                    "top_freq": top_freq,
                    "top_pct": top_pct,
                    "missing_count": missing_count,
                    "missing_pct": round((missing_count / total_count) * 100, 2),
                }

    return profiles


def inspect_data_quality(df: pd.DataFrame) -> dict:
    """Perform overall data quality inspection on a DataFrame.

    Returns summary metrics including memory usage, duplicate rows, missing cells, etc.
    """
    if df.empty:
        return {
            "total_rows": 0,
            "total_columns": 0,
            "total_cells": 0,
            "memory_bytes": 0,
            "duplicate_rows": 0,
            "missing_cells": 0,
            "missing_pct": 0.0,
            "columns_with_missing": [],
        }

    total_rows = len(df)
    total_columns = len(df.columns)
    total_cells = total_rows * total_columns
    memory_bytes = int(df.memory_usage(deep=True).sum())
    duplicate_rows = int(df.duplicated().sum())
    missing_cells = int(df.isna().sum().sum())
    missing_pct = round((missing_cells / total_cells) * 100, 2) if total_cells > 0 else 0.0
    cols_with_missing = [str(col) for col in df.columns if df[col].isna().sum() > 0]

    return {
        "total_rows": total_rows,
        "total_columns": total_columns,
        "total_cells": total_cells,
        "memory_bytes": memory_bytes,
        "duplicate_rows": duplicate_rows,
        "missing_cells": missing_cells,
        "missing_pct": missing_pct,
        "columns_with_missing": cols_with_missing,
    }

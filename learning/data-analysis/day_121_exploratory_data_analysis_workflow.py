"""
Day 121: Exploratory Data Analysis Workflow
Implements a reusable, modular EDA workflow class to summarize datasets,
detect missing data, analyze statistical distributions, identify outliers,
calculate correlation matrices, and produce metadata for visualization.
"""

import pandas as pd
import numpy as np


class EDAWorkflow:
    """Automated Exploratory Data Analysis (EDA) engine for tabular datasets."""

    def __init__(self, df: pd.DataFrame):
        """Initialize the EDA workflow with a pandas DataFrame copy.

        Args:
            df (pd.DataFrame): Input dataset for analysis.

        Raises:
            TypeError: If input is not a pandas DataFrame.
        """
        if not isinstance(df, pd.DataFrame):
            raise TypeError("Input must be a valid pandas DataFrame.")
        self.df = df.copy()

    def get_missing_data_report(self) -> pd.DataFrame:
        """Compute missing value counts and percentages per column.

        Returns:
            pd.DataFrame: Missing data report sorted descending by missing count.
        """
        total_missing = self.df.isna().sum()
        percent_missing = (total_missing / len(self.df)) * 100 if len(self.df) > 0 else total_missing * 0
        report = pd.DataFrame({
            "missing_count": total_missing,
            "missing_percentage": percent_missing.round(2),
            "dtype": self.df.dtypes
        })
        return report.sort_values(by="missing_count", ascending=False)

    def get_summary_statistics(self) -> dict:
        """Generate statistical summaries for numeric and categorical columns.

        Returns:
            dict: Dictionary with 'numeric' and 'categorical' summary statistics.
        """
        numeric_cols = [c for c in self.df.columns if pd.api.types.is_numeric_dtype(self.df[c])]
        categorical_cols = [c for c in self.df.columns if not pd.api.types.is_numeric_dtype(self.df[c])]

        numeric_stats = self.df[numeric_cols].describe().to_dict() if numeric_cols else {}
        categorical_stats = {}

        for col in categorical_cols:
            series = self.df[col].dropna()
            if series.empty:
                categorical_stats[col] = {
                    "count": 0,
                    "unique": 0,
                    "top": None,
                    "freq": 0
                }
            else:
                top_val = series.mode().iloc[0]
                categorical_stats[col] = {
                    "count": int(len(series)),
                    "unique": int(series.nunique()),
                    "top": str(top_val),
                    "freq": int((series == top_val).sum())
                }

        return {
            "numeric": numeric_stats,
            "categorical": categorical_stats
        }

    def detect_outliers(self, column: str, method: str = "iqr", threshold: float = 1.5) -> dict:
        """Detect outliers in a specified numeric column using IQR or Z-score method.

        Args:
            column (str): Name of the column to analyze.
            method (str): Method used for detection ('iqr' or 'zscore'). Default 'iqr'.
            threshold (float): Multiplier for IQR or Z-score limit. Default 1.5.

        Returns:
            dict: Detailed outlier report including bounds, indices, and counts.

        Raises:
            KeyError: If column is not found in DataFrame.
            ValueError: If column is non-numeric or method is invalid.
        """
        if column not in self.df.columns:
            raise KeyError(f"Column '{column}' not found in DataFrame.")

        if not pd.api.types.is_numeric_dtype(self.df[column]):
            raise ValueError(f"Column '{column}' is not a numeric dtype.")

        if method not in ("iqr", "zscore"):
            raise ValueError(f"Invalid method '{method}'. Supported methods are 'iqr' and 'zscore'.")

        series = self.df[column].dropna()
        if series.empty:
            return {
                "column": column,
                "method": method,
                "outlier_count": 0,
                "outlier_percentage": 0.0,
                "bounds": (None, None),
                "outlier_indices": []
            }

        if method == "iqr":
            q25 = float(series.quantile(0.25))
            q75 = float(series.quantile(0.75))
            iqr = q75 - q25
            lower_bound = q25 - (threshold * iqr)
            upper_bound = q75 + (threshold * iqr)
            outliers = series[(series < lower_bound) | (series > upper_bound)]
        else:
            mean = float(series.mean())
            std = float(series.std(ddof=0))
            if std == 0:
                lower_bound, upper_bound = mean, mean
                outliers = pd.Series(dtype=series.dtype)
            else:
                z_scores = np.abs((series - mean) / std)
                outliers = series[z_scores > threshold]
                lower_bound = mean - (threshold * std)
                upper_bound = mean + (threshold * std)

        outlier_indices = outliers.index.tolist()
        outlier_count = len(outliers)
        outlier_pct = (outlier_count / len(series)) * 100 if len(series) > 0 else 0.0

        return {
            "column": column,
            "method": method,
            "outlier_count": outlier_count,
            "outlier_percentage": round(outlier_pct, 2),
            "bounds": (round(lower_bound, 4), round(upper_bound, 4)),
            "outlier_indices": outlier_indices
        }

    def calculate_correlations(self, method: str = "pearson") -> pd.DataFrame:
        """Calculate pairwise correlation matrix for numeric columns.

        Args:
            method (str): Correlation method ('pearson', 'kendall', 'spearman').

        Returns:
            pd.DataFrame: Pairwise correlation matrix.

        Raises:
            ValueError: If no numeric columns exist or method is invalid.
        """
        if method not in ("pearson", "kendall", "spearman"):
            raise ValueError(f"Invalid correlation method '{method}'.")

        numeric_cols = [c for c in self.df.columns if pd.api.types.is_numeric_dtype(self.df[c])]
        if not numeric_cols:
            raise ValueError("No numeric columns available to compute correlation matrix.")

        return self.df[numeric_cols].corr(method=method)

    def generate_visualization_specs(self) -> list:
        """Generate structured metadata specifications for recommended EDA visualizations.

        Returns:
            list: List of visualization specification dictionaries.
        """
        specs = []
        numeric_cols = [c for c in self.df.columns if pd.api.types.is_numeric_dtype(self.df[c])]
        categorical_cols = [c for c in self.df.columns if not pd.api.types.is_numeric_dtype(self.df[c])]

        for col in numeric_cols:
            specs.append({
                "chart_type": "histogram",
                "target_column": col,
                "title": f"Distribution of {col}"
            })

        for col in categorical_cols:
            specs.append({
                "chart_type": "bar",
                "target_column": col,
                "title": f"Count Distribution of {col}"
            })

        if len(numeric_cols) >= 2:
            specs.append({
                "chart_type": "heatmap",
                "target_column": numeric_cols,
                "title": "Correlation Heatmap"
            })

        return specs

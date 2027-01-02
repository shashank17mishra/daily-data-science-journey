"""Outlier detection algorithms using Z-Score, IQR, and Modified Z-Score methods."""

from dataclasses import dataclass
from typing import Dict, List, Literal, Tuple, Union
import numpy as np
import pandas as pd


@dataclass
class OutlierReport:
    """Summary statistics and mask for identified outliers."""

    method: str
    total_records: int
    outlier_count: int
    outlier_percentage: float
    bounds: Tuple[float, float]
    outlier_indices: List[Union[int, str]]

    def to_dict(self) -> dict:
        """Convert report summary to dictionary."""
        return {
            "method": self.method,
            "total_records": self.total_records,
            "outlier_count": self.outlier_count,
            "outlier_percentage": round(self.outlier_percentage, 2),
            "lower_bound": round(self.bounds[0], 4),
            "upper_bound": round(self.bounds[1], 4),
            "outlier_indices": self.outlier_indices,
        }


class OutlierDetector:
    """Utility class providing standard and robust univariate outlier detection methods."""

    @staticmethod
    def z_score(
        data: pd.Series, threshold: float = 3.0
    ) -> Tuple[pd.Series, OutlierReport]:
        """Detect outliers using standard Z-score (assumes Gaussian distribution).

        Z = (X - mean) / std_dev
        """
        if data.empty:
            raise ValueError("Input data series cannot be empty.")

        mean = data.mean()
        std = data.std(ddof=1)

        if std == 0 or np.isnan(std):
            mask = pd.Series(False, index=data.index)
            bounds = (float(mean), float(mean))
        else:
            z_scores = (data - mean) / std
            mask = z_scores.abs() > threshold
            bounds = (mean - threshold * std, mean + threshold * std)

        outlier_indices = data.index[mask].tolist()
        count = int(mask.sum())
        pct = (count / len(data)) * 100.0 if len(data) > 0 else 0.0

        report = OutlierReport(
            method="z_score",
            total_records=len(data),
            outlier_count=count,
            outlier_percentage=pct,
            bounds=(float(bounds[0]), float(bounds[1])),
            outlier_indices=outlier_indices,
        )
        return mask, report

    @staticmethod
    def iqr(
        data: pd.Series, factor: float = 1.5
    ) -> Tuple[pd.Series, OutlierReport]:
        """Detect outliers using the Interquartile Range (IQR) method (non-parametric).

        IQR = Q3 - Q1
        Lower Bound = Q1 - factor * IQR
        Upper Bound = Q3 + factor * IQR
        """
        if data.empty:
            raise ValueError("Input data series cannot be empty.")

        q1 = data.quantile(0.25)
        q3 = data.quantile(0.75)
        iqr_val = q3 - q1

        lower_bound = q1 - factor * iqr_val
        upper_bound = q3 + factor * iqr_val

        mask = (data < lower_bound) | (data > upper_bound)
        outlier_indices = data.index[mask].tolist()
        count = int(mask.sum())
        pct = (count / len(data)) * 100.0 if len(data) > 0 else 0.0

        report = OutlierReport(
            method="iqr",
            total_records=len(data),
            outlier_count=count,
            outlier_percentage=pct,
            bounds=(float(lower_bound), float(upper_bound)),
            outlier_indices=outlier_indices,
        )
        return mask, report

    @staticmethod
    def modified_z_score(
        data: pd.Series, threshold: float = 3.5
    ) -> Tuple[pd.Series, OutlierReport]:
        """Detect outliers using Median Absolute Deviation (MAD) modified Z-score.

        Modified Z = 0.6745 * (X - median) / MAD
        """
        if data.empty:
            raise ValueError("Input data series cannot be empty.")

        median = data.median()
        mad = (data - median).abs().median()

        if mad == 0:
            mask = pd.Series(False, index=data.index)
            bounds = (float(median), float(median))
        else:
            mod_z = 0.6745 * (data - median) / mad
            mask = mod_z.abs() > threshold
            delta = (threshold * mad) / 0.6745
            bounds = (median - delta, median + delta)

        outlier_indices = data.index[mask].tolist()
        count = int(mask.sum())
        pct = (count / len(data)) * 100.0 if len(data) > 0 else 0.0

        report = OutlierReport(
            method="modified_z_score",
            total_records=len(data),
            outlier_count=count,
            outlier_percentage=pct,
            bounds=(float(bounds[0]), float(bounds[1])),
            outlier_indices=outlier_indices,
        )
        return mask, report

    @classmethod
    def analyze_dataframe(
        cls,
        df: pd.DataFrame,
        columns: List[str],
        method: Literal["z_score", "iqr", "modified_z_score"] = "iqr",
        **kwargs
    ) -> Tuple[pd.DataFrame, Dict[str, OutlierReport]]:
        """Run selected outlier detection method across dataframe numeric columns."""
        mask_df = pd.DataFrame(index=df.index)
        reports = {}

        method_map = {
            "z_score": cls.z_score,
            "iqr": cls.iqr,
            "modified_z_score": cls.modified_z_score,
        }

        if method not in method_map:
            raise ValueError(f"Unsupported method: {method}. Choose from {list(method_map.keys())}")

        detector_fn = method_map[method]

        for col in columns:
            if col not in df.columns:
                raise KeyError(f"Column '{col}' not found in DataFrame.")
            col_mask, report = detector_fn(df[col], **kwargs)
            mask_df[col] = col_mask
            reports[col] = report

        return mask_df, reports

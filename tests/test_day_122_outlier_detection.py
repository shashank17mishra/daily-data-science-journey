"""Unit tests for Outlier Detection via IQR and Z-Score methods."""

import sys
from pathlib import Path
import numpy as np
import pandas as pd
import pytest

# Enable direct module import from category folder
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "learning" / "data-analysis"))
from day_122_outlier_detection import OutlierDetector, OutlierReport


@pytest.fixture
def sample_series():
    """Returns a Pandas series with clear outliers."""
    data = [10.0, 10.2, 9.8, 10.1, 10.0, 9.9, 10.3, 9.7, 10.0, 100.0, -50.0]
    return pd.Series(data)


@pytest.fixture
def sample_df():
    """Returns a Pandas DataFrame with numeric columns."""
    return pd.DataFrame({
        "val1": [10, 12, 11, 10, 9, 11, 100],
        "val2": [5, 5, 6, 5, 4, 5, -30]
    })


def test_z_score_detection(sample_series):
    mask, report = OutlierDetector.z_score(sample_series, threshold=2.0)
    assert isinstance(report, OutlierReport)
    assert report.outlier_count >= 1
    assert 9 in report.outlier_indices or 10 in report.outlier_indices
    assert report.method == "z_score"


def test_iqr_detection(sample_series):
    mask, report = OutlierDetector.iqr(sample_series, factor=1.5)
    assert report.method == "iqr"
    assert report.outlier_count == 2
    assert 9 in report.outlier_indices
    assert 10 in report.outlier_indices
    assert mask.iloc[9] == True
    assert mask.iloc[10] == True


def test_modified_z_score_detection(sample_series):
    mask, report = OutlierDetector.modified_z_score(sample_series, threshold=3.5)
    assert report.method == "modified_z_score"
    assert report.outlier_count == 2
    assert report.outlier_indices == [9, 10]


def test_empty_series_raises_error():
    empty_s = pd.Series([], dtype=float)
    with pytest.raises(ValueError, match="Input data series cannot be empty"):
        OutlierDetector.z_score(empty_s)
    with pytest.raises(ValueError, match="Input data series cannot be empty"):
        OutlierDetector.iqr(empty_s)


def test_zero_variance_series():
    constant_s = pd.Series([5.0] * 10)
    mask, report = OutlierDetector.z_score(constant_s)
    assert report.outlier_count == 0
    assert not mask.any()

    mask_mod, report_mod = OutlierDetector.modified_z_score(constant_s)
    assert report_mod.outlier_count == 0
    assert not mask_mod.any()


def test_analyze_dataframe(sample_df):
    mask_df, reports = OutlierDetector.analyze_dataframe(
        sample_df, columns=["val1", "val2"], method="iqr"
    )
    assert "val1" in reports
    assert "val2" in reports
    assert mask_df["val1"].iloc[-1] == True
    assert mask_df["val2"].iloc[-1] == True


def test_report_to_dict(sample_series):
    _, report = OutlierDetector.iqr(sample_series)
    d = report.to_dict()
    assert "method" in d
    assert "lower_bound" in d
    assert "upper_bound" in d
    assert d["total_records"] == len(sample_series)

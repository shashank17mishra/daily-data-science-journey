import numpy as np
import pandas as pd
import pytest

from learning.pandas.day_102_data_summarization import (
    detect_outliers_iqr,
    inspect_data_quality,
    profile_categorical,
    summarize_numeric,
)


@pytest.fixture
def sample_df():
    return pd.DataFrame(
        {
            "age": [25, 30, 35, 40, 120, np.nan],
            "income": [50000.0, 60000.0, 70000.0, 80000.0, 90000.0, 100000.0],
            "gender": ["M", "F", "F", "M", "F", None],
            "city": ["NY", "LA", "NY", "SF", "NY", "LA"],
            "is_active": [True, True, False, True, False, True],
        }
    )


def test_summarize_numeric(sample_df):
    summary = summarize_numeric(sample_df)
    assert not summary.empty
    assert "age" in summary.index
    assert "income" in summary.index
    assert summary.loc["age", "count"] == 5
    assert summary.loc["age", "missing_count"] == 1
    assert summary.loc["income", "missing_count"] == 0
    assert summary.loc["income", "min"] == 50000.0
    assert summary.loc["income", "max"] == 100000.0


def test_summarize_numeric_empty():
    empty_df = pd.DataFrame()
    summary = summarize_numeric(empty_df)
    assert summary.empty

    no_numeric_df = pd.DataFrame({"a": ["x", "y"], "b": ["u", "v"]})
    summary_no_num = summarize_numeric(no_numeric_df)
    assert summary_no_num.empty


def test_detect_outliers_iqr(sample_df):
    outliers = detect_outliers_iqr(sample_df, factor=1.5)
    assert "age" in outliers.index
    assert outliers.loc["age", "outlier_count"] == 1
    assert outliers.loc["income", "outlier_count"] == 0


def test_detect_outliers_iqr_empty():
    empty_df = pd.DataFrame()
    outliers = detect_outliers_iqr(empty_df)
    assert outliers.empty


def test_profile_categorical(sample_df):
    profile = profile_categorical(sample_df)
    assert "gender" in profile
    assert profile["gender"]["unique_count"] == 2
    assert profile["gender"]["top_category"] == "F"
    assert profile["gender"]["top_freq"] == 3
    assert profile["gender"]["missing_count"] == 1

    assert "city" in profile
    assert profile["city"]["unique_count"] == 3
    assert profile["city"]["top_category"] == "NY"
    assert profile["city"]["top_freq"] == 3


def test_profile_categorical_empty():
    empty_df = pd.DataFrame()
    profile = profile_categorical(empty_df)
    assert profile == {}


def test_inspect_data_quality():
    df = pd.DataFrame(
        {
            "a": [1, 2, 1, 3],
            "b": [10, 20, 10, None],
        }
    )
    quality = inspect_data_quality(df)

    assert quality["total_rows"] == 4
    assert quality["total_columns"] == 2
    assert quality["total_cells"] == 8
    assert quality["duplicate_rows"] == 1
    assert quality["missing_cells"] == 1
    assert quality["columns_with_missing"] == ["b"]
    assert quality["memory_bytes"] > 0


def test_inspect_data_quality_empty():
    empty_df = pd.DataFrame()
    quality = inspect_data_quality(empty_df)

    assert quality["total_rows"] == 0
    assert quality["duplicate_rows"] == 0
    assert quality["missing_cells"] == 0
    assert quality["columns_with_missing"] == []

"""Tests for missing values handling pipeline."""

import numpy as np
import pandas as pd
import pytest

from learning.pandas.day_104_missing_values import MissingDataHandler


@pytest.fixture
def sample_missing_df():
    """Fixture creating sample DataFrame with various missing pattern types."""
    return pd.DataFrame(
        {
            "department": ["HR", "Engineering", "Engineering", "HR", "Sales", np.nan],
            "salary": [50000.0, np.nan, 80000.0, 55000.0, np.nan, 60000.0],
            "experience": [2.0, 5.0, np.nan, 3.0, 10.0, 1.0],
            "city": ["NY", np.nan, "SF", np.nan, "NY", np.nan],
            "all_null": [np.nan] * 6,
        }
    )


def test_summarize_missing(sample_missing_df):
    """Test missing data summary calculation."""
    summary = MissingDataHandler.summarize_missing(sample_missing_df)

    assert "missing_count" in summary.columns
    assert "missing_percent" in summary.columns
    assert "dtype" in summary.columns
    assert summary.loc["all_null", "missing_count"] == 6
    assert summary.loc["all_null", "missing_percent"] == 100.0
    assert summary.iloc[0].name == "all_null"


def test_summarize_empty_df():
    """Test missing data summary on an empty DataFrame."""
    empty_df = pd.DataFrame()
    summary = MissingDataHandler.summarize_missing(empty_df)
    assert summary.empty


def test_impute_numeric_global(sample_missing_df):
    """Test global numeric imputation using median and zero."""
    res_median = MissingDataHandler.impute_numeric(
        sample_missing_df, columns=["salary"], strategy="median"
    )
    expected_median = sample_missing_df["salary"].median()
    assert res_median["salary"].isna().sum() == 0
    assert res_median.loc[1, "salary"] == expected_median

    res_zero = MissingDataHandler.impute_numeric(
        sample_missing_df, columns=["salary"], strategy="zero"
    )
    assert res_zero.loc[1, "salary"] == 0.0


def test_impute_numeric_group_by(sample_missing_df):
    """Test grouped numeric imputation."""
    res_grouped = MissingDataHandler.impute_numeric(
        sample_missing_df,
        columns=["salary"],
        strategy="mean",
        group_by="department",
    )
    assert res_grouped.loc[1, "salary"] == 80000.0


def test_impute_numeric_invalid_strategy(sample_missing_df):
    """Test error raised for invalid imputation strategy."""
    with pytest.raises(ValueError, match="Invalid strategy"):
        MissingDataHandler.impute_numeric(sample_missing_df, strategy="invalid")


def test_impute_categorical(sample_missing_df):
    """Test categorical imputation with mode and constant fill values."""
    res_mode = MissingDataHandler.impute_categorical(
        sample_missing_df, columns=["city"], strategy="mode"
    )
    assert res_mode["city"].isna().sum() == 0
    assert res_mode.loc[1, "city"] == "NY"

    res_const = MissingDataHandler.impute_categorical(
        sample_missing_df,
        columns=["city"],
        strategy="constant",
        fill_value="MissingCity",
    )
    assert res_const.loc[1, "city"] == "MissingCity"


def test_drop_missing_data(sample_missing_df):
    """Test column dropping by threshold and row dropping by subset."""
    res = MissingDataHandler.drop_missing_data(
        sample_missing_df, col_threshold_pct=0.5, row_subset=["department"]
    )
    assert "all_null" not in res.columns
    assert len(res) == 5
    assert "department" in res.columns


def test_add_missing_indicators(sample_missing_df):
    """Test missing indicator binary columns creation."""
    res = MissingDataHandler.add_missing_indicators(
        sample_missing_df, columns=["salary", "city"]
    )
    assert "salary_isna" in res.columns
    assert "city_isna" in res.columns
    assert res.loc[1, "salary_isna"] == 1
    assert res.loc[0, "salary_isna"] == 0
    assert res.loc[1, "city_isna"] == 1

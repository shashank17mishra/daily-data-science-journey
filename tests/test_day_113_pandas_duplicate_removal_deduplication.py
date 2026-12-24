"""Tests for Pandas Duplicate Removal & Deduplication module."""

import pytest
import pandas as pd
from learning.pandas.day_113_pandas_duplicate_removal_deduplication import DataDeduplicator


@pytest.fixture
def sample_user_data():
    """Provides sample DataFrame containing user activity with duplicates."""
    return pd.DataFrame(
        {
            "user_id": [101, 102, 101, 103, 102, 101],
            "email": [
                "alice@example.com",
                "bob@example.com",
                "alice@example.com",
                "charlie@example.com",
                "bob@example.com",
                "alice@example.com",
            ],
            "login_count": [5, 12, 8, 3, 15, 2],
            "last_active": [
                "2023-01-01",
                "2023-01-05",
                "2023-01-10",
                "2023-01-02",
                "2023-01-08",
                "2023-01-04",
            ],
        }
    )


def test_identify_duplicates_summary(sample_user_data):
    summary = DataDeduplicator.identify_duplicates_summary(
        sample_user_data, subset=["user_id"]
    )
    assert summary["total_rows"] == 6
    assert summary["duplicate_count"] == 3
    assert summary["unique_count"] == 3
    assert summary["duplicate_percentage"] == 50.0


def test_identify_duplicates_summary_empty():
    empty_df = pd.DataFrame(columns=["id", "name"])
    summary = DataDeduplicator.identify_duplicates_summary(empty_df)
    assert summary["total_rows"] == 0
    assert summary["duplicate_count"] == 0
    assert summary["duplicate_percentage"] == 0.0


def test_remove_simple_duplicates_keep_first(sample_user_data):
    result = DataDeduplicator.remove_simple_duplicates(
        sample_user_data, subset=["user_id"], keep="first"
    )
    assert len(result) == 3
    assert result.loc[result["user_id"] == 101, "login_count"].values[0] == 5


def test_remove_simple_duplicates_keep_last(sample_user_data):
    result = DataDeduplicator.remove_simple_duplicates(
        sample_user_data, subset=["user_id"], keep="last"
    )
    assert len(result) == 3
    assert result.loc[result["user_id"] == 101, "login_count"].values[0] == 2


def test_deduplicate_by_priority(sample_user_data):
    result = DataDeduplicator.deduplicate_by_priority(
        sample_user_data,
        subset=["user_id"],
        priority_column="login_count",
        ascending=False,
    )
    assert len(result) == 3
    assert result.loc[result["user_id"] == 101, "login_count"].values[0] == 8
    assert result.loc[result["user_id"] == 102, "login_count"].values[0] == 15


def test_deduplicate_by_priority_invalid_column(sample_user_data):
    with pytest.raises(ValueError, match="Priority column 'nonexistent' not found"):
        DataDeduplicator.deduplicate_by_priority(
            sample_user_data, subset=["user_id"], priority_column="nonexistent"
        )


def test_merge_duplicate_records(sample_user_data):
    agg_rules = {
        "login_count": "sum",
        "last_active": "max",
    }
    result = DataDeduplicator.merge_duplicate_records(
        sample_user_data, key_columns=["user_id", "email"], aggregation_rules=agg_rules
    )
    assert len(result) == 3
    alice_row = result[result["user_id"] == 101].iloc[0]
    assert alice_row["login_count"] == 15
    assert alice_row["last_active"] == "2023-01-10"

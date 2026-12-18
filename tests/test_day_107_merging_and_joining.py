"""Tests for Pandas Merging and Joining module."""

import pytest
import pandas as pd
from learning.pandas.day_107_merging_and_joining import (
    merge_customer_orders,
    join_on_index,
    validate_relational_merge,
    merge_nearest_events,
)


@pytest.fixture
def sample_customers():
    return pd.DataFrame(
        {
            "customer_id": [1, 2, 3, 4],
            "name": ["Alice", "Bob", "Charlie", "Diana"],
            "created_at": ["2023-01-01", "2023-01-02", "2023-01-03", "2023-01-04"],
        }
    )


@pytest.fixture
def sample_orders():
    return pd.DataFrame(
        {
            "order_id": [101, 102, 103, 104],
            "customer_id": [1, 2, 1, 5],
            "amount": [150.0, 200.0, 50.0, 300.0],
            "created_at": ["2023-02-01", "2023-02-02", "2023-02-03", "2023-02-04"],
        }
    )


def test_merge_customer_orders_inner(sample_customers, sample_orders):
    merged = merge_customer_orders(sample_customers, sample_orders, how="inner")
    assert len(merged) == 3
    assert set(merged["customer_id"]) == {1, 2}
    assert "created_at_customer" in merged.columns
    assert "created_at_order" in merged.columns


def test_merge_customer_orders_left(sample_customers, sample_orders):
    merged = merge_customer_orders(sample_customers, sample_orders, how="left")
    assert len(merged) == 5
    assert 3 in merged["customer_id"].values
    assert 4 in merged["customer_id"].values
    assert merged[merged["customer_id"] == 3]["order_id"].isna().all()


def test_merge_customer_orders_invalid_key(sample_customers, sample_orders):
    with pytest.raises(KeyError, match="Key 'non_existing' must exist"):
        merge_customer_orders(sample_customers, sample_orders, on_key="non_existing")


def test_join_on_index():
    df1 = pd.DataFrame({"val1": [10, 20, 30]}, index=["a", "b", "c"])
    df2 = pd.DataFrame({"val2": [100, 200]}, index=["a", "b"])

    result = join_on_index(df1, df2, how="left")
    assert len(result) == 3
    assert pd.isna(result.loc["c", "val2"])
    assert result.loc["a", "val2"] == 100


def test_validate_relational_merge_one_to_many(sample_customers, sample_orders):
    merged = validate_relational_merge(
        sample_customers, sample_orders, on="customer_id", relationship="one_to_many"
    )
    assert len(merged) == 3


def test_validate_relational_merge_failure(sample_customers, sample_orders):
    with pytest.raises(pd.errors.MergeError):
        validate_relational_merge(
            sample_customers, sample_orders, on="customer_id", relationship="one_to_one"
        )


def test_validate_relational_merge_invalid_relationship(sample_customers, sample_orders):
    with pytest.raises(ValueError, match="Invalid relationship"):
        validate_relational_merge(
            sample_customers, sample_orders, on="customer_id", relationship="invalid_type"
        )


def test_merge_nearest_events():
    trades = pd.DataFrame(
        {
            "timestamp": pd.to_datetime(["2023-01-01 10:00:05", "2023-01-01 10:00:15"]),
            "ticker": ["AAPL", "AAPL"],
            "price": [150.0, 151.0],
        }
    )

    quotes = pd.DataFrame(
        {
            "timestamp": pd.to_datetime(["2023-01-01 10:00:00", "2023-01-01 10:00:10"]),
            "ticker": ["AAPL", "AAPL"],
            "bid": [149.5, 150.5],
            "ask": [150.2, 151.2],
        }
    )

    result = merge_nearest_events(trades, quotes, time_col="timestamp", by_col="ticker")

    assert len(result) == 2
    assert result.iloc[0]["bid"] == 149.5
    assert result.iloc[1]["bid"] == 150.5

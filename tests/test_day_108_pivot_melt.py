"""
Tests for Day 108: Pandas Reshaping - Pivot & Melt
"""

import pandas as pd
import pytest
from learning.pandas.day_108_pivot_melt import (
    wide_to_long_melt,
    long_to_wide_pivot,
    convert_quarterly_sales_to_tidy,
)


@pytest.fixture
def sample_wide_data():
    return pd.DataFrame(
        {
            "Student": ["Alice", "Bob"],
            "Math": [90, 80],
            "Science": [95, 85],
            "English": [88, None],
        }
    )


@pytest.fixture
def sample_long_data():
    return pd.DataFrame(
        {
            "Store": ["S1", "S1", "S2", "S2", "S1", "S2"],
            "Category": ["Tech", "Home", "Tech", "Home", "Tech", "Home"],
            "Sales": [100, 150, 200, 250, 120, 260],
        }
    )


@pytest.fixture
def sample_quarterly_sales():
    return pd.DataFrame(
        {
            "Store": ["Store_A", "Store_B"],
            "Year": [2023, 2023],
            "Q1_Sales": [1000, 1500],
            "Q2_Sales": [1200, 1600],
            "Q3_Sales": [1100, 1400],
            "Q4_Sales": [1300, 1700],
        }
    )


def test_wide_to_long_melt(sample_wide_data):
    melted = wide_to_long_melt(
        sample_wide_data,
        id_vars=["Student"],
        value_vars=["Math", "Science", "English"],
        var_name="Subject",
        value_name="Score",
    )
    assert len(melted) == 6
    assert list(melted.columns) == ["Student", "Subject", "Score"]
    assert set(melted["Subject"].unique()) == {"Math", "Science", "English"}


def test_wide_to_long_melt_drop_na(sample_wide_data):
    melted = wide_to_long_melt(
        sample_wide_data,
        id_vars=["Student"],
        value_vars=["Math", "Science", "English"],
        var_name="Subject",
        value_name="Score",
        drop_na=True,
    )
    assert len(melted) == 5
    assert not melted["Score"].isna().any()


def test_long_to_wide_pivot(sample_long_data):
    pivoted = long_to_wide_pivot(
        sample_long_data,
        index="Store",
        columns="Category",
        values="Sales",
        aggfunc="mean",
    )
    assert "Store" in pivoted.columns
    assert "Home" in pivoted.columns
    assert "Tech" in pivoted.columns

    # S1 Tech mean: (100+120)/2 = 110.0
    s1_tech = pivoted.loc[pivoted["Store"] == "S1", "Tech"].values[0]
    assert s1_tech == 110.0


def test_convert_quarterly_sales_to_tidy(sample_quarterly_sales):
    tidy = convert_quarterly_sales_to_tidy(sample_quarterly_sales)
    assert len(tidy) == 8
    assert list(tidy.columns) == ["Store", "Year", "Sales", "Quarter"]
    assert set(tidy["Quarter"].unique()) == {"Q1", "Q2", "Q3", "Q4"}

    # Store_A Q1 sales should be 1000
    val = tidy.loc[
        (tidy["Store"] == "Store_A") & (tidy["Quarter"] == "Q1"), "Sales"
    ].values[0]
    assert val == 1000

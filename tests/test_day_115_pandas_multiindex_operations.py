"""Tests for Pandas MultiIndex Data Operations."""

import pandas as pd
import pytest
from learning.pandas.day_115_pandas_multiindex_operations import (
    create_hierarchical_sales_df,
    slice_with_index_slice,
    cross_section_select,
    aggregate_at_level,
    reshape_unstack_level,
    calculate_department_share,
)


@pytest.fixture
def sample_sales_df():
    return create_hierarchical_sales_df()


def test_create_hierarchical_sales_df(sample_sales_df):
    df = sample_sales_df
    assert isinstance(df.index, pd.MultiIndex)
    assert df.index.names == ["Region", "Store", "Department"]
    assert len(df) == 8
    assert "Revenue" in df.columns
    assert "Units_Sold" in df.columns
    assert df.index.is_monotonic_increasing


def test_slice_with_index_slice(sample_sales_df):
    sliced = slice_with_index_slice(sample_sales_df, regions="North", departments="Electronics")
    assert len(sliced) == 2
    for index_tuple in sliced.index:
        assert index_tuple[0] == "North"
        assert index_tuple[2] == "Electronics"


def test_cross_section_select(sample_sales_df):
    xs_df = cross_section_select(sample_sales_df, key="Clothing", level="Department")
    assert len(xs_df) == 4
    assert xs_df.index.names == ["Region", "Store"]
    assert xs_df.loc[("North", "Store_A"), "Revenue"] == 8000.0


def test_aggregate_at_level(sample_sales_df):
    aggregated = aggregate_at_level(sample_sales_df, level="Region", agg_func="sum")
    assert len(aggregated) == 2
    assert "North" in aggregated.index
    assert "South" in aggregated.index
    assert aggregated.loc["North", "Revenue"] == 44500.0
    assert aggregated.loc["South", "Revenue"] == 40500.0


def test_reshape_unstack_level(sample_sales_df):
    unstacked = reshape_unstack_level(sample_sales_df, level="Department")
    assert unstacked.index.names == ["Region", "Store"]
    assert ("Revenue", "Electronics") in unstacked.columns
    assert ("Revenue", "Clothing") in unstacked.columns
    assert unstacked.loc[("North", "Store_A"), ("Revenue", "Electronics")] == 12000.0


def test_calculate_department_share(sample_sales_df):
    result = calculate_department_share(sample_sales_df)
    assert "Revenue_Share" in result.columns
    elec_share = result.loc[("North", "Store_A", "Electronics"), "Revenue_Share"]
    cloth_share = result.loc[("North", "Store_A", "Clothing"), "Revenue_Share"]
    assert pytest.approx(elec_share, 0.0001) == 0.6
    assert pytest.approx(cloth_share, 0.0001) == 0.4
    assert pytest.approx(elec_share + cloth_share, 0.0001) == 1.0

"""Unit tests for Pandas Series & DataFrame setup pipeline."""

import pytest
import pandas as pd
import numpy as np
from learning.pandas.day_101_pandas_series_dataframe_setup import (
    create_time_indexed_series,
    DataFrameSetupPipeline,
    DataSchemaError,
)


@pytest.fixture
def sample_schema():
    return {
        "item_id": {"dtype": "int64", "required": True},
        "name": {"dtype": "object", "required": True},
        "price": {"dtype": "float64", "required": False, "default": 0.0},
        "category": {"dtype": "category", "required": False, "default": "Unassigned"},
        "timestamp": {"dtype": "datetime64[ns]", "required": False},
    }


def test_create_time_indexed_series():
    data = [10.5, 20.0, 30.2]
    series = create_time_indexed_series(data, start_date="2026-01-01", freq="D", name="metrics")
    assert isinstance(series, pd.Series)
    assert len(series) == 3
    assert series.name == "metrics"
    assert pd.Timestamp("2026-01-02") in series.index


def test_validate_and_build_success(sample_schema):
    pipeline = DataFrameSetupPipeline(sample_schema)
    records = [
        {"item_id": 1, "name": "Widget A", "price": 19.99, "category": "Tools", "timestamp": "2026-01-01"},
        {"item_id": 2, "name": "Widget B", "timestamp": "2026-01-02"},
    ]
    df = pipeline.validate_and_build(records, index_col="item_id")
    assert len(df) == 2
    assert df.index.name == "item_id"
    assert df.loc[2, "price"] == 0.0
    assert str(df["category"].dtype) == "category"
    assert pd.api.types.is_datetime64_any_dtype(df["timestamp"])


def test_validate_and_build_missing_required(sample_schema):
    pipeline = DataFrameSetupPipeline(sample_schema)
    records = [{"price": 10.0}]
    with pytest.raises(DataSchemaError, match="Missing required column: item_id"):
        pipeline.validate_and_build(records)


def test_validate_and_build_invalid_type_conversion(sample_schema):
    pipeline = DataFrameSetupPipeline(sample_schema)
    records = [{"item_id": "invalid_int", "name": "Test"}]
    with pytest.raises(DataSchemaError, match="Failed converting column 'item_id'"):
        pipeline.validate_and_build(records)


def test_align_and_attach_series(sample_schema):
    pipeline = DataFrameSetupPipeline(sample_schema)
    records = [
        {"item_id": 101, "name": "Alpha"},
        {"item_id": 102, "name": "Beta"},
    ]
    df = pipeline.validate_and_build(records, index_col="item_id")
    s = pd.Series([100, 200], index=[101, 103], name="stock")
    
    res_df = pipeline.align_and_attach_series(df, s, col_name="stock_level", how="left")
    assert "stock_level" in res_df.columns
    assert res_df.loc[101, "stock_level"] == 100.0
    assert np.isnan(res_df.loc[102, "stock_level"])


def test_summarize_dataframe(sample_schema):
    pipeline = DataFrameSetupPipeline(sample_schema)
    records = [{"item_id": 1, "name": "Item 1", "price": 5.0}]
    df = pipeline.validate_and_build(records)
    summary = DataFrameSetupPipeline.summarize_dataframe(df)
    assert summary["row_count"] == 1
    assert summary["column_count"] == 5
    assert summary["missing_counts"]["timestamp"] == 1
    assert "memory_usage_bytes" in summary

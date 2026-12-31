"""Tests for Pandas Memory & Query Optimization module."""

import pytest
import pandas as pd
import numpy as np
from learning.pandas.day_120_memory_query_optimization import MemoryOptimizer, QueryOptimizer


@pytest.fixture
def sample_dataframe():
    """Generates a sample DataFrame for memory optimization tests."""
    np.random.seed(42)
    n = 1000
    data = {
        "int_small": np.random.randint(0, 100, size=n),
        "int_negative": np.random.randint(-100, 100, size=n),
        "float_col": np.random.rand(n) * 100,
        "category_col": np.random.choice(["TypeA", "TypeB", "TypeC"], size=n),
        "unique_str_col": [f"ID_{i}" for i in range(n)]
    }
    return pd.DataFrame(data)


def test_get_memory_usage_mb(sample_dataframe):
    mem_mb = MemoryOptimizer.get_memory_usage_mb(sample_dataframe)
    assert isinstance(mem_mb, float)
    assert mem_mb > 0.0


def test_optimize_dtypes_memory_reduction(sample_dataframe):
    df_opt, stats = MemoryOptimizer.optimize_dtypes(sample_dataframe, category_threshold=0.5)

    assert stats["final_memory_mb"] < stats["initial_memory_mb"]
    assert stats["reduction_percent"] > 0.0
    assert df_opt["int_small"].dtype == np.uint8
    assert df_opt["category_col"].dtype.name == "category"
    assert df_opt["unique_str_col"].dtype == object or pd.api.types.is_string_dtype(df_opt["unique_str_col"].dtype)


def test_optimize_dtypes_exclude_cols(sample_dataframe):
    df_opt, _ = MemoryOptimizer.optimize_dtypes(
        sample_dataframe,
        category_threshold=0.5,
        exclude_cols=["int_small"]
    )
    assert df_opt["int_small"].dtype == sample_dataframe["int_small"].dtype


def test_fast_query(sample_dataframe):
    expr = "int_small > 50 and category_col == 'TypeA'"
    filtered_df = QueryOptimizer.fast_query(sample_dataframe, expr, engine="python")
    expected_count = ((sample_dataframe["int_small"] > 50) & (sample_dataframe["category_col"] == "TypeA")).sum()
    assert len(filtered_df) == expected_count


def test_fast_eval_column(sample_dataframe):
    expr = "int_small * float_col + int_negative"
    df_result = QueryOptimizer.fast_eval_column(sample_dataframe, "calculated_val", expr)

    expected = sample_dataframe["int_small"] * sample_dataframe["float_col"] + sample_dataframe["int_negative"]
    np.testing.assert_allclose(df_result["calculated_val"].values, expected.values)

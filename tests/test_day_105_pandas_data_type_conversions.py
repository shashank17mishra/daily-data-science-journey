"""Unit tests for Day 105: Pandas Data Type Conversions."""

import numpy as np
import pandas as pd
import pytest

from learning.pandas.day_105_pandas_data_type_conversions import (
    clean_and_convert_numeric,
    convert_to_category,
    convert_to_datetime,
    optimize_dataframe_memory,
)


def test_clean_and_convert_numeric():
    s = pd.Series(["$1,234.50 ", " $50.00", "invalid", "$999.99"])
    res = clean_and_convert_numeric(s, downcast="float")

    assert pd.api.types.is_float_dtype(res)
    assert res[0] == 1234.50
    assert res[1] == 50.00
    assert pd.isna(res[2])
    assert res[3] == 999.99

    s_int = pd.Series(["10", "20", "30"])
    res_int = clean_and_convert_numeric(s_int, downcast="integer")
    assert pd.api.types.is_integer_dtype(res_int)
    assert res_int[0] == 10


def test_convert_to_datetime():
    s = pd.Series(["2023-01-01", "2023-06-15", "invalid_date"])
    res = convert_to_datetime(s, date_format="%Y-%m-%d", errors="coerce")

    assert pd.api.types.is_datetime64_any_dtype(res)
    assert res[0] == pd.Timestamp("2023-01-01")
    assert pd.isna(res[2])


def test_convert_to_category_list():
    df = pd.DataFrame({"city": ["NY", "LA", "NY"], "age": [30, 25, 40]})
    res = convert_to_category(df, categories=["city"])

    assert isinstance(res["city"].dtype, pd.CategoricalDtype)
    assert res["age"].dtype != "category"


def test_convert_to_category_dict():
    df = pd.DataFrame({"rating": ["low", "high", "medium"]})
    categories_dict = {"rating": ["low", "medium", "high"]}
    res = convert_to_category(df, categories=categories_dict)

    assert isinstance(res["rating"].dtype, pd.CategoricalDtype)
    assert res["rating"].dtype.ordered
    assert list(res["rating"].dtype.categories) == ["low", "medium", "high"]
    assert res["rating"].iloc[0] < res["rating"].iloc[2]


def test_optimize_memory():
    df = pd.DataFrame(
        {
            "int_col": np.array([1, 2, 3, 4, 5] * 100, dtype=np.int64),
            "float_col": np.array([1.0, 2.0, 3.0, 4.0, 5.0] * 100, dtype=np.float64),
            "str_col": ["low_cardinality_a", "low_cardinality_b"] * 250,
            "high_card_str": [f"val_{i}" for i in range(500)],
        }
    )

    opt_df = optimize_dataframe_memory(df, categorical_threshold=0.5)

    assert opt_df["int_col"].dtype in [np.int8, np.int16, np.int32]
    assert opt_df["float_col"].dtype == np.float32
    assert isinstance(opt_df["str_col"].dtype, pd.CategoricalDtype)
    assert not isinstance(opt_df["high_card_str"].dtype, pd.CategoricalDtype)
    assert opt_df.memory_usage(deep=True).sum() < df.memory_usage(deep=True).sum()

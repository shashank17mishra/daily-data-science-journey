import pytest
import pandas as pd
from learning.pandas.day_103_indexing_and_filtering import (
    create_sample_dataframe,
    filter_by_position,
    filter_by_label,
    apply_conditional_filter,
    update_salaries
)


def test_create_sample_dataframe():
    df = create_sample_dataframe()
    assert isinstance(df, pd.DataFrame)
    assert df.index.name == "employee_id"
    assert len(df) == 6
    assert "salary" in df.columns


def test_filter_by_position():
    df = create_sample_dataframe()
    # iloc slicing: rows 0 to 2, cols 0 to 3
    subset = filter_by_position(df, 0, 2, 0, 3)
    assert isinstance(subset, pd.DataFrame)
    assert len(subset) == 2
    assert len(subset.columns) == 3
    assert subset.iloc[0, 0] == "Alice"


def test_filter_by_label():
    df = create_sample_dataframe()
    # loc selection: rows [101, 103], cols ["name", "salary"]
    subset = filter_by_label(df, [101, 103], ["name", "salary"])
    assert isinstance(subset, pd.DataFrame)
    assert len(subset) == 2
    assert list(subset.columns) == ["name", "salary"]
    assert subset.loc[101, "name"] == "Alice"
    assert subset.loc[103, "salary"] == 120000


def test_apply_conditional_filter():
    df = create_sample_dataframe()
    filtered = apply_conditional_filter(df, "Engineering", 100000)
    assert len(filtered) == 1
    assert filtered.index[0] == 103
    assert filtered.loc[103, "name"] == "Charlie"


def test_update_salaries():
    df = create_sample_dataframe()
    updated_df = update_salaries(df, "HR", 0.10)
    # Alice (101) original salary 60000 -> 66000
    # Ethan (105) original salary 62000 -> 68200
    assert updated_df.loc[101, "salary"] == 66000.0
    assert updated_df.loc[105, "salary"] == 68200.0
    # Bob (Engineering) should remain unchanged
    assert updated_df.loc[102, "salary"] == 95000

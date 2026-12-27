"""Unit tests for Pandas Categorical Data Encoding utilities."""

import numpy as np
import pandas as pd
import pytest
from learning.pandas.day_116_pandas_categorical_data_encoding import CategoricalEncoder


@pytest.fixture
def sample_df() -> pd.DataFrame:
    return pd.DataFrame({
        "color": ["red", "blue", "green", "red", "blue", "red"],
        "size": ["S", "M", "L", "XL", "M", "S"],
        "target": [10.0, 20.0, 30.0, 15.0, 25.0, 12.0]
    })


def test_optimize_categorical_dtypes(sample_df):
    df_opt = CategoricalEncoder.optimize_categorical_dtypes(
        sample_df,
        cols=["color", "size"],
        ordered_categories={"size": ["S", "M", "L", "XL"]}
    )
    assert isinstance(df_opt["color"].dtype, pd.CategoricalDtype)
    assert not df_opt["color"].dtype.ordered
    assert isinstance(df_opt["size"].dtype, pd.CategoricalDtype)
    assert df_opt["size"].dtype.ordered
    assert list(df_opt["size"].dtype.categories) == ["S", "M", "L", "XL"]


def test_frequency_encode(sample_df):
    df_freq = CategoricalEncoder.frequency_encode(
        sample_df, cols=["color"], normalize=False
    )
    assert "color_freq" in df_freq.columns
    assert df_freq.loc[df_freq["color"] == "red", "color_freq"].iloc[0] == 3.0

    df_freq_norm = CategoricalEncoder.frequency_encode(
        sample_df, cols=["color"], normalize=True
    )
    assert df_freq_norm.loc[df_freq_norm["color"] == "red", "color_freq"].iloc[0] == 0.5


def test_target_encode(sample_df):
    encoder = CategoricalEncoder()
    smoothing = 2.0
    encoder.fit_target_encode(sample_df, cols=["color"], target_col="target", smoothing=smoothing)
    
    transformed = encoder.transform_target_encode(sample_df, cols=["color"])
    assert "color_target_enc" in transformed.columns
    
    # Manual calculation verification for 'red':
    # red values: [10, 15, 12], count=3, mean=37/3
    # global mean = 112/6
    # smoothed = (3 * (37/3) + 2 * (112/6)) / (3 + 2)
    expected_red = (37.0 + 2.0 * (112.0 / 6.0)) / 5.0
    actual_red = transformed.loc[transformed["color"] == "red", "color_target_enc"].iloc[0]
    assert np.isclose(actual_red, expected_red)

    # Unseen category verification
    unseen_df = pd.DataFrame({"color": ["purple"]})
    transformed_unseen = encoder.transform_target_encode(unseen_df, cols=["color"])
    assert np.isclose(transformed_unseen["color_target_enc"].iloc[0], 112.0 / 6.0)


def test_target_encode_unfitted_raises():
    encoder = CategoricalEncoder()
    df = pd.DataFrame({"color": ["red"]})
    with pytest.raises(ValueError, match="has not been fitted"):
        encoder.transform_target_encode(df, cols=["color"])


def test_ordinal_encode(sample_df):
    ordering = {"size": ["S", "M", "L", "XL"]}
    df_ord = CategoricalEncoder.ordinal_encode(sample_df, ordering_map=ordering)
    assert "size_ordinal" in df_ord.columns
    assert df_ord.loc[df_ord["size"] == "S", "size_ordinal"].iloc[0] == 0
    assert df_ord.loc[df_ord["size"] == "XL", "size_ordinal"].iloc[0] == 3

    test_unknown = pd.DataFrame({"size": ["XXL"]})
    df_unknown = CategoricalEncoder.ordinal_encode(test_unknown, ordering_map=ordering, unknown_value=-1)
    assert df_unknown["size_ordinal"].iloc[0] == -1

    with pytest.raises(ValueError, match="Unknown categories"):
        CategoricalEncoder.ordinal_encode(test_unknown, ordering_map=ordering, handle_unknown="error")


def test_one_hot_encode(sample_df):
    df_ohe = CategoricalEncoder.one_hot_encode(sample_df, cols=["color"], drop_first=True)
    assert "color" not in df_ohe.columns
    assert "color_green" in df_ohe.columns
    assert "color_red" in df_ohe.columns
    assert "color_blue" not in df_ohe.columns  # Dropped first level

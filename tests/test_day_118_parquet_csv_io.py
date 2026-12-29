import os
import pytest
import pandas as pd
from learning.pandas.day_118_parquet_csv_io import DataManager

@pytest.fixture
def sample_df():
    return pd.DataFrame({
        'id': [1, 2, 3],
        'name': ['Alice', 'Bob', 'Charlie'],
        'score': [85.5, 90.0, 95.5],
        'active': [True, False, True]
    })

def test_generate_sample_data(sample_df):
    assert not sample_df.empty
    assert len(sample_df) == 3
    assert list(sample_df.columns) == ['id', 'name', 'score', 'active']

def test_csv_roundtrip(sample_df, tmp_path):
    csv_file = tmp_path / "test.csv"
    DataManager.save_to_csv(sample_df, str(csv_file))
    assert csv_file.exists()
    
    loaded_df = DataManager.load_from_csv(str(csv_file))
    pd.testing.assert_frame_equal(sample_df, loaded_df)

def test_parquet_roundtrip(sample_df, tmp_path):
    parquet_file = tmp_path / "test.parquet"
    if not DataManager.is_parquet_supported():
        with pytest.raises(ImportError):
            DataManager.save_to_parquet(sample_df, str(parquet_file))
        return

    DataManager.save_to_parquet(sample_df, str(parquet_file))
    assert parquet_file.exists()
    
    loaded_df = DataManager.load_from_parquet(str(parquet_file))
    pd.testing.assert_frame_equal(sample_df, loaded_df)

def test_file_not_found():
    with pytest.raises(FileNotFoundError):
        DataManager.load_from_csv("non_existent_file_12345.csv")
    
    if DataManager.is_parquet_supported():
        with pytest.raises(FileNotFoundError):
            DataManager.load_from_parquet("non_existent_file_12345.parquet")

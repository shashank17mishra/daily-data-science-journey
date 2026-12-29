import pandas as pd
import os
from typing import Optional

class DataManager:
    """
    DataManager class handles efficient loading and saving of tabular data
    using CSV and Parquet formats with dependency checks.
    """
    
    @staticmethod
    def is_parquet_supported() -> bool:
        """Check if pyarrow or fastparquet is available for parquet operations."""
        try:
            pd.DataFrame({'a': [1]}).to_parquet(None)
        except Exception as e:
            err_msg = str(e).lower()
            if "unable to find a usable engine" in err_msg or "pyarrow" in err_msg or "fastparquet" in err_msg:
                return False
        return True

    @staticmethod
    def save_to_csv(df: pd.DataFrame, path: str, index: bool = False) -> None:
        """Save a DataFrame to a CSV file."""
        df.to_csv(path, index=index)

    @staticmethod
    def load_from_csv(path: str) -> pd.DataFrame:
        """Load a DataFrame from a CSV file."""
        if not os.path.exists(path):
            raise FileNotFoundError(f"CSV file not found at {path}")
        return pd.read_csv(path)

    @staticmethod
    def save_to_parquet(df: pd.DataFrame, path: str, compression: str = 'snappy') -> None:
        """Save a DataFrame to a Parquet file with specified compression."""
        try:
            df.to_parquet(path, compression=compression, index=False)
        except ImportError as e:
            raise ImportError("Parquet engine (pyarrow or fastparquet) is not installed.") from e

    @staticmethod
    def load_from_parquet(path: str) -> pd.DataFrame:
        """Load a DataFrame from a Parquet file."""
        if not os.path.exists(path):
            raise FileNotFoundError(f"Parquet file not found at {path}")
        try:
            return pd.read_parquet(path)
        except ImportError as e:
            raise ImportError("Parquet engine (pyarrow or fastparquet) is not installed.") from e

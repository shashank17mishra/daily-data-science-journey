import pandas as pd
import numpy as np


def create_sample_dataframe() -> pd.DataFrame:
    """Create a sample DataFrame for demonstration and testing."""
    data = {
        "employee_id": [101, 102, 103, 104, 105, 106],
        "name": ["Alice", "Bob", "Charlie", "Diana", "Ethan", "Fiona"],
        "department": ["HR", "Engineering", "Engineering", "Marketing", "HR", "Finance"],
        "salary": [60000, 95000, 120000, 75000, 62000, 110000],
        "years_of_experience": [3, 5, 8, 4, 2, 10],
        "performance_score": [4.2, 3.8, 4.9, 3.5, 4.0, 4.8]
    }
    df = pd.DataFrame(data)
    df.set_index("employee_id", inplace=True)
    return df


def filter_by_position(df: pd.DataFrame, start_row: int, end_row: int, start_col: int, end_col: int) -> pd.DataFrame:
    """Extract a subset of the DataFrame using integer-location based indexing (iloc)."""
    return df.iloc[start_row:end_row, start_col:end_col]


def filter_by_label(df: pd.DataFrame, rows: list, cols: list) -> pd.DataFrame:
    """Extract a subset of the DataFrame using label-based indexing (loc)."""
    return df.loc[rows, cols]


def apply_conditional_filter(df: pd.DataFrame, department: str, min_salary: float) -> pd.DataFrame:
    """Filter rows based on multiple conditions using boolean indexing."""
    condition = (df["department"] == department) & (df["salary"] >= min_salary)
    return df.loc[condition]


def update_salaries(df: pd.DataFrame, department: str, raise_percentage: float) -> pd.DataFrame:
    """Update specific values in place or via loc using boolean conditions."""
    df_copy = df.copy()
    condition = df_copy["department"] == department
    df_copy.loc[condition, "salary"] = df_copy.loc[condition, "salary"] * (1 + raise_percentage)
    return df_copy

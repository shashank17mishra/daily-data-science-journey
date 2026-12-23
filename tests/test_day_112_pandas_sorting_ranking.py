import numpy as np
import pandas as pd
import pytest

from learning.pandas.day_112_pandas_sorting_ranking import (
    compute_percentile_ranks,
    compute_ranks,
    get_top_k_per_group,
    sort_multi_column,
)


@pytest.fixture
def sample_sales_data() -> pd.DataFrame:
    return pd.DataFrame(
        {
            "department": [
                "Electronics",
                "Electronics",
                "Electronics",
                "Electronics",
                "Clothing",
                "Clothing",
                "Clothing",
                "Clothing",
            ],
            "employee": [
                "Alice",
                "Bob",
                "Charlie",
                "David",
                "Eve",
                "Frank",
                "Grace",
                "Heidi",
            ],
            "sales": [1000, 1600, 1500, 800, 1200, 900, 1400, 1100],
            "tenure_years": [3, 5, 2, 1, 4, 2, 6, 3],
        }
    )


def test_sort_multi_column(sample_sales_data: pd.DataFrame) -> None:
    sorted_df = sort_multi_column(
        sample_sales_data,
        by=["department", "sales"],
        ascending=[True, False],
        ignore_index=True,
    )

    assert len(sorted_df) == len(sample_sales_data)
    assert sorted_df.iloc[0]["department"] == "Clothing"
    assert sorted_df.iloc[0]["sales"] == 1400
    assert sorted_df.iloc[0]["employee"] == "Grace"
    assert sorted_df.iloc[1]["sales"] == 1200


def test_compute_ranks(sample_sales_data: pd.DataFrame) -> None:
    ranked_df = compute_ranks(
        sample_sales_data,
        value_col="sales",
        rank_col_name="sales_rank",
        method="min",
        ascending=False,
    )

    bob_rank = ranked_df.loc[
        ranked_df["employee"] == "Bob", "sales_rank"
    ].values[0]
    charlie_rank = ranked_df.loc[
        ranked_df["employee"] == "Charlie", "sales_rank"
    ].values[0]
    david_rank = ranked_df.loc[
        ranked_df["employee"] == "David", "sales_rank"
    ].values[0]

    assert bob_rank == 1.0
    assert charlie_rank == 2.0
    assert david_rank == 8.0


def test_compute_ranks_grouped(sample_sales_data: pd.DataFrame) -> None:
    ranked_df = compute_ranks(
        sample_sales_data,
        value_col="sales",
        rank_col_name="dept_rank",
        group_col="department",
        method="dense",
        ascending=False,
    )

    electronics_df = ranked_df[ranked_df["department"] == "Electronics"]
    alice_rank = electronics_df.loc[
        electronics_df["employee"] == "Alice", "dept_rank"
    ].values[0]
    david_rank = electronics_df.loc[
        electronics_df["employee"] == "David", "dept_rank"
    ].values[0]

    assert alice_rank == 3.0
    assert david_rank == 4.0


def test_compute_percentile_ranks(sample_sales_data: pd.DataFrame) -> None:
    pct_df = compute_percentile_ranks(
        sample_sales_data,
        value_col="sales",
        pct_col_name="sales_pct",
        ascending=True,
    )

    max_pct = pct_df.loc[pct_df["sales"] == 1600, "sales_pct"].iloc[0]
    min_pct = pct_df.loc[pct_df["sales"] == 800, "sales_pct"].iloc[0]

    assert np.isclose(max_pct, 1.0)
    assert np.isclose(min_pct, 1.0 / 8.0)


def test_get_top_k_per_group(sample_sales_data: pd.DataFrame) -> None:
    top_2_df = get_top_k_per_group(
        sample_sales_data,
        group_col="department",
        value_col="sales",
        k=2,
        ascending=False,
    )

    assert len(top_2_df) == 4
    clothing_sales = top_2_df[top_2_df["department"] == "Clothing"][
        "sales"
    ].tolist()
    assert clothing_sales == [1400, 1200]

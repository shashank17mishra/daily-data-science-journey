import numpy as np
import pandas as pd
import pytest

from learning.pandas.day_119_pandas_method_chaining_pipelines import (
    clean_data,
    enrich_sales_data,
    process_sales_pipeline,
    summarize_by_customer,
)


@pytest.fixture
def sample_raw_sales():
    return pd.DataFrame(
        {
            " Order ID ": [1, 2, 3, 3, 4, 5, 6],
            "Customer ID": ["C101", "C101", "C102", "C102", "C103", None, "C104"],
            "Order Date": [
                "2023-01-15",
                "2023-01-20",
                "2023-02-01",
                "2023-02-01",
                "2023-02-10",
                "2023-02-12",
                "2023-03-01",
            ],
            "Quantity": [2, 1, 4, 4, -1, 3, 10],
            "Unit Price": [10.0, 50.0, 15.0, 15.0, 20.0, 10.0, 5.0],
        }
    )


def test_clean_data(sample_raw_sales):
    cleaned = clean_data(sample_raw_sales)
    assert len(cleaned) == 4
    assert set(cleaned.columns) == {
        "order_id",
        "customer_id",
        "order_date",
        "quantity",
        "unit_price",
    }
    assert 4 not in cleaned["order_id"].values
    assert 5 not in cleaned["order_id"].values
    assert pd.api.types.is_datetime64_any_dtype(cleaned["order_date"])


def test_enrich_sales_data(sample_raw_sales):
    cleaned = clean_data(sample_raw_sales)
    enriched = enrich_sales_data(cleaned, tax_rate=0.10)
    assert "subtotal" in enriched.columns
    assert "tax" in enriched.columns
    assert "grand_total" in enriched.columns
    assert "order_month" in enriched.columns

    row_1 = enriched[enriched["order_id"] == 1].iloc[0]
    assert np.isclose(row_1["subtotal"], 20.0)
    assert np.isclose(row_1["tax"], 2.0)
    assert np.isclose(row_1["grand_total"], 22.0)
    assert row_1["order_month"] == "2023-01"


def test_summarize_by_customer(sample_raw_sales):
    cleaned = clean_data(sample_raw_sales)
    enriched = enrich_sales_data(cleaned, tax_rate=0.10)
    summary = summarize_by_customer(enriched, min_orders=1, min_spend=0.0)

    assert len(summary) == 3
    c101 = summary[summary["customer_id"] == "C101"].iloc[0]
    assert c101["order_count"] == 2
    assert np.isclose(c101["total_spend"], 77.0)
    assert np.isclose(c101["avg_order_value"], 38.5)


def test_summarize_by_customer_thresholds(sample_raw_sales):
    cleaned = clean_data(sample_raw_sales)
    enriched = enrich_sales_data(cleaned, tax_rate=0.10)

    summary_min_orders = summarize_by_customer(enriched, min_orders=2, min_spend=0.0)
    assert len(summary_min_orders) == 1
    assert summary_min_orders.iloc[0]["customer_id"] == "C101"

    summary_min_spend = summarize_by_customer(enriched, min_orders=1, min_spend=70.0)
    assert len(summary_min_spend) == 1
    assert summary_min_spend.iloc[0]["customer_id"] == "C101"


def test_process_sales_pipeline(sample_raw_sales):
    result = process_sales_pipeline(
        sample_raw_sales, tax_rate=0.10, min_spend=60.0, min_orders=1
    )
    assert isinstance(result, pd.DataFrame)
    assert len(result) == 2
    assert list(result["customer_id"]) == ["C101", "C102"]


def test_empty_dataframe_pipeline():
    empty_df = pd.DataFrame(
        columns=[
            " Order ID ",
            "Customer ID",
            "Order Date",
            "Quantity",
            "Unit Price",
        ]
    )
    result = process_sales_pipeline(empty_df)
    assert result.empty
    assert list(result.columns) == [
        "customer_id",
        "order_count",
        "total_spend",
        "avg_order_value",
    ]

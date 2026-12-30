import pandas as pd


def clean_data(df: pd.DataFrame) -> pd.DataFrame:
    """Clean raw sales dataframe.

    Operations:
    1. Standardize column names (lowercase, stripped, spaces to underscores).
    2. Drop duplicate rows based on 'order_id'.
    3. Drop rows with missing crucial fields.
    4. Convert 'order_date' to datetime.
    5. Filter out non-positive quantities and unit prices.
    """
    return (
        df.copy()
        .rename(columns=lambda col: str(col).strip().lower().replace(" ", "_"))
        .drop_duplicates(subset=["order_id"])
        .dropna(subset=["customer_id", "order_date", "quantity", "unit_price"])
        .assign(order_date=lambda d: pd.to_datetime(d["order_date"]))
        .loc[lambda d: (d["quantity"] > 0) & (d["unit_price"] > 0)]
    )


def enrich_sales_data(df: pd.DataFrame, tax_rate: float = 0.08) -> pd.DataFrame:
    """Enrich sales data with derived monetary metrics and time attributes.

    Calculates subtotal, tax amount, grand total, and order month string.
    """
    return df.assign(
        subtotal=lambda d: d["quantity"] * d["unit_price"],
        tax=lambda d: d["quantity"] * d["unit_price"] * tax_rate,
        grand_total=lambda d: d["quantity"] * d["unit_price"] * (1.0 + tax_rate),
        order_month=lambda d: d["order_date"].dt.to_period("M").astype(str),
    )


def summarize_by_customer(
    df: pd.DataFrame, min_orders: int = 1, min_spend: float = 0.0
) -> pd.DataFrame:
    """Aggregate enriched sales data by customer ID and apply filtering thresholds.

    Computes total order count, total spend, and average order value per customer.
    Filters results by min_orders and min_spend thresholds.
    """
    if df.empty:
        return pd.DataFrame(
            columns=["customer_id", "order_count", "total_spend", "avg_order_value"]
        )

    return (
        df.groupby("customer_id", as_index=False)
        .agg(
            order_count=("order_id", "nunique"),
            total_spend=("grand_total", "sum"),
            avg_order_value=("grand_total", "mean"),
        )
        .loc[lambda d: (d["order_count"] >= min_orders) & (d["total_spend"] >= min_spend)]
        .sort_values(by="total_spend", ascending=False)
        .reset_index(drop=True)
    )


def process_sales_pipeline(
    df: pd.DataFrame,
    tax_rate: float = 0.08,
    min_spend: float = 0.0,
    min_orders: int = 1,
) -> pd.DataFrame:
    """Execute complete end-to-end data processing pipeline using method chaining.

    Chains data cleaning, enrichment, and customer summarization steps.
    """
    return (
        df.pipe(clean_data)
        .pipe(enrich_sales_data, tax_rate=tax_rate)
        .pipe(summarize_by_customer, min_orders=min_orders, min_spend=min_spend)
    )

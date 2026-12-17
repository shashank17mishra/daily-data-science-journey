import pandas as pd
import numpy as np


class SalesAggregator:
    """Utility class for performing complex pandas GroupBy and multi-aggregations on sales data."""

    @staticmethod
    def aggregate_sales_by_region_and_category(df: pd.DataFrame) -> pd.DataFrame:
        """
        Groups sales data by region and category using named aggregation.

        Required columns in df: 'region', 'category', 'revenue', 'units_sold', 'order_id', 'customer_id'

        Returns:
            DataFrame with named aggregated columns:
            - total_revenue: sum of revenue
            - avg_revenue: mean of revenue
            - total_units: sum of units_sold
            - order_count: count of order_id
            - unique_customers: unique count of customer_id
        """
        required_cols = {'region', 'category', 'revenue', 'units_sold', 'order_id', 'customer_id'}
        if not required_cols.issubset(df.columns):
            missing = required_cols - set(df.columns)
            raise ValueError(f"Input DataFrame is missing required columns: {missing}")

        aggregated = df.groupby(['region', 'category'], as_index=False).agg(
            total_revenue=('revenue', 'sum'),
            avg_revenue=('revenue', 'mean'),
            total_units=('units_sold', 'sum'),
            order_count=('order_id', 'count'),
            unique_customers=('customer_id', 'nunique')
        )
        return aggregated

    @staticmethod
    def calculate_regional_shares(df: pd.DataFrame) -> pd.DataFrame:
        """
        Calculates each row's revenue share within its aggregate region using transform().

        Returns a DataFrame with an added column 'revenue_share_in_region'.
        """
        if 'region' not in df.columns or 'revenue' not in df.columns:
            raise ValueError("Input DataFrame must contain 'region' and 'revenue' columns.")

        res = df.copy()
        regional_total = res.groupby('region')['revenue'].transform('sum')
        res['revenue_share_in_region'] = res['revenue'] / regional_total
        return res

    @staticmethod
    def custom_multi_agg(df: pd.DataFrame) -> pd.DataFrame:
        """
        Performs multi-column aggregation producing MultiIndex columns, then flattens them.

        Aggregates:
        - revenue: ['sum', 'mean', 'std']
        - units_sold: ['sum', 'max']

        Returns:
            DataFrame with flattened column names like 'revenue_sum', 'units_sold_max'.
        """
        grouped = df.groupby(['region', 'category']).agg({
            'revenue': ['sum', 'mean', 'std'],
            'units_sold': ['sum', 'max']
        })

        grouped.columns = [f"{col}_{func}" for col, func in grouped.columns]
        grouped = grouped.reset_index()
        grouped['revenue_std'] = grouped['revenue_std'].fillna(0.0)
        return grouped

    @staticmethod
    def filter_high_volume_regions(df: pd.DataFrame, min_total_revenue: float) -> pd.DataFrame:
        """
        Filters the dataset to retain only rows belonging to regions whose total aggregate revenue exceeds min_total_revenue.
        """
        if 'region' not in df.columns or 'revenue' not in df.columns:
            raise ValueError("Input DataFrame must contain 'region' and 'revenue' columns.")

        filtered = df.groupby('region').filter(lambda g: g['revenue'].sum() > min_total_revenue)
        return filtered.reset_index(drop=True)

import pytest
import pandas as pd
from learning.pandas.day_106_groupby_multi_agg import SalesAggregator


@pytest.fixture
def sample_sales_data():
    return pd.DataFrame({
        'order_id': [101, 102, 103, 104, 105, 106],
        'region': ['North', 'North', 'South', 'South', 'North', 'South'],
        'category': ['Electronics', 'Electronics', 'Furniture', 'Electronics', 'Furniture', 'Furniture'],
        'customer_id': ['C1', 'C2', 'C3', 'C1', 'C1', 'C4'],
        'revenue': [200.0, 300.0, 150.0, 400.0, 100.0, 250.0],
        'units_sold': [2, 3, 1, 4, 1, 2]
    })


def test_aggregate_sales_by_region_and_category(sample_sales_data):
    res = SalesAggregator.aggregate_sales_by_region_and_category(sample_sales_data)
    assert len(res) == 4

    north_elec = res[(res['region'] == 'North') & (res['category'] == 'Electronics')].iloc[0]
    assert north_elec['total_revenue'] == 500.0
    assert north_elec['avg_revenue'] == 250.0
    assert north_elec['total_units'] == 5
    assert north_elec['order_count'] == 2
    assert north_elec['unique_customers'] == 2


def test_aggregate_missing_columns():
    df_invalid = pd.DataFrame({'region': ['North'], 'revenue': [100.0]})
    with pytest.raises(ValueError, match="missing required columns"):
        SalesAggregator.aggregate_sales_by_region_and_category(df_invalid)


def test_calculate_regional_shares(sample_sales_data):
    res = SalesAggregator.calculate_regional_shares(sample_sales_data)
    assert 'revenue_share_in_region' in res.columns

    first_row_share = res.loc[0, 'revenue_share_in_region']
    assert first_row_share == pytest.approx(200.0 / 600.0)

    regional_sums = res.groupby('region')['revenue_share_in_region'].sum()
    for total in regional_sums:
        assert pytest.approx(total) == 1.0


def test_custom_multi_agg(sample_sales_data):
    res = SalesAggregator.custom_multi_agg(sample_sales_data)
    expected_cols = {'region', 'category', 'revenue_sum', 'revenue_mean', 'revenue_std', 'units_sold_sum', 'units_sold_max'}
    assert expected_cols.issubset(set(res.columns))
    assert not isinstance(res.columns, pd.MultiIndex)


def test_filter_high_volume_regions(sample_sales_data):
    filtered = SalesAggregator.filter_high_volume_regions(sample_sales_data, min_total_revenue=700.0)
    assert set(filtered['region'].unique()) == {'South'}
    assert len(filtered) == 3

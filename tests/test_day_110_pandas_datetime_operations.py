import pandas as pd
import pytest
from learning.pandas.day_110_pandas_datetime_operations import DatetimeProcessor


@pytest.fixture
def sample_datetime_df():
    data = {
        "event_id": [101, 102, 103, 104],
        "created_at": [
            "2023-01-01 08:00:00",
            "2023-01-07 15:30:00",
            "2023-06-15 12:00:00",
            "2023-12-31 23:59:59",
        ],
        "completed_at": [
            "2023-01-01 10:30:00",
            "2023-01-08 15:30:00",
            "2023-06-15 18:00:00",
            "2024-01-01 05:59:59",
        ],
        "val": [10, 20, 30, 40],
    }
    return pd.DataFrame(data)


def test_extract_features(sample_datetime_df):
    result = DatetimeProcessor.extract_features(sample_datetime_df, "created_at")

    assert "created_at_year" in result.columns
    assert "created_at_month" in result.columns
    assert "created_at_day" in result.columns
    assert "created_at_hour" in result.columns
    assert "created_at_dayofweek" in result.columns
    assert "created_at_day_name" in result.columns
    assert "created_at_is_weekend" in result.columns
    assert "created_at_quarter" in result.columns

    assert result["created_at_year"].tolist() == [2023, 2023, 2023, 2023]
    assert result["created_at_month"].tolist() == [1, 1, 6, 12]
    assert result["created_at_day"].tolist() == [1, 7, 15, 31]
    assert result["created_at_hour"].tolist() == [8, 15, 12, 23]
    assert result["created_at_is_weekend"].tolist() == [True, True, False, True]
    assert result["created_at_quarter"].tolist() == [1, 1, 2, 4]


def test_filter_by_date_range(sample_datetime_df):
    filtered = DatetimeProcessor.filter_by_date_range(
        sample_datetime_df,
        timestamp_col="created_at",
        start_date="2023-01-01",
        end_date="2023-01-31",
    )
    assert len(filtered) == 2
    assert filtered["event_id"].tolist() == [101, 102]


def test_calculate_elapsed_time(sample_datetime_df):
    hours = DatetimeProcessor.calculate_elapsed_time(
        sample_datetime_df, start_col="created_at", end_col="completed_at", unit="hours"
    )
    assert hours.iloc[0] == pytest.approx(2.5)
    assert hours.iloc[1] == pytest.approx(24.0)
    assert hours.iloc[2] == pytest.approx(6.0)

    minutes = DatetimeProcessor.calculate_elapsed_time(
        sample_datetime_df, start_col="created_at", end_col="completed_at", unit="minutes"
    )
    assert minutes.iloc[0] == pytest.approx(150.0)

    with pytest.raises(ValueError, match="Unsupported unit"):
        DatetimeProcessor.calculate_elapsed_time(
            sample_datetime_df, start_col="created_at", end_col="completed_at", unit="weeks"
        )


def test_resample_and_aggregate():
    df = pd.DataFrame(
        {
            "timestamp": pd.date_range("2023-01-01", periods=10, freq="D"),
            "amount": [10, 20, 30, 40, 50, 60, 70, 80, 90, 100],
        }
    )

    resampled = DatetimeProcessor.resample_and_aggregate(
        df, timestamp_col="timestamp", freq="5D", agg_dict={"amount": "sum"}
    )

    assert len(resampled) == 2
    assert resampled["amount"].tolist() == [150, 400]

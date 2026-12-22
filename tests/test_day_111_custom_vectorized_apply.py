import numpy as np
import pandas as pd
import pytest
from learning.pandas.day_111_custom_vectorized_apply import (
    classify_customer_segment,
    compute_weighted_composite_score,
    haversine_distance,
)


def test_haversine_distance_same_point():
    lats = pd.Series([40.7128, 51.5074])
    lons = pd.Series([-74.0060, -0.1278])

    dist = haversine_distance(lats, lons, lats, lons)
    np.testing.assert_allclose(dist.values, [0.0, 0.0], atol=1e-5)


def test_haversine_distance_known_distance():
    nyc_lat, nyc_lon = 40.7128, -74.0060
    lon_lat, lon_lon = 51.5074, -0.1278

    lat1 = pd.Series([nyc_lat])
    lon1 = pd.Series([nyc_lon])
    lat2 = pd.Series([lon_lat])
    lon2 = pd.Series([lon_lon])

    dist = haversine_distance(lat1, lon1, lat2, lon2)
    assert pytest.approx(dist.iloc[0], rel=1e-2) == 5570.0


def test_classify_customer_segment():
    df = pd.DataFrame(
        {
            "recency": [15, 45, 100, 200, 50],
            "frequency": [12, 6, 4, 1, 2],
            "monetary": [1500.0, 600.0, 200.0, 50.0, 100.0],
        }
    )

    segments = classify_customer_segment(
        df["recency"], df["frequency"], df["monetary"]
    )

    expected = [
        "High-Value VIP",
        "Loyal Customer",
        "At-Risk",
        "Lost Customer",
        "Standard",
    ]
    assert list(segments) == expected


def test_compute_weighted_composite_score_normalized():
    df = pd.DataFrame(
        {
            "quality": [10.0, 8.0, 6.0],
            "speed": [5.0, 10.0, 2.0],
            "cost": [2.0, 4.0, 8.0],
        }
    )
    weights = {"quality": 0.5, "speed": 0.3, "cost": 0.2}

    scores = compute_weighted_composite_score(df, weights, normalize=True)

    expected = [6.9, 7.8, 5.2]
    np.testing.assert_allclose(scores.values, expected, rtol=1e-5)


def test_compute_weighted_composite_score_missing_column():
    df = pd.DataFrame({"a": [1, 2]})
    weights = {"a": 1.0, "b": 2.0}
    with pytest.raises(ValueError, match="Columns not found"):
        compute_weighted_composite_score(df, weights)


def test_compute_weighted_composite_score_zero_sum_weights():
    df = pd.DataFrame({"a": [1, 2]})
    weights = {"a": 0.0}
    with pytest.raises(ValueError, match="Sum of weights cannot be zero"):
        compute_weighted_composite_score(df, weights, normalize=True)

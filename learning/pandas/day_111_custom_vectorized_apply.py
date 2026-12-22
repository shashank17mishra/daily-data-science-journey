"""Pandas Custom Vectorized Apply Functions.

Demonstrates high-performance custom data transformations in Pandas using
vectorized NumPy operations (np.select, trigonometric ufuncs, and matrix operations)
as scalable alternatives to slow row-wise `df.apply(axis=1)` calls.
"""

import numpy as np
import pandas as pd


def haversine_distance(
    lat1: pd.Series,
    lon1: pd.Series,
    lat2: pd.Series,
    lon2: pd.Series,
    earth_radius_km: float = 6371.0,
) -> pd.Series:
    """Calculate great-circle distances between pairs of coordinates in kilometers.

    Parameters
    ----------
    lat1, lon1 : pd.Series
        Latitude and Longitude of point A in degrees.
    lat2, lon2 : pd.Series
        Latitude and Longitude of point B in degrees.
    earth_radius_km : float, optional
        Radius of Earth in kilometers (default: 6371.0).

    Returns
    -------
    pd.Series
        Calculated distance in kilometers.
    """
    lat1_rad, lon1_rad = np.radians(lat1), np.radians(lon1)
    lat2_rad, lon2_rad = np.radians(lat2), np.radians(lon2)

    dlat = lat2_rad - lat1_rad
    dlon = lon2_rad - lon1_rad

    a = (
        np.sin(dlat / 2.0) ** 2
        + np.cos(lat1_rad) * np.cos(lat2_rad) * np.sin(dlon / 2.0) ** 2
    )
    c = 2.0 * np.arcsin(np.sqrt(np.clip(a, 0.0, 1.0)))

    return pd.Series(earth_radius_km * c, index=lat1.index, name="distance_km")


def classify_customer_segment(
    recency: pd.Series,
    frequency: pd.Series,
    monetary: pd.Series,
) -> pd.Series:
    """Classify customer segments based on RFM features using np.select.

    Parameters
    ----------
    recency : pd.Series
        Days since last purchase.
    frequency : pd.Series
        Total number of purchases.
    monetary : pd.Series
        Total monetary value spent.

    Returns
    -------
    pd.Series
        Segment label for each customer.
    """
    conditions = [
        (recency <= 30) & (frequency >= 10) & (monetary >= 1000.0),
        (frequency >= 5) & (monetary >= 500.0),
        (recency > 90) & (frequency >= 3),
        (recency > 180),
    ]

    choices = [
        "High-Value VIP",
        "Loyal Customer",
        "At-Risk",
        "Lost Customer",
    ]

    result = np.select(conditions, choices, default="Standard")
    return pd.Series(result, index=recency.index, name="customer_segment")


def compute_weighted_composite_score(
    df: pd.DataFrame, weights: dict[str, float], normalize: bool = True
) -> pd.Series:
    """Compute weighted composite scores using NumPy matrix multiplication.

    Parameters
    ----------
    df : pd.DataFrame
        Input DataFrame containing numeric feature columns.
    weights : dict[str, float]
        Dictionary mapping column names to weight values.
    normalize : bool, default True
        Whether to normalize weights so they sum to 1.0.

    Returns
    -------
    pd.Series
        Calculated composite score for each row.
    """
    cols = list(weights.keys())
    missing_cols = [c for c in cols if c not in df.columns]
    if missing_cols:
        raise ValueError(f"Columns not found in DataFrame: {missing_cols}")

    weight_vector = np.array([weights[c] for c in cols], dtype=float)
    if normalize:
        total_w = np.sum(weight_vector)
        if total_w == 0:
            raise ValueError("Sum of weights cannot be zero.")
        weight_vector = weight_vector / total_w

    matrix = df[cols].to_numpy(dtype=float)
    scores = np.dot(matrix, weight_vector)
    return pd.Series(scores, index=df.index, name="composite_score")

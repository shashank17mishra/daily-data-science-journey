"""Pandas Exponentially Weighted Metrics Module."""

from typing import Optional, Tuple
import numpy as np
import pandas as pd


def calculate_alpha(
    span: Optional[float] = None,
    com: Optional[float] = None,
    halflife: Optional[float] = None,
) -> float:
    """Calculate the smoothing factor alpha from span, com, or halflife.

    Parameters
    ----------
    span : float, optional
        Decay parameter in terms of span; alpha = 2 / (span + 1).
    com : float, optional
        Decay parameter in terms of center of mass; alpha = 1 / (1 + com).
    halflife : float, optional
        Decay parameter in terms of half-life; alpha = 1 - exp(-ln(2) / halflife).

    Returns
    -------
    float
        The calculated alpha smoothing parameter.

    Raises
    ------
    ValueError
        If non-exactly one parameter is provided or if values are out of bounds.
    """
    provided = [p is not None for p in (span, com, halflife)]
    if sum(provided) != 1:
        raise ValueError("Exactly one of span, com, or halflife must be specified.")

    if span is not None:
        if span < 1:
            raise ValueError("span must be >= 1.")
        return float(2.0 / (span + 1.0))
    elif com is not None:
        if com < 0:
            raise ValueError("com must be >= 0.")
        return float(1.0 / (1.0 + com))
    else:
        if halflife <= 0:
            raise ValueError("halflife must be > 0.")
        return float(1.0 - np.exp(-np.log(2.0) / halflife))


def compute_ewm_mean(
    series: pd.Series,
    span: Optional[float] = None,
    com: Optional[float] = None,
    halflife: Optional[float] = None,
    alpha: Optional[float] = None,
    adjust: bool = True,
    min_periods: int = 1,
) -> pd.Series:
    """Compute exponentially weighted moving average.

    Parameters
    ----------
    series : pd.Series
        Input time series data.
    span : float, optional
        Span parameter.
    com : float, optional
        Center of mass parameter.
    halflife : float, optional
        Half-life parameter.
    alpha : float, optional
        Smoothing factor directly.
    adjust : bool, default True
        Divide by decay adjustment factor in beginning periods.
    min_periods : int, default 1
        Minimum number of observations required to have a value.

    Returns
    -------
    pd.Series
        Exponentially weighted moving mean.
    """
    if series.empty:
        return pd.Series(dtype=float)

    kwargs = {}
    if span is not None:
        kwargs["span"] = span
    elif com is not None:
        kwargs["com"] = com
    elif halflife is not None:
        kwargs["halflife"] = halflife
    elif alpha is not None:
        kwargs["alpha"] = alpha
    else:
        raise ValueError("One of span, com, halflife, or alpha must be provided.")

    return series.ewm(adjust=adjust, min_periods=min_periods, **kwargs).mean()


def compute_ewm_std_var(
    series: pd.Series,
    span: float,
    bias: bool = False,
    min_periods: int = 1,
) -> Tuple[pd.Series, pd.Series]:
    """Compute exponentially weighted moving standard deviation and variance.

    Parameters
    ----------
    series : pd.Series
        Input time series data.
    span : float
        Span for decay calculation.
    bias : bool, default False
        Use biased standard deviation / variance estimator.
    min_periods : int, default 1
        Minimum number of observations in window required to have a value.

    Returns
    -------
    Tuple[pd.Series, pd.Series]
        Tuple of (EWM Standard Deviation, EWM Variance).
    """
    ewm_obj = series.ewm(span=span, min_periods=min_periods)
    ewm_var = ewm_obj.var(bias=bias)
    ewm_std = ewm_obj.std(bias=bias)
    return ewm_std, ewm_var


def compute_ewm_correlation(
    series1: pd.Series,
    series2: pd.Series,
    span: float,
    min_periods: int = 1,
) -> pd.Series:
    """Compute exponentially weighted moving correlation between two series.

    Parameters
    ----------
    series1 : pd.Series
        First input series.
    series2 : pd.Series
        Second input series.
    span : float
        Span parameter for EWM weighting.
    min_periods : int, default 1
        Minimum number of observations required to calculate correlation.

    Returns
    -------
    pd.Series
        Exponentially weighted moving correlation.
    """
    return series1.ewm(span=span, min_periods=min_periods).corr(series2)


def compute_ewm_volatility_bands(
    series: pd.Series,
    span: float = 20,
    num_stds: float = 2.0,
) -> pd.DataFrame:
    """Compute EWM-based volatility bands.

    Parameters
    ----------
    series : pd.Series
        Price series.
    span : float, default 20
        Span parameter for EWM mean and std.
    num_stds : float, default 2.0
        Number of standard deviations for upper and lower bands.

    Returns
    -------
    pd.DataFrame
        DataFrame with columns ['mean', 'upper_band', 'lower_band', 'bandwidth'].
    """
    mean = compute_ewm_mean(series, span=span)
    std, _ = compute_ewm_std_var(series, span=span)
    upper_band = mean + num_stds * std
    lower_band = mean - num_stds * std
    bandwidth = upper_band - lower_band

    return pd.DataFrame(
        {
            "mean": mean,
            "upper_band": upper_band,
            "lower_band": lower_band,
            "bandwidth": bandwidth,
        },
        index=series.index,
    )

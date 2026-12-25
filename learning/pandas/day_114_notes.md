# Day 114: Pandas Rolling & Expanding Windows

## Overview
Implementation of time-series statistical aggregations using Pandas rolling and expanding windows, including dynamic Z-score calculation and moving average crossover signals.

## Objectives
- Master data manipulation using Pandas Rolling & Expanding Windows.
- Verify data transformation outputs.

## Key Concepts
Pandas provides windowing operations that allow time-series calculation over fixed sliding windows (`rolling`) or dynamically accumulating windows (`expanding`).

Key Concepts:
1. Rolling Windows (`df.rolling(window, min_periods)`): Moves a window of size `window` over the dataset. `min_periods` controls the minimum non-null values required to yield a result.
2. Expanding Windows (`df.expanding(min_periods)`): Starts from the beginning of the series and expands the window size with each subsequent row.
3. Rolling Z-Score: Computes dynamic standardization relative to historical local volatility: `(X - rolling_mean) / rolling_std`.
4. Moving Average Crossover: A technical analysis signal generated when a fast-moving rolling average crosses above (bullish, +1) or below (bearish, -1) a slow-moving rolling average.

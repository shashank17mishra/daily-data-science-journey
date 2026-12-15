# Day 104: Pandas Handling Missing Values

## Overview
Comprehensive module for identifying, summarizing, imputing, and filtering missing data in Pandas DataFrames using strategic statistical techniques and row/column operations.

## Objectives
- Master data manipulation using Pandas Handling Missing Values.
- Verify data transformation outputs.

## Key Concepts
This module implements best practices for missing data handling in Pandas DataFrames:

1. **Summary & Inspection (`summarize_missing`)**: Calculates missing value counts and percentages per column, sorted by nullity count to help prioritize clean-up.
2. **Numeric Imputation (`impute_numeric`)**: Supports overall and group-wise imputation methods (mean, median, zero) via `groupby().transform()`, preventing data leakage across categorical segments.
3. **Categorical Imputation (`impute_categorical`)**: Fills missing string/categorical values using statistical mode (`.mode()`) or explicit fallback placeholder constants.
4. **Selective Dropping (`drop_missing_data`)**: Removes columns exceeding a specified missing percentage threshold and drops rows missing critical key fields via `dropna(subset=...)`.
5. **Missingness Indicators (`add_missing_indicators`)**: Generates explicit binary flag columns (`*_isna`) prior to imputation, enabling downstream ML models to capture patterns in missingness (Missing Not At Random / MNAR).

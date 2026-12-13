# Day 102: Pandas Data Summarization & Inspection

## Overview
Implement data summarization, outlier detection using IQR, categorical profiling, and comprehensive data quality inspection in Pandas.

## Objectives
- Master data manipulation using Pandas Data Summarization & Inspection.
- Verify data transformation outputs.

## Key Concepts
This exercise implements modular components for Exploratory Data Analysis (EDA) and Data Quality Inspection in Pandas:

1. `summarize_numeric`: Computes key summary statistics (mean, std, quartiles, skewness, kurtosis, missing rates) for numerical features.
2. `detect_outliers_iqr`: Uses the Interquartile Range rule ($Q1 - 1.5 \times IQR, Q3 + 1.5 \times IQR$) to identify univariate numerical outliers.
3. `profile_categorical`: Uses `pd.api.types` checks (avoiding Pandas 4.0 `select_dtypes` string/object deprecation warnings) to summarize non-numeric data frequency distribution.
4. `inspect_data_quality`: Computes overall dataset quality metrics including row counts, memory footprint, duplicate rows count, and total missing value percentages.

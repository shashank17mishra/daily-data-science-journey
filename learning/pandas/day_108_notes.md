# Day 108: Pandas Reshaping - Pivot & Melt

## Overview
Learn how to transform tabular dataset layout between wide and long formats using Pandas melt(), pivot(), and pivot_table(). Master tidy data principles, missing value handling during reshaping, multi-index column flattening, and aggregation functions.

## Objectives
- Master data manipulation using Pandas Reshaping: Pivot & Melt.
- Verify data transformation outputs.

## Key Concepts
Data reshaping is a foundational skill in data engineering and data analysis with Pandas.

Key Concepts Covered:
1. **Melting (Wide to Long)**: `pd.melt()` unpivots DataFrames from a wide format (where measurement variables are spread across multiple columns) into a long/tidy format (where each row represents an observation and each column represents a variable).
2. **Pivoting (Long to Wide)**: `pd.pivot_table()` converts long data back to wide matrix layouts while handling duplicate index/column pairs by providing aggregation capabilities (`aggfunc`) and missing-value fills (`fill_value`).
3. **MultiIndex Flattening**: Pivoting with multiple aggregate values or index dimensions creates MultiIndex column hierarchies. Flattening these back to single-level strings makes downstream processing simpler.

# Day 120: Pandas Memory & Query Optimization

## Overview
Implementation of memory optimization through downcasting and dynamic string-to-category conversions, alongside expression evaluation optimizations with pd.eval and DataFrame queries.

## Objectives
- Master data manipulation using Pandas Memory & Query Optimization.
- Verify data transformation outputs.

## Key Concepts
This exercise covers memory and query optimization techniques in Pandas:
1. Memory Reduction via Downcasting: Pandas defaults integer columns to int64 and float columns to float64 regardless of actual value ranges. By analyzing min/max ranges, we downcast integers to uint8/int8/int16/etc. and float64 to float32.
2. Categorical Conversion: High-cardinality string/object columns consume significant memory. By setting a low ratio of unique values to total rows (`category_threshold`), low-cardinality strings are converted to Categorical dtypes, drastically saving RAM and accelerating lookup speeds.
3. Query Optimization: `df.query()` and `pd.eval()` utilize C/numexpr-based vectorized operations without creating unnecessary intermediate DataFrame copies in memory.

# Day 112: Pandas Sorting & Ranking

## Overview
Implement data ordering, multi-column sorting, ranking (min, dense, average methods), percentile ranking, and top-K per group filtering in Pandas.

## Objectives
- Master data manipulation using Pandas Sorting & Ranking.
- Verify data transformation outputs.

## Key Concepts
This exercise covers sorting and ranking operations in Pandas:
1. Multi-Column Sorting: Demonstrates `df.sort_values(by=..., ascending=...)` across multiple primary and secondary sorting keys.
2. Numerical Ranking: Implements `Series.rank()` and `DataFrameGroupBy.rank()` using ranking strategies such as `'min'` and `'dense'` to handle ties predictably.
3. Percentile Ranking: Uses `rank(pct=True, ascending=True)` to convert numerical values into relative percentile values normalized between 1/N and 1.0.
4. Group Head Filtering: Combines `sort_values()` and `groupby().head(k)` to retrieve top K performing records within each category.

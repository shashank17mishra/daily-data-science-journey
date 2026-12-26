# Day 115: Pandas MultiIndex Data Operations

## Overview
Master data manipulation and transformation using hierarchical indexing (MultiIndex) in Pandas, including advanced indexing with IndexSlice, cross-section extraction, level-based aggregations, unstacking, and group relative calculations.

## Objectives
- Master data manipulation using Pandas MultiIndex Data Operations.
- Verify data transformation outputs.

## Key Concepts
Pandas MultiIndex allows working with higher-dimensional data in 2D DataFrames.

Key Concepts Covered:
1. MultiIndex Creation & Sorting: Creating MultiIndex via `pd.MultiIndex.from_tuples` and ensuring index monotonicity via `sort_index()` for efficient slicing.
2. IndexSlice Slicing: `pd.IndexSlice` enables flexible slicing across multiple levels using standard slice syntax (`:` / `slice(None)`).
3. Cross-Section (`xs`): The `.xs()` method provides a clean interface for extracting specific slices along a single index level and dropping that level automatically.
4. Level-based Aggregation: `groupby(level=...)` collapses specific levels of hierarchical indices.
5. Reshaping (`unstack`): Moving levels from index to column axes.
6. Group-Relative Metrics: Using `groupby(level=...).transform()` to compute subgroup totals and compute relative metric shares within hierarchical tiers.

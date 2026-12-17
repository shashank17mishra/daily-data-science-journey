# Day 106: Pandas GroupBy & Multi-Aggregations

## Overview
Learn to perform complex data aggregations in Pandas using named aggregations, tuple mapping, multi-index flattening, group-level windowing/transforms, and group filtering.

## Objectives
- Master data manipulation using Pandas GroupBy & Multi-Aggregations.
- Verify data transformation outputs.

## Key Concepts
Pandas `groupby` is a core tool for data analysis. This module demonstrates key aggregation techniques:
1. **Named Aggregation**: Using `df.groupby(...).agg(new_name=('col', 'func'))` allows clean custom output column names directly during aggregation.
2. **Group Transformations**: Using `.transform('sum')` evaluates grouped metrics while preserving original DataFrame dimensions (useful for calculating intra-group relative shares).
3. **MultiIndex Column Flattening**: Aggregating multiple functions across multiple metrics creates a 2D column tuple MultiIndex. Iterating over list comprehension `f"{col}_{func}"` cleanly flattens these into single-level column headers.
4. **Group-Level Filtering**: `.filter(lambda g: ...)` operates on sub-DataFrames to discard entire groups based on total boolean properties.

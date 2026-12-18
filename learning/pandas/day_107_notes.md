# Day 107: Pandas Merging & Joining DataFrames

## Overview
Master relational data operations using Pandas merging, index joining, integrity validation, and fuzzy time-series alignment with merge_asof.

## Objectives
- Master data manipulation using Pandas Merging & Joining DataFrames.
- Verify data transformation outputs.

## Key Concepts
This exercise covers four fundamental patterns of combining DataFrames in Pandas:

1. **Standard `pd.merge()`**: Combines DataFrames on key columns with flexible join strategies (`inner`, `left`, `right`, `outer`) and custom column suffixes when column names overlap (`suffixes=('_customer', '_order')`).
2. **Index-based `df.join()`**: Efficiently joins DataFrames matching on their index structure.
3. **Relational Integrity Validation**: Using the `validate` argument inside `pd.merge` (`'1:1'`, `'1:m'`, `'m:1'`, `'m:m'`) guarantees that database relational constraints are respected at runtime, raising `pd.errors.MergeError` if unexpected duplicates exist.
4. **Fuzzy As-Of Merges with `pd.merge_asof()`**: Matches key rows based on timestamp proximity instead of exact key equality, essential for market data and event-stream analytics.

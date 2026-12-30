# Day 119: Pandas Method Chaining Pipelines

## Overview
Build clean, readable, modular data transformation pipelines using Pandas method chaining and pipe(). This exercise covers standardizing column names, validating inputs, creating calculated attributes via assign(), performing conditional filtering using lambda functions, and aggregating metrics with groupby() and agg().

## Objectives
- Master data manipulation using Pandas Method Chaining Pipelines.
- Verify data transformation outputs.

## Key Concepts
Pandas Method Chaining allows building fluent data processing pipelines by linking operations sequentially. The key method used here is `.pipe()`, which enables passing modular transformation functions. Instead of using `.query()` with string evaluation (which can lead to variable scope errors), this pipeline uses standard lambda functions with `.loc[lambda d: ...]` and `.assign(col=lambda d: ...)`. This ensures clear variable scoping, type safety, and clean code formatting.

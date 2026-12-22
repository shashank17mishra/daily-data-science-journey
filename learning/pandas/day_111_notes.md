# Day 111: Pandas Custom Vectorized Apply Functions

## Overview
Learn how to replace slow row-wise `df.apply(axis=1)` calls with high-performance vectorized operations using NumPy function arrays, `np.select`, and matrix operations.

## Objectives
- Master data manipulation using Pandas Custom Vectorized Apply Functions.
- Verify data transformation outputs.

## Key Concepts
Using `df.apply(axis=1)` forces Python to iterate over every single row of a DataFrame in a Python-level loop, incurring massive overhead. Vectorization achieves orders of magnitude speedups by operating directly on contiguous arrays using C-compiled CPython/NumPy backends.

Key Vectorization Techniques Implemented:
1. Trigonometric Ufuncs (`haversine_distance`): Converts angular coordinate Series to radians and evaluates non-linear formulas element-wise via C-optimized NumPy functions (`np.sin`, `np.cos`, `np.arcsin`).
2. Conditional Evaluation with `np.select` (`classify_customer_segment`): Evaluates multiple boolean conditions in a single pass without row-wise IF/ELSE branches.
3. Matrix Operations (`compute_weighted_composite_score`): Computes multi-column linear combinations using NumPy dot product matrix multiplication (`np.dot`).

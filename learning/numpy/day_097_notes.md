# Day 097: NumPy Axis-wise Aggregations

## Overview
Learn and apply NumPy axis-wise aggregation techniques (mean, std, sum, min, max) and keepdims parameters to perform statistics calculation and z-score feature normalization on multi-dimensional data.

## Objectives
- Master data manipulation using NumPy Axis-wise Aggregations.
- Verify data transformation outputs.

## Key Concepts
### Understanding NumPy Axis-wise Aggregations

In NumPy, operations like `np.mean()`, `np.sum()`, and `np.std()` collapse array dimensions along specified axes:

1. **Axis Orientation**:
   - In a 2D array of shape `(n_samples, n_features)`:
     - `axis=0` aggregates down columns across rows (reducing `n_samples` to produce 1D array of length `n_features`).
     - `axis=1` aggregates across columns (reducing `n_features` to produce 1D array of length `n_samples`).
   - In higher dimensions (e.g. 3D `(N, H, W)`), passing a tuple `axes=(0, 2)` collapses axes 0 and 2 simultaneously.

2. **The `keepdims` Parameter**:
   - Setting `keepdims=True` retains collapsed axes as singleton dimensions of length 1 (e.g., shape `(3, 1)` instead of `(3,)`).
   - This enables direct broadcasting when performing element-wise operations with the original array, such as standard deviation normalization: `(X - mean) / std`.

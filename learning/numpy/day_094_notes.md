# Day 094: NumPy Broadcasting Mechanics

## Overview
Learn and implement vectorized operations using NumPy's broadcasting mechanics, including channel normalization, pairwise distance computation, multi-dimensional array weighting, and shape compatibility analysis.

## Objectives
- Master data manipulation using NumPy Broadcasting Mechanics.
- Verify data transformation outputs.

## Key Concepts
NumPy broadcasting allows arithmetic operations on arrays of different shapes without explicit looping or memory copying.

Rules of Broadcasting:
1. If arrays do not have the same rank, prepend 1s to the shape of the smaller rank array until both shapes have the same length.
2. Two dimensions are compatible if they are equal, or if one of them is 1.
3. Arrays can be broadcast together if they are compatible in all dimensions.
4. In any dimension where one array has size 1 and the other has size > 1, the first array behaves as if it were copied along that dimension.

In this exercise:
- `normalize_features` uses 1D feature arrays broadcast across 2D/4D data batches.
- `compute_pairwise_distances` introduces singleton dimensions via `np.newaxis` (`X[:, np.newaxis, :]` and `Y[np.newaxis, :, :]`) to compute differences across all point pairs vectorized.
- `apply_channel_weights` scales multi-channel image batches by reshaping 1D weights into `(1, 1, 1, C)`.
- `check_broadcast_compatible` programmatically verifies shape compatibility following standard NumPy broadcasting rules.

# Day 095: NumPy Linear Algebra & Matrix Dot Product

## Overview
Learn and implement fundamental NumPy linear algebra operations including vector dot products, matrix multiplication, batch linear feature transformations, and square matrix property analysis.

## Objectives
- Master data manipulation using NumPy Linear Algebra & Matrix Dot Product.
- Verify data transformation outputs.

## Key Concepts
This exercise covers core linear algebra operations in NumPy essential for Data Science and Machine Learning.

Key Concepts:
1. **Vector Dot Product (`np.dot`)**: Sum of point-wise products of two equal-length 1D vectors: `sum(a[i] * b[i])`.
2. **Matrix Multiplication (`np.matmul` or `@`)**: Combines matrices of dimensions (M, K) and (K, N) to produce shape (M, N). The inner dimensions must match.
3. **Linear Feature Transformation**: Simulates a basic dense neural network layer `Y = X W^T + b`, projecting N sample vectors across feature dimensions.
4. **Linear Algebra Analysis (`np.linalg`)**: Includes matrix trace (`np.trace`), determinant (`np.linalg.det`), norm (`np.linalg.norm`), and matrix inversion (`np.linalg.inv`). Non-zero determinants signify invertible (non-singular) square matrices.

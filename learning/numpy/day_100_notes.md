# Day 100: NumPy Benchmarking vs Python Loops

## Overview
Implement side-by-side operations using pure Python loops and vectorized NumPy methods (element-wise addition, dot product, and array filtering). Benchmark execution times and verify numerical output equivalence.

## Objectives
- Master data manipulation using NumPy Benchmarking vs Python Loops.
- Verify data transformation outputs.

## Key Concepts
This exercise benchmarks pure Python loop constructs against vectorized NumPy operations across three tasks: element-wise addition, dot product computation, and array threshold filtering.

Key Concepts:
1. Vectorization: NumPy executes operations in C contiguous memory loops, avoiding Python byte-code interpretation overhead and dynamic type checking during iteration.
2. Output Equivalence: `np.testing.assert_allclose` checks that numerical outputs match within reasonable tolerance.
3. Precise Benchmarking: `time.perf_counter()` captures high-resolution timestamps, taking the minimum execution time across multiple runs to mitigate background process variability.

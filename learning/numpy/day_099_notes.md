# Day 099: NumPy Memory Views vs Copies

## Overview
Understand the critical distinction between memory views (which share buffer data) and copies (independent array memory) in NumPy, avoiding hidden bugs and optimizing performance.

## Objectives
- Master data manipulation using NumPy Memory Views vs Copies.
- Verify data transformation outputs.

## Key Concepts
In NumPy, understanding the difference between views and copies is essential for memory efficiency and avoiding unintended side effects:

1. **Memory View vs. Copy**:
   - **View**: Created by basic slicing (e.g., `arr[1:4]`). It shares the memory buffer of the original array (`arr.base is not None`). Any modification to a view directly alters the original array.
   - **Copy**: Created explicitly via `.copy()` or implicitly via fancy indexing (e.g., `arr[[0, 2, 4]]`). It allocates new memory (`arr.base is None`), meaning modifications do not impact the source array.

2. **Memory Inspection Tools**:
   - `arr.base`: Evaluates to `None` if the array owns its memory buffer, or points to the root `ndarray` object if it is a view.
   - `np.shares_memory(a, b)`: Checks if two arrays share memory locations in underlying C memory buffers.

3. **Contiguous Memory Arrays**:
   - Slicing multi-dimensional arrays (e.g. `matrix[:, 1]`) often yields non-contiguous arrays in memory (strided memory layout).
   - Functions like `np.ascontiguousarray()` guarantee C-contiguous alignment in memory, producing a copy when necessary to optimize downstream C/Cython or performance-critical vector operations.

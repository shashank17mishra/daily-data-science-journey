# Day 091: NumPy Array Attributes & Initialization

## Overview
Learn foundational NumPy concepts by initializing multi-dimensional arrays, inspecting key array attributes (shape, size, ndim, dtype, itemsize, nbytes, strides), and performing array type casting and reshaping.

## Objectives
- Master data manipulation using NumPy Array Attributes & Initialization.
- Verify data transformation outputs.

## Key Concepts
NumPy arrays (`ndarray`) represent homogeneous multidimensional data stored in contiguous blocks of memory. Understanding array attributes is essential for memory management and numerical computation:
- `ndim`: Number of array dimensions (axes).
- `shape`: Tuple of integers showing the size along each dimension.
- `size`: Total number of elements inside the array.
- `dtype`: Data type of elements stored in the array.
- `itemsize`: Memory consumption per element in bytes.
- `nbytes`: Total memory consumed by elements (`size * itemsize`).
- `strides`: Bytes to step in memory when advancing one element along each dimension.

Initialization helper routines (`np.full`, `np.linspace`, `np.eye`) streamline memory pre-allocation without dynamic Python list append operations.

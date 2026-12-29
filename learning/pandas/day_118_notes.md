# Day 118: Pandas Parquet & CSV I/O

## Overview
Implement a robust data manager class using Pandas for reading and writing CSV and Parquet files, with fallback handling for environments lacking Parquet dependencies.

## Objectives
- Master data manipulation using Pandas Parquet & CSV I/O.
- Verify data transformation outputs and handle missing engine dependencies gracefully.

## Key Concepts
This exercise covers robust I/O operations in Pandas. Because optional dependencies like pyarrow or fastparquet might be missing in minimal testing environments, the implementation checks engine availability before performing Parquet round-trips and tests graceful fallback behavior via ImportError.

# Day 105: Pandas Data Type Conversions

## Overview
Implement data type cleaning, downcasting, categorical conversion, and memory optimization techniques using Pandas.

## Objectives
- Master data manipulation using Pandas Data Type Conversions.
- Verify data transformation outputs.

## Key Concepts
This module provides essential tools for data type conversion and DataFrame memory optimization in Pandas:

1. `clean_and_convert_numeric`: Sanitizes raw text numbers by removing formatting artifacts (currency symbols, commas) and downcasting data types.
2. `convert_to_datetime`: Converts string formats into Pandas `datetime64[ns]` with error handling strategies.
3. `convert_to_category`: Efficiently handles category conversions, supporting both un-ordered and custom-ordered categorical data types.
4. `optimize_dataframe_memory`: Scans dataframes, downcasting integer and float dtypes while converting low-cardinality string/object columns (determined by a unique-to-total ratio threshold) into categorical types to minimize RAM usage.

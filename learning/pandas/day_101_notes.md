# Day 101: Pandas Series & DataFrame Setup

## Overview
Learn intermediate Pandas workflows by implementing a robust dataset setup pipeline. This module covers schema-enforced DataFrame construction, Series datetime indexing, index alignment, default value filling, and dataset metadata extraction.

## Objectives
- Master data manipulation using Pandas Series & DataFrame Setup.
- Verify data transformation outputs.

## Key Concepts
This exercise covers standard data preparation patterns in Pandas:
1. **Datetime Series Creation**: `create_time_indexed_series` builds series with explicit `DatetimeIndex` and data types.
2. **Schema Validation & Pipeline Setup**: `DataFrameSetupPipeline.validate_and_build` accepts schema definitions to check required columns, fill default values, parse datetimes, and convert types (`category`, `int64`, `float64`).
3. **Index Alignment**: `align_and_attach_series` demonstrates how Pandas automatically aligns data based on explicit index keys during join/reindex operations.
4. **Data Inspection**: `summarize_dataframe` constructs useful data health metrics including data types, row/column dimensions, null counts, and total byte memory footprint.

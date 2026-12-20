# Day 109: Pandas String Operations (.str)

## Overview
Implement high-performance vectorized string transformations using the Pandas `.str` accessor, including pattern extraction, normalization, phone number formatting, and keyword filtering.

## Objectives
- Master data manipulation using Pandas String Operations (.str).
- Verify data transformation outputs.

## Key Concepts
Pandas provides the `.str` accessor to perform vectorized string operations on Series and Index objects. Unlike Python list comprehensions, `.str` methods handle missing (`NaN` or `None`) values gracefully without throwing errors.

Key operations demonstrated:
1. `.str.strip()`, `.str.lower()`, `.str.title()`: Standardize string case and trim surrounding whitespace.
2. `.str.replace(regex=True)`: Powerful regex pattern substitution for cleanup (e.g., removing non-digit characters or consolidating whitespace).
3. `.str.extract()`: Extracts regex named capture groups into a multi-column DataFrame.
4. `.str.contains()`: Filters rows based on substring matching with built-in missing value safety (`na=False`).
5. `.str.split()` & `.explode()`: Splits delimited strings into lists and expands them into individual rows while retaining index alignment.

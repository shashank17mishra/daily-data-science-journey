# Day 121: Exploratory Data Analysis Workflow

## Overview
Implements an end-to-end Exploratory Data Analysis (EDA) workflow class capable of dataset summarization, missing value detection, outlier identification using IQR and Z-score methods, correlation analysis, and generating visualization metadata specifications across modern pandas data types.

## Objectives
- Implement analytical workflow for Exploratory Data Analysis Workflow.
- Validate metrics via tests.

## Key Concepts
Exploratory Data Analysis (EDA) requires robust handling of pandas data types across versions. Using `pd.api.types.is_numeric_dtype(series)` instead of `np.issubdtype(series.dtype, np.number)` ensures compatibility with pandas StringDtype, PyArrow dtypes, and categorical series without throwing TypeErrors. Furthermore, avoiding `select_dtypes(include=['object'])` prevents Pandas4Warnings regarding deprecated string dtype selection behavior.

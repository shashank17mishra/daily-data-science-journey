# Day 122: Outlier Detection via IQR & Z-Score

## Overview
Implementation of parametric (Z-Score), non-parametric (IQR), and robust (Modified Z-Score with MAD) outlier detection algorithms for univariate and multivariate pandas DataFrames.

## Objectives
- Implement analytical workflow for Outlier Detection via IQR & Z-Score.
- Validate metrics via tests.

## Key Concepts
Outlier detection is a crucial data cleaning step. Standard Z-Score identifies outliers by assuming a normal distribution and marking points with |Z| > threshold (typically 3.0). The Interquartile Range (IQR) method is non-parametric and resilient to extreme values by establishing bounds using Q1 - factor * IQR and Q3 + factor * IQR (typically factor=1.5). The Modified Z-Score uses the Median Absolute Deviation (MAD), making it highly robust against datasets containing heavy tails or pre-existing extreme outliers.

# Day 116: Pandas Categorical Data Encoding

## Overview
Implementation of advanced categorical data encoding techniques in Pandas, including memory optimization with CategoricalDtype, frequency encoding, m-estimate smoothed target encoding, ordinal encoding with unknown handling, and one-hot encoding.

## Objectives
- Master data manipulation using Pandas Categorical Data Encoding.
- Verify data transformation outputs.

## Key Concepts
This exercise covers advanced Pandas categorical encoding techniques key for machine learning and data optimization:

1. **CategoricalDtype & Memory Optimization**: Using `pd.CategoricalDtype` reduces memory footprint dramatically compared to plain `object` or Python `str` types, and enables logical sorting via `ordered=True`.
2. **Frequency Encoding**: Transforms categorical values to their relative or absolute frequencies, keeping cardinality small without adding dimensions.
3. **M-Estimate Smoothed Target Encoding**: Mitigates target leakage and overfitting on rare categories by blending category target means with the global dataset mean using a smoothing parameter $m$: $S = \frac{n \cdot \bar{y}_{cat} + m \cdot \bar{y}_{global}}{n + m}$. Unseen categories automatically fall back to the global mean.
4. **Ordinal Encoding with Unknown Handling**: Maps ordered levels to integers and safely handles unknown level values via standard default fills or exception raising.
5. **One-Hot Encoding**: Performs dummy variable creation using `pd.get_dummies` with control over multicollinearity (`drop_first`).

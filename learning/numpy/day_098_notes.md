# Day 098: NumPy Reshaping & Stacking

## Overview
Master essential NumPy data manipulation techniques including multidimensional array reshaping, dimension inference, and array stacking methods (vstack, hstack, dstack).

## Objectives
- Master data manipulation using NumPy Reshaping & Stacking.
- Verify data transformation outputs.

## Key Concepts
This exercise covers fundamental NumPy array transformation operations:

1. **Reshaping (`np.reshape`)**: Changes array dimensions without altering underlying data elements. Specifying `-1` as one of the dimensions allows NumPy to automatically infer that dimension's size based on array length and other dimensions.

2. **Vertical Stacking (`np.vstack`)**: Stacks arrays vertically (row-wise), equivalent to concatenation along `axis=0` for 2D matrices.

3. **Horizontal Stacking (`np.hstack`)**: Stacks arrays horizontally (column-wise), useful when adding new feature columns to existing datasets.

4. **Depth Stacking (`np.dstack`)**: Stacks arrays along the 3rd axis (depth), commonly used when layering image channels (e.g. RGB channels).

5. **Data Preprocessing Workflow**: Converts 1D arrays into 2D column vectors (`(-1, 1)`) and combines them cleanly into design matrices standard for machine learning workflows.

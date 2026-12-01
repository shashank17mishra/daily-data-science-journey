import numpy as np

def filter_by_range(arr: np.ndarray, low: float, high: float) -> np.ndarray:
    """Filter a 1D or multi-dimensional array using a range mask (inclusive)."""
    mask = (arr >= low) & (arr <= high)
    return arr[mask]

def replace_outliers(arr: np.ndarray, low: float, high: float, fill_value: float) -> np.ndarray:
    """Return a copy of the array with values outside [low, high] replaced by fill_value."""
    result = arr.copy()
    mask = (result < low) | (result > high)
    result[mask] = fill_value
    return result

def extract_subgrid(matrix: np.ndarray, row_start: int, row_end: int, col_start: int, col_end: int) -> np.ndarray:
    """Extract a subgrid from a 2D NumPy array using standard slicing."""
    if matrix.ndim != 2:
        raise ValueError("Input array must be 2-dimensional.")
    return matrix[row_start:row_end, col_start:col_end]

def conditional_update(matrix: np.ndarray, threshold: float, multiplier: float) -> np.ndarray:
    """Multiply elements greater than a threshold by a given multiplier in a 2D array."""
    result = matrix.copy()
    result[result > threshold] *= multiplier
    return result

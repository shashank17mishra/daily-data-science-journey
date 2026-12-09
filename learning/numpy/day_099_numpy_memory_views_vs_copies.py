"""NumPy Memory Views vs Copies.

This module demonstrates the differences between NumPy memory views (shares underlying buffer)
and array copies (independent memory allocation), including slicing, fancy indexing, base attribute inspection,
and contiguous array conversions.
"""

from typing import Tuple
import numpy as np


def check_is_view(arr: np.ndarray) -> bool:
    """Check if a NumPy array is a view of another array.

    Args:
        arr: The NumPy array to check.

    Returns:
        bool: True if arr is a view (has a non-None .base), False otherwise.
    """
    return arr.base is not None


def create_slice_view(arr: np.ndarray, start: int, stop: int) -> np.ndarray:
    """Create a slice view of a 1D array.

    Args:
        arr: 1D input NumPy array.
        start: Start index for slicing.
        stop: Stop index for slicing.

    Returns:
        np.ndarray: A view slicing arr[start:stop].
    """
    return arr[start:stop]


def create_explicit_copy(arr: np.ndarray) -> np.ndarray:
    """Create a deep/explicit copy of a NumPy array.

    Args:
        arr: Input NumPy array.

    Returns:
        np.ndarray: An independent copy of the input array.
    """
    return arr.copy()


def modify_in_place_via_view(arr: np.ndarray, view: np.ndarray, value: int) -> None:
    """Modify elements in a view in-place, affecting the original parent array.

    Args:
        arr: The original NumPy array.
        view: A memory view of the array (or a slice of it).
        value: Value to set across all elements of the view.
    """
    view[:] = value


def fancy_indexing_demo(arr: np.ndarray, indices: list) -> Tuple[np.ndarray, bool]:
    """Demonstrate that fancy indexing creates a copy rather than a view.

    Args:
        arr: Input NumPy array.
        indices: List of integer indices to extract.

    Returns:
        Tuple[np.ndarray, bool]: Tuple containing (result_array, is_view).
    """
    result = arr[indices]
    return result, check_is_view(result)


def ensure_c_contiguous_copy(arr: np.ndarray) -> np.ndarray:
    """Ensure an array is C-contiguous in memory, returning a contiguous copy if necessary.

    Args:
        arr: Input NumPy array.
        indices: List of integer indices to extract.

    Returns:
        np.ndarray: A C-contiguous NumPy array.
    """
    return np.ascontiguousarray(arr)

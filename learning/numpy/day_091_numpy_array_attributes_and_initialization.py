import numpy as np
from typing import Dict, Any, Tuple


class NumPyArrayAnalyzer:
    """Utility class to demonstrate NumPy array initialization and attribute inspection."""

    @staticmethod
    def create_filled_array(shape: Tuple[int, ...], fill_value: float, dtype: Any = np.float64) -> np.ndarray:
        """Create an array filled with a specific constant value."""
        return np.full(shape=shape, fill_value=fill_value, dtype=dtype)

    @staticmethod
    def create_linear_grid(start: float, stop: float, num_points: int) -> np.ndarray:
        """Create a 1D array of evenly spaced numbers over a specified interval."""
        return np.linspace(start=start, stop=stop, num=num_points)

    @staticmethod
    def create_identity_matrix(n: int, dtype: Any = np.float64) -> np.ndarray:
        """Create an n x n identity matrix."""
        return np.eye(N=n, dtype=dtype)

    @staticmethod
    def get_array_attributes(arr: np.ndarray) -> Dict[str, Any]:
        """Extract key physical and structural attributes of a NumPy array."""
        return {
            "ndim": arr.ndim,
            "shape": arr.shape,
            "size": arr.size,
            "dtype": str(arr.dtype),
            "itemsize": arr.itemsize,
            "nbytes": arr.nbytes,
            "strides": arr.strides,
        }

    @staticmethod
    def reshape_and_cast(arr: np.ndarray, new_shape: Tuple[int, ...], new_dtype: Any) -> np.ndarray:
        """Safely reshape array and convert its data type."""
        if arr.size != np.prod(new_shape):
            raise ValueError(f"Cannot reshape array of size {arr.size} into shape {new_shape}")
        return arr.astype(new_dtype).reshape(new_shape)

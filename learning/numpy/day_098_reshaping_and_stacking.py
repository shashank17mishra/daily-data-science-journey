import numpy as np


def safe_reshape(arr: np.ndarray, new_shape: tuple) -> np.ndarray:
    """Reshape a NumPy array safely with explicit size checking.

    Args:
        arr: Input NumPy array or array-like object.
        new_shape: Desired shape tuple.

    Returns:
        Reshaped NumPy array.

    Raises:
        ValueError: If array total size does not match target shape size.
    """
    arr_obj = np.asarray(arr)
    total_elements = arr_obj.size

    if -1 not in new_shape:
        target_size = 1
        for dim in new_shape:
            target_size *= dim
        if total_elements != target_size:
            raise ValueError(
                f"Cannot reshape array of size {total_elements} into shape {new_shape}"
            )

    return arr_obj.reshape(new_shape)


def combine_features(
    feature_1d_list: list[np.ndarray], target_1d: np.ndarray
) -> tuple[np.ndarray, np.ndarray]:
    """Reshape 1D feature vectors and target into a 2D feature matrix and 2D column vector target.

    Args:
        feature_1d_list: List of 1D arrays representing feature columns.
        target_1d: 1D array representing target values.

    Returns:
        Tuple of (2D feature matrix of shape (N, num_features), 2D target vector of shape (N, 1)).
    """
    processed_features = []
    for feat in feature_1d_list:
        feat_arr = np.asarray(feat)
        if feat_arr.ndim == 1:
            feat_arr = feat_arr.reshape(-1, 1)
        processed_features.append(feat_arr)

    feature_matrix = np.hstack(processed_features)

    target_arr = np.asarray(target_1d)
    if target_arr.ndim == 1:
        target_matrix = target_arr.reshape(-1, 1)
    else:
        target_matrix = target_arr

    return feature_matrix, target_matrix


def stack_datasets(
    arrays: list[np.ndarray], method: str = "vstack"
) -> np.ndarray:
    """Stack multiple arrays using the specified stacking method.

    Args:
        arrays: List of NumPy arrays to stack.
        method: Stacking method ('vstack', 'hstack', 'dstack', or 'stack').

    Returns:
        Stacked NumPy array.

    Raises:
        ValueError: If invalid method specified or empty array list provided.
    """
    if not arrays:
        raise ValueError("Array list cannot be empty.")

    arrays_conv = [np.asarray(a) for a in arrays]

    if method == "vstack":
        return np.vstack(arrays_conv)
    elif method == "hstack":
        return np.hstack(arrays_conv)
    elif method == "dstack":
        return np.dstack(arrays_conv)
    elif method == "stack":
        return np.stack(arrays_conv, axis=0)
    else:
        raise ValueError(
            f"Unsupported stacking method: {method}. Choose from 'vstack', 'hstack', 'dstack', 'stack'."
        )

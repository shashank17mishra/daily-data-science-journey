"""Unit tests for NumPy Memory Views vs Copies functionality."""

import numpy as np
import pytest
from learning.numpy.day_099_numpy_memory_views_vs_copies import (
    check_is_view,
    create_slice_view,
    create_explicit_copy,
    modify_in_place_via_view,
    fancy_indexing_demo,
    ensure_c_contiguous_copy,
)


def test_slice_view_shares_memory():
    original = np.array([10, 20, 30, 40, 50])
    slice_view = create_slice_view(original, 1, 4)

    assert check_is_view(slice_view)
    assert np.shares_memory(original, slice_view)
    np.testing.assert_array_equal(slice_view, np.array([20, 30, 40]))


def test_explicit_copy_owns_memory():
    original = np.array([1, 2, 3, 4, 5])
    copied = create_explicit_copy(original)

    assert not check_is_view(copied)
    assert not np.shares_memory(original, copied)
    copied[0] = 999
    assert original[0] == 1


def test_modify_in_place_via_view():
    original = np.array([100, 200, 300, 400])
    view = create_slice_view(original, 1, 3)
    modify_in_place_via_view(original, view, 99)

    np.testing.assert_array_equal(original, np.array([100, 99, 99, 400]))


def test_fancy_indexing_returns_copy():
    original = np.array([10, 20, 30, 40, 50])
    result, is_view = fancy_indexing_demo(original, [0, 2, 4])

    assert not is_view
    assert not np.shares_memory(original, result)
    np.testing.assert_array_equal(result, np.array([10, 30, 50]))


def test_ensure_c_contiguous_copy():
    matrix = np.arange(12).reshape(3, 4)
    non_contiguous = matrix[:, 1]

    assert not non_contiguous.flags["C_CONTIGUOUS"]

    contiguous = ensure_c_contiguous_copy(non_contiguous)
    assert contiguous.flags["C_CONTIGUOUS"]
    np.testing.assert_array_equal(contiguous, non_contiguous)

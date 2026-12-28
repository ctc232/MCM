"""Shared validation and normalisation helpers."""

from __future__ import annotations

from collections.abc import Sequence

import numpy as np
from numpy.typing import ArrayLike, NDArray


def as_2d_float(
    values: ArrayLike,
    name: str = "values",
    *,
    min_rows: int = 1,
    min_cols: int = 1,
) -> NDArray[np.float64]:
    """Return a finite two-dimensional float array with helpful errors."""
    array = np.asarray(values, dtype=float)
    if array.ndim == 1:
        array = array.reshape(-1, 1)
    if array.ndim != 2:
        raise ValueError(f"{name} 必须是二维数组，当前维度为 {array.ndim}")
    if array.shape[0] < min_rows or array.shape[1] < min_cols:
        raise ValueError(
            f"{name} 形状 {array.shape} 不满足至少 {min_rows} 行、{min_cols} 列"
        )
    if not np.all(np.isfinite(array)):
        raise ValueError(f"{name} 含 NaN 或无穷值")
    return array


def as_1d_float(values: ArrayLike, name: str = "values") -> NDArray[np.float64]:
    """Return a finite one-dimensional float array."""
    array = np.asarray(values, dtype=float).reshape(-1)
    if array.size == 0:
        raise ValueError(f"{name} 不能为空")
    if not np.all(np.isfinite(array)):
        raise ValueError(f"{name} 含 NaN 或无穷值")
    return array


def direction_mask(
    benefit: Sequence[bool] | NDArray[np.bool_] | None,
    n_columns: int,
) -> NDArray[np.bool_]:
    """Convert a metric-direction specification to a boolean column mask."""
    if benefit is None:
        return np.ones(n_columns, dtype=bool)
    mask = np.asarray(benefit, dtype=bool).reshape(-1)
    if mask.size != n_columns:
        raise ValueError(f"benefit 长度应为 {n_columns}，当前为 {mask.size}")
    return mask


def minmax_normalize(
    values: ArrayLike,
    benefit: Sequence[bool] | NDArray[np.bool_] | None = None,
) -> NDArray[np.float64]:
    """Normalise every column to [0, 1]; a constant column becomes zeros."""
    matrix = as_2d_float(values)
    mask = direction_mask(benefit, matrix.shape[1])
    result = np.zeros_like(matrix)
    for column in range(matrix.shape[1]):
        lo = np.min(matrix[:, column])
        hi = np.max(matrix[:, column])
        if hi > lo:
            scaled = (matrix[:, column] - lo) / (hi - lo)
            result[:, column] = scaled if mask[column] else 1.0 - scaled
    return result


def check_probability_rows(
    matrix: ArrayLike,
    name: str = "matrix",
    tolerance: float = 1e-9,
) -> NDArray[np.float64]:
    """Validate a non-negative matrix whose rows sum to one."""
    array = as_2d_float(matrix, name)
    if np.any(array < 0):
        raise ValueError(f"{name} 不能含负数")
    row_sums = np.sum(array, axis=1)
    if not np.allclose(row_sums, 1.0, atol=tolerance):
        raise ValueError(f"{name} 的每一行之和都必须为 1")
    return array

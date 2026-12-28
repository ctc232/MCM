"""Evaluation and weighting algorithms (course items 01--06)."""

from __future__ import annotations

from collections.abc import Sequence

import numpy as np
from numpy.typing import ArrayLike, NDArray

from ._utils import as_1d_float, as_2d_float, direction_mask, minmax_normalize

_RI = {
    1: 0.0,
    2: 0.0,
    3: 0.58,
    4: 0.90,
    5: 1.12,
    6: 1.24,
    7: 1.32,
    8: 1.41,
    9: 1.45,
    10: 1.49,
    11: 1.51,
    12: 1.48,
    13: 1.56,
    14: 1.57,
    15: 1.59,
}


def ahp(matrix: ArrayLike) -> dict[str, NDArray[np.float64] | float]:
    """Derive AHP weights and consistency measures from a positive reciprocal matrix."""
    judgment = as_2d_float(matrix, "judgment", min_rows=1, min_cols=1)
    if judgment.shape[0] != judgment.shape[1]:
        raise ValueError("AHP 判断矩阵必须为方阵")
    if np.any(judgment <= 0):
        raise ValueError("AHP 判断矩阵所有元素必须为正")
    if not np.allclose(judgment * judgment.T, 1.0, atol=1e-7):
        raise ValueError("AHP 判断矩阵必须满足 a_ij = 1 / a_ji")
    eigenvalues, eigenvectors = np.linalg.eig(judgment)
    index = int(np.argmax(eigenvalues.real))
    lambda_max = float(eigenvalues[index].real)
    raw = np.abs(eigenvectors[:, index].real)
    weights = raw / raw.sum()
    n = judgment.shape[0]
    ci = 0.0 if n <= 1 else (lambda_max - n) / (n - 1)
    ri = _RI.get(n, np.nan)
    cr = 0.0 if ri == 0 else (float("nan") if np.isnan(ri) else ci / ri)
    return {
        "weights": weights,
        "lambda_max": lambda_max,
        "ci": float(ci),
        "cr": float(cr),
        "consistent": bool(np.isnan(cr) or cr < 0.10),
    }


def entropy_weight(
    matrix: ArrayLike,
    benefit: Sequence[bool] | None = None,
) -> NDArray[np.float64]:
    """Compute entropy weights after min--max standardisation."""
    normalised = minmax_normalize(matrix, benefit)
    n, m = normalised.shape
    if n < 2:
        raise ValueError("熵权法至少需要两个对象")
    weights = np.full(m, 1.0 / m, dtype=float)
    differences = np.zeros(m, dtype=float)
    for column in range(m):
        total = normalised[:, column].sum()
        if total <= 0:
            continue
        proportions = normalised[:, column] / total
        positive = proportions[proportions > 0]
        entropy = -np.sum(positive * np.log(positive)) / np.log(n)
        differences[column] = 1.0 - entropy
    if differences.sum() > 0:
        weights = differences / differences.sum()
    return weights


def critic_weight(
    matrix: ArrayLike,
    benefit: Sequence[bool] | None = None,
) -> NDArray[np.float64]:
    """Compute CRITIC weights from contrast and column conflict."""
    normalised = minmax_normalize(matrix, benefit)
    n, m = normalised.shape
    if n < 2:
        raise ValueError("CRITIC 法至少需要两个对象")
    std = np.std(normalised, axis=0, ddof=1)
    correlation = np.corrcoef(normalised, rowvar=False)
    correlation = np.atleast_2d(correlation)
    correlation[~np.isfinite(correlation)] = 0.0
    np.fill_diagonal(correlation, 1.0)
    information = std * np.sum(1.0 - correlation, axis=1)
    information = np.clip(np.real_if_close(information), 0.0, None)
    if information.sum() <= 0:
        return np.full(m, 1.0 / m, dtype=float)
    return information / information.sum()


def topsis(
    matrix: ArrayLike,
    weights: ArrayLike | None = None,
    benefit: Sequence[bool] | None = None,
) -> dict[str, object]:
    """Rank alternatives with the Technique for Order Preference by Similarity."""
    raw = as_2d_float(matrix, "matrix", min_rows=2, min_cols=1)
    n, m = raw.shape
    mask = direction_mask(benefit, m)
    if weights is None:
        weight_array = np.full(m, 1.0 / m, dtype=float)
    else:
        weight_array = as_1d_float(weights, "weights")
        if weight_array.size != m:
            raise ValueError(f"weights 长度应为 {m}")
        if np.any(weight_array < 0) or weight_array.sum() <= 0:
            raise ValueError("weights 必须非负且总和大于 0")
        weight_array = weight_array / weight_array.sum()
    # Vector normalization preserves relative distances; direction is handled
    # before ideal-point construction so all columns point in one direction.
    norms = np.linalg.norm(raw, axis=0)
    norms[norms == 0] = 1.0
    weighted = raw / norms * weight_array
    positive = np.empty(m, dtype=float)
    negative = np.empty(m, dtype=float)
    for column in range(m):
        if mask[column]:
            positive[column] = weighted[:, column].max()
            negative[column] = weighted[:, column].min()
        else:
            positive[column] = weighted[:, column].min()
            negative[column] = weighted[:, column].max()
    d_positive = np.linalg.norm(weighted - positive, axis=1)
    d_negative = np.linalg.norm(weighted - negative, axis=1)
    denominator = d_positive + d_negative
    scores = np.divide(
        d_negative,
        denominator,
        out=np.full(n, 0.5, dtype=float),
        where=denominator > 0,
    )
    ranking = np.argsort(-scores, kind="stable") + 1
    return {
        "scores": scores,
        "ranking": ranking,
        "d_positive": d_positive,
        "d_negative": d_negative,
    }


def gray_relational_analysis(
    reference: ArrayLike,
    candidates: ArrayLike,
    rho: float = 0.5,
) -> NDArray[np.float64]:
    """Compute Deng grey relational degrees against one reference vector."""
    ref = as_1d_float(reference, "reference")
    cand = as_2d_float(candidates, "candidates")
    if cand.shape[1] != ref.size:
        raise ValueError("candidates 的列数必须等于 reference 的长度")
    if not 0 < rho <= 1:
        raise ValueError("rho 必须在 (0, 1] 内")
    differences = np.abs(cand - ref)
    minimum = differences.min()
    maximum = differences.max()
    if maximum == 0:
        return np.ones(cand.shape[0], dtype=float)
    coefficients = (minimum + rho * maximum) / (differences + rho * maximum)
    return coefficients.mean(axis=1)


def fuzzy_comprehensive_evaluation(
    weights: ArrayLike,
    relation: ArrayLike,
) -> NDArray[np.float64]:
    """Aggregate a fuzzy relation matrix with a normalised weight vector."""
    weight_array = as_1d_float(weights, "weights")
    relation_array = as_2d_float(relation, "relation")
    if np.any(weight_array < 0) or weight_array.sum() <= 0:
        raise ValueError("weights 必须非负且总和大于 0")
    if relation_array.shape[0] != weight_array.size:
        raise ValueError("relation 的行数必须等于 weights 的长度")
    if np.any(relation_array < 0) or np.any(relation_array > 1):
        raise ValueError("模糊关系矩阵元素应在 [0, 1] 内")
    return (weight_array / weight_array.sum()) @ relation_array

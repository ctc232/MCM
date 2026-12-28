"""Statistical analysis and dimension reduction (course items 43--51 and 73)."""

from __future__ import annotations

import numpy as np
from numpy.typing import ArrayLike, NDArray
from scipy.stats import chi2_contingency, f_oneway, pearsonr, spearmanr, ttest_ind, ttest_1samp
from sklearn.decomposition import FactorAnalysis
from sklearn.manifold import TSNE
import statsmodels.api as sm

from ._utils import as_1d_float, as_2d_float


def correlation_analysis(x: ArrayLike, y: ArrayLike) -> dict[str, float]:
    """Compute Pearson and Spearman correlation coefficients with two-sided p-values."""
    left = as_1d_float(x, "x")
    right = as_1d_float(y, "y")
    if left.size != right.size or left.size < 3:
        raise ValueError("x 与 y 长度相同且至少需要 3 个观测")
    pearson = pearsonr(left, right)
    spearman = spearmanr(left, right)
    return {
        "pearson_r": float(pearson.statistic),
        "pearson_p": float(pearson.pvalue),
        "spearman_rho": float(spearman.statistic),
        "spearman_p": float(spearman.pvalue),
    }


def partial_correlation(
    x: ArrayLike,
    y: ArrayLike,
    controls: ArrayLike,
) -> dict[str, float]:
    """Compute first-order or higher-order partial correlation via residualisation."""
    left = as_1d_float(x, "x")
    right = as_1d_float(y, "y")
    control_matrix = as_2d_float(controls, "controls")
    if left.size != right.size or left.size != control_matrix.shape[0]:
        raise ValueError("x、y、controls 的观测数必须相同")
    if left.size <= control_matrix.shape[1] + 2:
        raise ValueError("控制变量过多：自由度不足")
    design = sm.add_constant(control_matrix, has_constant="add")
    left_residual = left - design @ np.linalg.lstsq(design, left, rcond=None)[0]
    right_residual = right - design @ np.linalg.lstsq(design, right, rcond=None)[0]
    result = pearsonr(left_residual, right_residual)
    return {"partial_r": float(result.statistic), "p_value": float(result.pvalue)}


def t_test(
    sample1: ArrayLike,
    sample2: ArrayLike | None = None,
    *,
    popmean: float = 0.0,
    equal_var: bool = True,
) -> dict[str, float]:
    """Run a one-sample or independent two-sample t-test."""
    first = as_1d_float(sample1, "sample1")
    if sample2 is None:
        result = ttest_1samp(first, popmean=popmean)
        detail = "one_sample"
    else:
        second = as_1d_float(sample2, "sample2")
        result = ttest_ind(first, second, equal_var=equal_var)
        detail = "pooled" if equal_var else "welch"
    return {
        "statistic": float(result.statistic),
        "p_value": float(result.pvalue),
        "test": detail,
    }


def anova(groups: list[ArrayLike]) -> dict[str, float]:
    """Run one-way ANOVA across at least three independent groups."""
    if len(groups) < 2:
        raise ValueError("ANOVA 至少需要两组")
    arrays = [as_1d_float(group, f"groups[{index}]") for index, group in enumerate(groups)]
    result = f_oneway(*arrays)
    return {"statistic": float(result.statistic), "p_value": float(result.pvalue)}


def chi_square_independence(contingency: ArrayLike) -> dict[str, object]:
    """Test independence in a non-negative contingency table."""
    table = as_2d_float(contingency, "contingency")
    if np.any(table < 0) or np.any(table.sum(axis=0) == 0) or np.any(table.sum(axis=1) == 0):
        raise ValueError("列联表必须非负且每行每列之和为正")
    statistic, p_value, dof, expected = chi2_contingency(table)
    return {
        "statistic": float(statistic),
        "p_value": float(p_value),
        "degrees_of_freedom": int(dof),
        "expected": np.asarray(expected, dtype=float),
    }


def pca_analysis(X: ArrayLike, n_components: int | None = None) -> dict[str, object]:
    """Center a data matrix and return principal directions and projection scores."""
    features = as_2d_float(X, "X", min_rows=2, min_cols=1)
    if n_components is None:
        n_components = min(features.shape)
    if not 1 <= n_components <= min(features.shape):
        raise ValueError("n_components 必须在 1 与 min(样本数, 指标数) 之间")
    centred = features - features.mean(axis=0, keepdims=True)
    U, singular_values, Vt = np.linalg.svd(centred, full_matrices=False)
    components = Vt[:n_components]
    scores = U[:, :n_components] * singular_values[:n_components]
    variance = singular_values**2 / max(features.shape[0] - 1, 1)
    ratio = variance / variance.sum() if variance.sum() > 0 else np.zeros_like(variance)
    return {
        "components": components,
        "scores": scores,
        "explained_variance": variance[:n_components],
        "explained_variance_ratio": ratio[:n_components],
    }


def svd_analysis(
    X: ArrayLike,
    k: int | None = None,
) -> dict[str, NDArray[np.float64]]:
    """Return a rank-k truncated singular value decomposition."""
    features = as_2d_float(X, "X")
    U, singular_values, Vt = np.linalg.svd(features, full_matrices=False)
    if k is None:
        k = singular_values.size
    if not 1 <= k <= singular_values.size:
        raise ValueError("k 必须在 1 与 min(矩阵行列数) 之间")
    return {
        "U": U[:, :k],
        "singular_values": singular_values[:k],
        "Vt": Vt[:k, :],
        "reconstruction": (U[:, :k] * singular_values[:k]) @ Vt[:k, :],
    }


def factor_analysis(
    X: ArrayLike,
    n_factors: int = 2,
    *,
    seed: int = 42,
) -> dict[str, NDArray[np.float64]]:
    """Fit a Gaussian latent-factor model and return its loadings."""
    features = as_2d_float(X, "X", min_rows=4, min_cols=1)
    if not 1 <= n_factors <= features.shape[1]:
        raise ValueError("n_factors 必须在 1 与指标数之间")
    estimator = FactorAnalysis(n_components=n_factors, random_state=seed)
    latent = estimator.fit_transform(features)
    return {
        "latent_scores": np.asarray(latent, dtype=float),
        "loadings": np.asarray(estimator.components_.T, dtype=float),
    }


def tsne_analysis(
    X: ArrayLike,
    n_components: int = 2,
    *,
    seed: int = 42,
) -> NDArray[np.float64]:
    """Embed observations with t-SNE for exploratory visualisation."""
    features = as_2d_float(X, "X", min_rows=6, min_cols=1)
    if not 1 <= n_components < features.shape[1]:
        raise ValueError("n_components 必须小于原始指标数且至少为 1")
    perplexity = min(30.0, float(features.shape[0] - 1))
    estimator = TSNE(
        n_components=n_components,
        perplexity=perplexity,
        init="random",
        learning_rate="auto",
        random_state=seed,
    )
    return np.asarray(estimator.fit_transform(features), dtype=float)


def weighted_least_squares(
    X: ArrayLike,
    y: ArrayLike,
    weights: ArrayLike,
) -> dict[str, object]:
    """Fit WLS; observations with higher supplied weights receive more influence."""
    features = as_2d_float(X, "X")
    target = as_1d_float(y, "y")
    weight_array = as_1d_float(weights, "weights")
    if not (features.shape[0] == target.size == weight_array.size):
        raise ValueError("X、y、weights 的样本数必须相同")
    if target.size <= features.shape[1] + 1:
        raise ValueError("自由度不足：样本数应大于变量数加 1")
    if np.any(weight_array <= 0):
        raise ValueError("weights 必须全部为正")
    augmented = sm.add_constant(features, has_constant="add")
    result = sm.WLS(target, augmented, weights=weight_array).fit()
    return {
        "params": np.asarray(result.params, dtype=float),
        "predictions": np.asarray(result.fittedvalues, dtype=float),
        "weighted_residuals": np.asarray(result.wresid, dtype=float),
        "r2": float(result.rsquared),
    }

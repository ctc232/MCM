"""Supervised learning and clustering algorithms (course items 21--26, 34--42)."""

from __future__ import annotations

from typing import Any

import numpy as np
from numpy.typing import ArrayLike, NDArray
from sklearn.cluster import DBSCAN, AgglomerativeClustering, KMeans
from sklearn.calibration import CalibratedClassifierCV
from sklearn.ensemble import (
    HistGradientBoostingClassifier,
    HistGradientBoostingRegressor,
    RandomForestClassifier,
    RandomForestRegressor,
)
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, r2_score
from sklearn.mixture import GaussianMixture
from sklearn.naive_bayes import GaussianNB
from sklearn.neighbors import KNeighborsClassifier
from sklearn.neural_network import MLPClassifier, MLPRegressor
from sklearn.svm import SVC
from sklearn.tree import DecisionTreeClassifier, DecisionTreeRegressor
from xgboost import XGBClassifier, XGBRegressor

from ._utils import as_1d_float, as_2d_float


def _task_score(estimator: Any, X: NDArray[np.float64], y: NDArray[Any], task: str) -> float:
    prediction = estimator.predict(X)
    if task == "classification":
        return float(accuracy_score(y, prediction))
    return float(r2_score(y, prediction))


def _fit_supervised(
    estimator: Any,
    X: ArrayLike,
    y: ArrayLike,
    task: str,
) -> dict[str, object]:
    features = as_2d_float(X, "X")
    if task not in {"classification", "regression"}:
        raise ValueError("task 必须是 classification 或 regression")
    if task == "classification":
        target = np.asarray(y).reshape(-1)
    else:
        target = as_1d_float(y, "y")
    if features.shape[0] != target.size:
        raise ValueError("X 与 y 的样本数必须相同")
    estimator.fit(features, target)
    predictions = estimator.predict(features)
    return {
        "predictions": predictions,
        "training_score": _task_score(estimator, features, target, task),
        "n_samples": int(features.shape[0]),
        "n_features": int(features.shape[1]),
    }


def decision_tree_fit_predict(
    X: ArrayLike,
    y: ArrayLike,
    *,
    task: str = "classification",
    max_depth: int | None = 3,
    seed: int = 42,
) -> dict[str, object]:
    """Fit a CART tree; return in-sample predictions and score."""
    if task == "classification":
        estimator = DecisionTreeClassifier(max_depth=max_depth, random_state=seed)
    else:
        estimator = DecisionTreeRegressor(max_depth=max_depth, random_state=seed)
    return _fit_supervised(estimator, X, y, task)


def random_forest_fit_predict(
    X: ArrayLike,
    y: ArrayLike,
    *,
    task: str = "classification",
    n_estimators: int = 40,
    seed: int = 42,
) -> dict[str, object]:
    """Fit a random forest and return in-sample predictions and score."""
    if task == "classification":
        estimator = RandomForestClassifier(
            n_estimators=n_estimators, max_depth=4, random_state=seed
        )
    else:
        estimator = RandomForestRegressor(
            n_estimators=n_estimators, max_depth=4, random_state=seed
        )
    result = _fit_supervised(estimator, X, y, task)
    result["feature_importances"] = np.asarray(estimator.feature_importances_, dtype=float)
    return result


def gbdt_fit_predict(
    X: ArrayLike,
    y: ArrayLike,
    *,
    task: str = "classification",
    n_estimators: int = 30,
    seed: int = 42,
) -> dict[str, object]:
    """Fit histogram gradient boosting and return in-sample diagnostics."""
    if task == "classification":
        estimator = HistGradientBoostingClassifier(
            max_iter=n_estimators, max_depth=3, random_state=seed
        )
    else:
        estimator = HistGradientBoostingRegressor(
            max_iter=n_estimators, max_depth=3, random_state=seed
        )
    return _fit_supervised(estimator, X, y, task)


def xgboost_fit_predict(
    X: ArrayLike,
    y: ArrayLike,
    *,
    task: str = "classification",
    n_estimators: int = 30,
    seed: int = 42,
) -> dict[str, object]:
    """Fit XGBoost and return in-sample diagnostics."""
    if task == "classification":
        estimator = XGBClassifier(
            n_estimators=n_estimators,
            max_depth=2,
            learning_rate=0.1,
            objective="binary:logistic",
            eval_metric="logloss",
            random_state=seed,
            verbosity=0,
        )
    else:
        estimator = XGBRegressor(
            n_estimators=n_estimators,
            max_depth=2,
            learning_rate=0.1,
            objective="reg:squarederror",
            random_state=seed,
            verbosity=0,
        )
    return _fit_supervised(estimator, X, y, task)


def feedforward_nn_fit_predict(
    X: ArrayLike,
    y: ArrayLike,
    *,
    task: str = "classification",
    hidden_sizes: tuple[int, ...] = (8,),
    seed: int = 42,
) -> dict[str, object]:
    """Fit a compact multilayer perceptron; intended as a teaching baseline."""
    if task == "classification":
        estimator = MLPClassifier(
            hidden_layer_sizes=hidden_sizes,
            max_iter=1000,
            random_state=seed,
        )
    else:
        estimator = MLPRegressor(
            hidden_layer_sizes=hidden_sizes,
            max_iter=1000,
            random_state=seed,
        )
    return _fit_supervised(estimator, X, y, task)


def _sigmoid(values: NDArray[np.float64]) -> NDArray[np.float64]:
    return 1.0 / (1.0 + np.exp(-np.clip(values, -40.0, 40.0)))


def lstm_encode(
    sequences: ArrayLike,
    hidden_size: int = 4,
    seed: int = 42,
) -> NDArray[np.float64]:
    """Encode sequences through a directly callable NumPy LSTM cell.

    This compact implementation exposes the forget/input/output gates and the
    cell state for teaching. Weights are deterministic but untrained; use a
    dedicated deep-learning framework when the task requires learning a large
    sequence model.
    """
    array = np.asarray(sequences, dtype=float)
    if array.ndim == 2:
        array = array[None, ...]
    if array.ndim != 3 or array.shape[1] < 1 or array.shape[2] < 1:
        raise ValueError("sequences 形状应为 (batch, time, feature)")
    if not np.all(np.isfinite(array)):
        raise ValueError("sequences 含 NaN 或无穷值")
    if hidden_size < 1:
        raise ValueError("hidden_size 必须为正整数")
    rng = np.random.default_rng(seed)
    feature_size = array.shape[2]
    scale_x = 1.0 / np.sqrt(feature_size)
    scale_h = 1.0 / np.sqrt(hidden_size)
    weights_x = rng.normal(0.0, scale_x, size=(4 * hidden_size, feature_size))
    weights_h = rng.normal(0.0, scale_h, size=(4 * hidden_size, hidden_size))
    bias = np.zeros(4 * hidden_size, dtype=float)
    hidden = np.zeros((array.shape[0], hidden_size), dtype=float)
    cell = np.zeros_like(hidden)
    for time_index in range(array.shape[1]):
        gates = (
            array[:, time_index, :] @ weights_x.T
            + hidden @ weights_h.T
            + bias
        )
        input_gate, forget_gate, output_gate, candidate = np.split(
            gates, 4, axis=1
        )
        input_gate = _sigmoid(input_gate)
        forget_gate = _sigmoid(forget_gate)
        output_gate = _sigmoid(output_gate)
        candidate = np.tanh(candidate)
        cell = forget_gate * cell + input_gate * candidate
        hidden = output_gate * np.tanh(cell)
    return hidden


def logistic_regression_fit_predict(
    X: ArrayLike,
    y: ArrayLike,
    *,
    seed: int = 42,
) -> dict[str, object]:
    """Fit L2-regularised logistic regression and return class predictions."""
    estimator = LogisticRegression(max_iter=500, random_state=seed)
    result = _fit_supervised(estimator, X, y, "classification")
    result["probabilities"] = estimator.predict_proba(as_2d_float(X, "X"))
    return result


def naive_bayes_fit_predict(X: ArrayLike, y: ArrayLike) -> dict[str, object]:
    """Fit a Gaussian naive Bayes classifier."""
    return _fit_supervised(GaussianNB(), X, y, "classification")


def knn_fit_predict(
    X: ArrayLike,
    y: ArrayLike,
    *,
    n_neighbors: int = 3,
) -> dict[str, object]:
    """Fit a distance-based k-nearest-neighbour classifier."""
    if n_neighbors < 1:
        raise ValueError("n_neighbors 必须为正整数")
    return _fit_supervised(
        KNeighborsClassifier(n_neighbors=n_neighbors),
        X,
        y,
        "classification",
    )


def svm_fit_predict(
    X: ArrayLike,
    y: ArrayLike,
    *,
    kernel: str = "rbf",
    seed: int = 42,
) -> dict[str, object]:
    """Fit a support-vector machine classifier."""
    estimator = CalibratedClassifierCV(
        SVC(kernel=kernel, random_state=seed), cv=3, ensemble=False
    )
    result = _fit_supervised(estimator, X, y, "classification")
    result["probabilities"] = estimator.predict_proba(as_2d_float(X, "X"))
    return result


def kmeans_fit_predict(
    X: ArrayLike,
    n_clusters: int = 2,
    *,
    seed: int = 42,
) -> dict[str, object]:
    """Partition observations with Lloyd's K-means algorithm."""
    features = as_2d_float(X, "X")
    if n_clusters < 2 or n_clusters > features.shape[0]:
        raise ValueError("n_clusters 必须在 2 与样本数之间")
    estimator = KMeans(n_clusters=n_clusters, n_init=10, random_state=seed)
    labels = estimator.fit_predict(features)
    return {
        "labels": labels,
        "centers": np.asarray(estimator.cluster_centers_, dtype=float),
        "inertia": float(estimator.inertia_),
    }


def hierarchical_clustering(
    X: ArrayLike,
    n_clusters: int = 2,
    *,
    linkage: str = "ward",
) -> dict[str, object]:
    """Cluster observations with agglomerative hierarchical clustering."""
    features = as_2d_float(X, "X")
    if n_clusters < 1 or n_clusters > features.shape[0]:
        raise ValueError("n_clusters 必须在 1 与样本数之间")
    extras = {} if linkage == "ward" else {"metric": "euclidean"}
    estimator = AgglomerativeClustering(
        n_clusters=n_clusters, linkage=linkage, **extras
    )
    return {"labels": estimator.fit_predict(features), "linkage": linkage}


def gaussian_mixture_fit_predict(
    X: ArrayLike,
    n_components: int = 2,
    *,
    seed: int = 42,
) -> dict[str, object]:
    """Fit a Gaussian mixture model and return MAP component labels."""
    features = as_2d_float(X, "X")
    if n_components < 1 or n_components > features.shape[0]:
        raise ValueError("n_components 必须在 1 与样本数之间")
    estimator = GaussianMixture(
        n_components=n_components, random_state=seed, n_init=3
    )
    estimator.fit(features)
    return {
        "labels": estimator.predict(features),
        "means": np.asarray(estimator.means_, dtype=float),
        "bic": float(estimator.bic(features)),
    }


def fcm_fit_predict(
    X: ArrayLike,
    n_clusters: int = 2,
    *,
    fuzzy_index: float = 2.0,
    max_iter: int = 100,
    tolerance: float = 1e-6,
    seed: int = 42,
) -> dict[str, object]:
    """Fit fuzzy C-means and return memberships plus hard labels."""
    features = as_2d_float(X, "X")
    if n_clusters < 2 or n_clusters > features.shape[0]:
        raise ValueError("n_clusters 必须在 2 与样本数之间")
    if fuzzy_index <= 1:
        raise ValueError("fuzzy_index 必须大于 1")
    rng = np.random.default_rng(seed)
    centers = features[rng.choice(features.shape[0], n_clusters, replace=False)].copy()
    membership = np.zeros((features.shape[0], n_clusters), dtype=float)
    for _ in range(max_iter):
        distances = np.linalg.norm(
            features[:, None, :] - centers[None, :, :], axis=2
        )
        distances = np.maximum(distances, 1e-12)
        exponent = 2.0 / (fuzzy_index - 1.0)
        inverse = distances ** (-exponent)
        updated = inverse / inverse.sum(axis=1, keepdims=True)
        weights = updated**fuzzy_index
        new_centers = (weights.T @ features) / weights.sum(axis=0)[:, None]
        if np.max(np.abs(updated - membership)) < tolerance:
            membership = updated
            centers = new_centers
            break
        membership = updated
        centers = new_centers
    return {
        "memberships": membership,
        "labels": np.argmax(membership, axis=1),
        "centers": centers,
    }


def dbscan_fit_predict(
    X: ArrayLike,
    eps: float = 0.8,
    min_samples: int = 3,
) -> dict[str, object]:
    """Find density-connected groups; label -1 denotes noise."""
    features = as_2d_float(X, "X")
    if eps <= 0 or min_samples < 1:
        raise ValueError("eps 必须为正且 min_samples 至少为 1")
    labels = DBSCAN(eps=eps, min_samples=min_samples).fit_predict(features)
    unique = set(int(value) for value in labels) - {-1}
    return {"labels": labels, "n_clusters": len(unique), "n_noise": int(np.sum(labels == -1))}

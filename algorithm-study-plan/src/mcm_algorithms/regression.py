"""Regression and time-series algorithms (course items 13--20)."""

from __future__ import annotations

from typing import Any

import numpy as np
from numpy.typing import ArrayLike, NDArray
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import PolynomialFeatures
import statsmodels.api as sm

from ._utils import as_1d_float, as_2d_float


def _regression_summary(result: Any, X: ArrayLike, y: NDArray[np.float64]) -> dict[str, object]:
    prediction = np.asarray(result.predict(X), dtype=float).reshape(-1)
    return {
        "params": np.asarray(result.params, dtype=float),
        "predictions": prediction,
        "r2": float(result.rsquared),
        "aic": float(result.aic),
    }


def _confidence_bounds(interval: Any) -> tuple[NDArray[np.float64], NDArray[np.float64]]:
    """Normalise statsmodels' DataFrame/ndarray confidence intervals."""
    array = np.asarray(interval, dtype=float)
    if array.ndim == 1:
        array = array.reshape(-1, 2)
    return array[:, 0], array[:, 1]


def simple_linear_regression(x: ArrayLike, y: ArrayLike) -> dict[str, object]:
    """Fit y = intercept + slope * x by ordinary least squares."""
    features = as_1d_float(x, "x").reshape(-1, 1)
    target = as_1d_float(y, "y")
    if features.shape[0] != target.size or target.size < 3:
        raise ValueError("x 与 y 长度相同且至少需要 3 个观测")
    X = sm.add_constant(features, has_constant="add")
    result = sm.OLS(target, X).fit()
    summary = _regression_summary(result, X, target)
    summary["intercept"] = float(result.params[0])
    summary["slope"] = float(result.params[1])
    return summary


def multiple_linear_regression(X: ArrayLike, y: ArrayLike) -> dict[str, object]:
    """Fit a multiple linear regression with intercept and return OLS diagnostics."""
    features = as_2d_float(X, "X")
    target = as_1d_float(y, "y")
    if features.shape[0] != target.size or target.size <= features.shape[1]:
        raise ValueError("样本数必须大于解释变量数")
    augmented = sm.add_constant(features, has_constant="add")
    result = sm.OLS(target, augmented).fit()
    summary = _regression_summary(result, augmented, target)
    summary["base_features"] = features.shape[1]
    return summary


def polynomial_regression(
    x: ArrayLike,
    y: ArrayLike,
    degree: int = 2,
) -> dict[str, object]:
    """Fit a univariate polynomial model with deterministic inverse scaling."""
    features = as_1d_float(x, "x").reshape(-1, 1)
    target = as_1d_float(y, "y")
    if features.shape[0] != target.size:
        raise ValueError("x 与 y 长度必须相同")
    if degree < 1 or degree >= target.size:
        raise ValueError("degree 必须在 1 与样本数减 1 之间")
    model = make_pipeline(PolynomialFeatures(degree), LinearRegression())
    model.fit(features, target)
    prediction = np.asarray(model.predict(features), dtype=float)
    linear = model.named_steps["linearregression"]
    polynomial = model.named_steps["polynomialfeatures"]
    return {
        "coefficients": np.asarray(linear.coef_, dtype=float).reshape(-1),
        "intercept": float(linear.intercept_),
        "predictions": prediction,
        "r2": float(r2_score(target, prediction)),
        "powers": np.asarray(polynomial.powers_, dtype=int),
    }


def simple_moving_average(
    series: ArrayLike,
    window: int,
    horizon: int = 1,
) -> dict[str, object]:
    """Forecast by repeating the latest rolling mean."""
    values = as_1d_float(series, "series")
    if window < 1 or window > values.size:
        raise ValueError("window 必须在 1 与序列长度之间")
    if horizon < 1:
        raise ValueError("horizon 必须为正整数")
    fitted = np.full(values.size, np.nan, dtype=float)
    for index in range(window - 1, values.size):
        fitted[index] = values[index - window + 1 : index + 1].mean()
    forecast = np.repeat(fitted[-1], horizon)
    return {"fitted": fitted, "forecast": forecast, "last_level": float(fitted[-1])}


def exponential_smoothing(
    series: ArrayLike,
    alpha: float,
    horizon: int = 1,
) -> dict[str, object]:
    """Apply level-only exponential smoothing and repeat its final level."""
    values = as_1d_float(series, "series")
    if not 0 < alpha <= 1:
        raise ValueError("alpha 必须在 (0, 1] 内")
    if horizon < 1:
        raise ValueError("horizon 必须为正整数")
    fitted = np.empty(values.size, dtype=float)
    fitted[0] = values[0]
    for index in range(1, values.size):
        fitted[index] = alpha * values[index] + (1 - alpha) * fitted[index - 1]
    forecast = np.repeat(fitted[-1], horizon)
    return {"fitted": fitted, "forecast": forecast, "last_level": float(fitted[-1])}


def arima_forecast(
    series: ArrayLike,
    order: tuple[int, int, int] = (1, 0, 0),
    horizon: int = 1,
) -> dict[str, object]:
    """Fit ARIMA and return point forecasts with approximate 95% intervals."""
    values = as_1d_float(series, "series")
    if len(order) != 3 or any(part < 0 for part in order):
        raise ValueError("order 应为非负整数三元组 (p, d, q)")
    model = sm.tsa.ARIMA(values, order=order, trend="c")
    result = model.fit()
    forecast = result.get_forecast(steps=horizon)
    interval = forecast.conf_int(alpha=0.05)
    lower, upper = _confidence_bounds(interval)
    return {
        "forecast": np.asarray(forecast.predicted_mean, dtype=float),
        "lower": lower,
        "upper": upper,
        "aic": float(result.aic),
    }


def sarima_forecast(
    series: ArrayLike,
    order: tuple[int, int, int] = (1, 0, 0),
    seasonal_order: tuple[int, int, int, int] = (0, 0, 0, 0),
    horizon: int = 1,
) -> dict[str, object]:
    """Fit SARIMA through statsmodels SARIMAX and forecast future values."""
    values = as_1d_float(series, "series")
    if len(seasonal_order) != 4 or any(part < 0 for part in seasonal_order):
        raise ValueError("seasonal_order 应为非负四元组 (P, D, Q, s)")
    model = sm.tsa.SARIMAX(
        values,
        order=order,
        seasonal_order=seasonal_order,
        trend="c",
        enforce_stationarity=False,
        enforce_invertibility=False,
    )
    result = model.fit(disp=False)
    forecast = result.get_forecast(steps=horizon)
    interval = forecast.conf_int(alpha=0.05)
    lower, upper = _confidence_bounds(interval)
    return {
        "forecast": np.asarray(forecast.predicted_mean, dtype=float),
        "lower": lower,
        "upper": upper,
        "aic": float(result.aic),
    }


def gm11_forecast(series: ArrayLike, horizon: int = 1) -> dict[str, object]:
    """Fit and forecast a GM(1,1) grey model from a positive short series."""
    values = as_1d_float(series, "series")
    if values.size < 3:
        raise ValueError("GM(1,1) 至少需要 3 个观测")
    if np.any(values <= 0):
        raise ValueError("GM(1,1) 要求原始序列全部为正")
    if horizon < 1:
        raise ValueError("horizon 必须为正整数")
    cumulative = np.cumsum(values)
    background = 0.5 * (cumulative[:-1] + cumulative[1:])
    design = np.column_stack([-background, np.ones(values.size - 1)])
    a, b = np.linalg.lstsq(design, values[1:], rcond=None)[0]
    if abs(a) < 1e-12:
        raise RuntimeError("GM(1,1) 发展系数接近 0，请改用线性模型")
    k_fit = np.arange(0, values.size)
    k_forecast = np.arange(values.size, values.size + horizon)
    x1_fit = (values[0] - b / a) * np.exp(-a * k_fit) + b / a
    x1_forecast = (values[0] - b / a) * np.exp(-a * k_forecast) + b / a
    fitted = np.concatenate(([values[0]], np.diff(x1_fit)))
    previous = np.concatenate(([x1_fit[-1]], x1_forecast))
    forecast = np.diff(previous)
    return {
        "a": float(a),
        "b": float(b),
        "fitted": fitted,
        "forecast": forecast,
    }

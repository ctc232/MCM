"""Week 1: evaluation, optimisation, regression, trees and classifiers."""

from __future__ import annotations

import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from mcm_algorithms import (  # noqa: E402
    ahp,
    arima_forecast,
    critic_weight,
    decision_tree_fit_predict,
    dynamic_programming_knapsack,
    entropy_weight,
    exponential_smoothing,
    feedforward_nn_fit_predict,
    fuzzy_comprehensive_evaluation,
    gbdt_fit_predict,
    gm11_forecast,
    goal_program,
    gray_relational_analysis,
    integer_program,
    knn_fit_predict,
    linear_program,
    logistic_regression_fit_predict,
    lstm_encode,
    multiple_linear_regression,
    naive_bayes_fit_predict,
    nonlinear_program,
    pareto_front,
    polynomial_regression,
    random_forest_fit_predict,
    sarima_forecast,
    simple_linear_regression,
    simple_moving_average,
    svm_fit_predict,
    topsis,
    xgboost_fit_predict,
)


def run(*, quick: bool = False) -> dict[str, object]:
    """Run every function assigned to week 1."""
    evaluation = [
        [90, 4, 8],
        [80, 3, 6],
        [70, 2, 9],
        [95, 5, 5],
    ]
    direction = [True, False, True]
    time_series = [12.0, 14.0, 13.0, 16.0, 18.0, 17.0, 20.0, 21.0, 23.0, 22.0, 25.0, 27.0]
    seasonal_series = [10, 14, 11, 15, 12, 16, 13, 17, 14, 18, 15, 19, 16, 20]
    regression_x = np.arange(8, dtype=float)
    regression_y = 2.0 + 1.5 * regression_x + np.array([0.1, -0.1, 0.2, -0.2, 0.0, 0.1, -0.1, 0.0])
    classification_X = [
        [0, 0], [0, 1], [1, 0], [1, 1], [2, 0], [2, 1],
        [4, 3], [4, 4], [5, 3], [5, 4], [6, 3], [6, 4],
    ]
    classification_y = [0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1]
    nsga_population = 8 if quick else 20
    nsga_generations = 3 if quick else 10
    tree_estimators = 15 if quick else 40
    return {
        "01_ahp": ahp([[1, 2, 6], [0.5, 1, 3], [1 / 6, 1 / 3, 1]]),
        "02_entropy_weight": entropy_weight(evaluation, direction),
        "03_critic_weight": critic_weight(evaluation, direction),
        "04_topsis": topsis(evaluation, benefit=direction),
        "05_gray_relational": gray_relational_analysis(
            [1, 1, 1], [[1, 0.8, 0.9], [0.7, 1, 0.6]]
        ),
        "06_fuzzy_evaluation": fuzzy_comprehensive_evaluation(
            [0.5, 0.3, 0.2],
            [[0.7, 0.2, 0.1], [0.1, 0.8, 0.1], [0, 0.3, 0.7]],
        ),
        "07_linear_program": linear_program(
            [5, 3], A_ub=[[7, 10]], b_ub=[42], bounds=[(0, None), (0, None)], maximize=True
        ),
        "08_integer_program": integer_program(
            [4, 5], A_ub=[[1, 2]], b_ub=[6], binary=True, maximize=True
        ),
        "09_nonlinear_program": nonlinear_program(
            lambda x: (x[0] - 1) ** 2 + (x[1] + 2) ** 2,
            [0, 0],
            bounds=[(-3, 3), (-3, 3)],
        ),
        "10_multiobjective": pareto_front(
            [[1, 5], [2, 3], [3, 4], [4, 2], [2, 4]], minimize=True
        ),
        "11_goal_program": goal_program(
            [[1, 1], [1, -1]], [10, 2], x_bounds=[(0, None), (0, None)]
        ),
        "12_dynamic_programming": dynamic_programming_knapsack(
            [60, 100, 120], [10, 20, 30], 50
        ),
        "13_simple_regression": simple_linear_regression(regression_x, regression_y),
        "14_multiple_regression": multiple_linear_regression(
            np.column_stack([regression_x, regression_x**2]), regression_y
        ),
        "15_polynomial_regression": polynomial_regression(regression_x, regression_y, degree=2),
        "16_moving_average": simple_moving_average(time_series, window=3, horizon=2),
        "17_exponential_smoothing": exponential_smoothing(time_series, alpha=0.4, horizon=2),
        "18_arima": arima_forecast(time_series, order=(1, 0, 0), horizon=2),
        "19_sarima": sarima_forecast(
            seasonal_series, order=(0, 0, 0), seasonal_order=(0, 0, 0, 2), horizon=2
        ),
        "20_gm11": gm11_forecast([12, 15, 19, 24, 30], horizon=2),
        "21_decision_tree": decision_tree_fit_predict(classification_X, classification_y),
        "22_random_forest": random_forest_fit_predict(
            classification_X, classification_y, n_estimators=tree_estimators
        ),
        "23_gbdt": gbdt_fit_predict(
            classification_X, classification_y, n_estimators=tree_estimators
        ),
        "24_xgboost": xgboost_fit_predict(
            classification_X, classification_y, n_estimators=tree_estimators
        ),
        "25_feedforward_nn": feedforward_nn_fit_predict(
            classification_X,
            classification_y,
            hidden_sizes=(8,) if quick else (12, 6),
            seed=42,
        ),
        "26_lstm_encode": lstm_encode(
            np.array([[[0.1], [0.2], [0.3]], [[0.3], [0.2], [0.1]]]),
            hidden_size=4,
            seed=42,
        ),
        "34_logistic_regression": logistic_regression_fit_predict(
            classification_X, classification_y
        ),
        "35_naive_bayes": naive_bayes_fit_predict(classification_X, classification_y),
        "36_knn": knn_fit_predict(classification_X, classification_y, n_neighbors=3),
        "37_svm": svm_fit_predict(classification_X, classification_y),
        "_parameters": {
            "quick": quick,
            "nsga_population": nsga_population,
            "nsga_generations": nsga_generations,
        },
    }


if __name__ == "__main__":
    print(sorted(run(quick=True)))

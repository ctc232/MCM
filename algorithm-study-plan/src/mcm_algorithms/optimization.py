"""Optimisation algorithms (course items 07--12)."""

from __future__ import annotations

from collections.abc import Callable
from math import inf
from typing import Any

import numpy as np
from numpy.typing import ArrayLike, NDArray
from scipy.optimize import Bounds, LinearConstraint, linprog, milp, minimize

from ._utils import as_1d_float, as_2d_float


def _bounds_arrays(bounds: Any, n_variables: int) -> tuple[NDArray[np.float64], NDArray[np.float64]]:
    if bounds is None:
        return np.full(n_variables, -np.inf), np.full(n_variables, np.inf)
    if isinstance(bounds, tuple) and len(bounds) == 2 and np.isscalar(bounds[0]):
        return (
            np.full(n_variables, float(bounds[0])),
            np.full(n_variables, float(bounds[1])),
        )
    if len(bounds) != n_variables:
        raise ValueError(f"bounds 长度应为 {n_variables}")
    lower = np.array([-np.inf if item[0] is None else item[0] for item in bounds], dtype=float)
    upper = np.array([np.inf if item[1] is None else item[1] for item in bounds], dtype=float)
    if np.any(lower > upper):
        raise ValueError("bounds 中存在下界大于上界")
    return lower, upper


def linear_program(
    objective: ArrayLike,
    A_ub: ArrayLike | None = None,
    b_ub: ArrayLike | None = None,
    A_eq: ArrayLike | None = None,
    b_eq: ArrayLike | None = None,
    bounds: Any = None,
    *,
    maximize: bool = False,
) -> dict[str, object]:
    """Solve a continuous linear programme using SciPy's HiGHS backend."""
    c = as_1d_float(objective, "objective")
    sign = -1.0 if maximize else 1.0
    result = linprog(
        sign * c,
        A_ub=None if A_ub is None else as_2d_float(A_ub, "A_ub"),
        b_ub=None if b_ub is None else as_1d_float(b_ub, "b_ub"),
        A_eq=None if A_eq is None else as_2d_float(A_eq, "A_eq"),
        b_eq=None if b_eq is None else as_1d_float(b_eq, "b_eq"),
        bounds=bounds,
        method="highs",
    )
    if not result.success:
        raise RuntimeError(f"线性规划求解失败：{result.message}")
    return {
        "x": result.x,
        "objective": float(sign * result.fun),
        "status": result.message,
    }


def integer_program(
    objective: ArrayLike,
    A_ub: ArrayLike | None = None,
    b_ub: ArrayLike | None = None,
    A_eq: ArrayLike | None = None,
    b_eq: ArrayLike | None = None,
    bounds: Any = None,
    *,
    binary: bool = False,
    maximize: bool = False,
) -> dict[str, object]:
    """Solve a mixed-integer linear programme with every variable integral."""
    c = as_1d_float(objective, "objective")
    n = c.size
    if binary:
        lower = np.zeros(n)
        upper = np.ones(n)
    else:
        lower, upper = _bounds_arrays(bounds, n)
    constraints = []
    if A_ub is not None or b_ub is not None:
        if A_ub is None or b_ub is None:
            raise ValueError("A_ub 与 b_ub 必须同时给出")
        constraints.append(
            LinearConstraint(as_2d_float(A_ub, "A_ub"), -np.inf, as_1d_float(b_ub, "b_ub"))
        )
    if A_eq is not None or b_eq is not None:
        if A_eq is None or b_eq is None:
            raise ValueError("A_eq 与 b_eq 必须同时给出")
        rhs = as_1d_float(b_eq, "b_eq")
        constraints.append(LinearConstraint(as_2d_float(A_eq, "A_eq"), rhs, rhs))
    sign = -1.0 if maximize else 1.0
    result = milp(
        c=sign * c,
        integrality=np.ones(n),
        bounds=Bounds(lower, upper),
        constraints=constraints,
    )
    if not result.success:
        raise RuntimeError(f"整数规划求解失败：{result.message}")
    return {"x": result.x, "objective": float(sign * result.fun), "status": result.message}


def nonlinear_program(
    function: Callable[[NDArray[np.float64]], float],
    x0: ArrayLike,
    bounds: Any = None,
    constraints: Any = (),
    method: str | None = None,
) -> dict[str, object]:
    """Minimise a smooth nonlinear objective with SciPy."""
    initial = as_1d_float(x0, "x0")
    result = minimize(
        function,
        initial,
        method=method,
        bounds=bounds,
        constraints=constraints,
        options={"maxiter": 500},
    )
    if not result.success:
        raise RuntimeError(f"非线性规划求解失败：{result.message}")
    return {
        "x": result.x,
        "objective": float(result.fun),
        "iterations": int(result.nit),
        "status": result.message,
    }


def quadratic_program(
    P: ArrayLike,
    q: ArrayLike,
    A_ub: ArrayLike | None = None,
    b_ub: ArrayLike | None = None,
    A_eq: ArrayLike | None = None,
    b_eq: ArrayLike | None = None,
    bounds: Any = None,
) -> dict[str, object]:
    """Solve a convex quadratic programme through the CVXPY interface."""
    import cvxpy as cp

    quadratic = as_2d_float(P, "P")
    linear = as_1d_float(q, "q")
    if quadratic.shape != (linear.size, linear.size):
        raise ValueError("P 必须与 q 的维度一致")
    x = cp.Variable(linear.size)
    objective = 0.5 * cp.quad_form(x, cp.psd_wrap(quadratic)) + linear @ x
    constraints = []
    if A_ub is not None:
        constraints.append(as_2d_float(A_ub, "A_ub") @ x <= as_1d_float(b_ub, "b_ub"))
    if A_eq is not None:
        constraints.append(as_2d_float(A_eq, "A_eq") @ x == as_1d_float(b_eq, "b_eq"))
    if bounds is not None:
        lower, upper = _bounds_arrays(bounds, linear.size)
        finite_lower = np.isfinite(lower)
        finite_upper = np.isfinite(upper)
        if np.any(finite_lower):
            constraints.append(x[np.arange(linear.size)[finite_lower]] >= lower[finite_lower])
        if np.any(finite_upper):
            constraints.append(x[np.arange(linear.size)[finite_upper]] <= upper[finite_upper])
    problem = cp.Problem(cp.Minimize(objective), constraints)
    problem.solve()
    if problem.status not in {cp.OPTIMAL, cp.OPTIMAL_INACCURATE} or x.value is None:
        raise RuntimeError(f"二次规划求解失败：{problem.status}")
    return {"x": np.asarray(x.value).reshape(-1), "objective": float(problem.value), "status": problem.status}


def nsga2_minimize(
    objective: Callable[[NDArray[np.float64]], ArrayLike],
    bounds: ArrayLike,
    *,
    pop_size: int = 20,
    generations: int = 10,
    seed: int = 42,
) -> dict[str, object]:
    """Run NSGA-II for a vector-valued minimisation objective in a box."""
    from pymoo.algorithms.moo.nsga2 import NSGA2
    from pymoo.core.problem import Problem
    from pymoo.optimize import minimize as pymoo_minimize

    box = as_2d_float(bounds, "bounds")
    if box.shape[1] != 2 or box.shape[0] < 1:
        raise ValueError("bounds 每行应是 (下界, 上界)")
    lower = box[:, 0]
    upper = box[:, 1]
    if np.any(lower > upper):
        raise ValueError("bounds 中存在下界大于上界")
    probe = np.asarray(objective(lower), dtype=float).reshape(-1)

    class CallableProblem(Problem):
        def __init__(self) -> None:
            super().__init__(n_var=box.shape[0], n_obj=probe.size, xl=lower, xu=upper)

        def _evaluate(self, x: NDArray[np.float64], out: dict[str, Any], *args: Any, **kwargs: Any) -> None:
            out["F"] = np.vstack([np.asarray(objective(row), dtype=float) for row in x])

    result = pymoo_minimize(
        CallableProblem(),
        NSGA2(pop_size=max(int(pop_size), 4)),
        ("n_gen", max(int(generations), 1)),
        seed=int(seed),
        verbose=False,
    )
    if result.X is None or result.F is None:
        raise RuntimeError("NSGA-II 未返回可行解")
    return {"x": result.X, "objective": result.F, "population_size": len(result.F)}


def pareto_front(
    objectives: ArrayLike,
    *,
    minimize: bool | ArrayLike = True,
) -> dict[str, object]:
    """Return the non-dominated subset of an existing objective-value set."""
    points = as_2d_float(objectives, "objectives")
    if np.isscalar(minimize):
        sense = np.full(points.shape[1], bool(minimize))
    else:
        sense = np.asarray(minimize, dtype=bool).reshape(-1)
        if sense.size != points.shape[1]:
            raise ValueError("minimize 长度必须等于目标数")
    oriented = points.copy()
    oriented[:, ~sense] *= -1.0
    keep = []
    for i in range(points.shape[0]):
        dominated = False
        for j in range(points.shape[0]):
            if i == j:
                continue
            weak = np.all(oriented[j] <= oriented[i])
            strict = np.any(oriented[j] < oriented[i])
            if weak and strict:
                dominated = True
                break
        if not dominated:
            keep.append(i)
    kept = np.array(keep, dtype=int)
    return {
        "indices": kept,
        "objectives": points[kept],
        "mask": np.isin(np.arange(points.shape[0]), kept),
    }


def goal_program(
    coefficients: ArrayLike,
    target: ArrayLike,
    weights: ArrayLike | None = None,
    x_bounds: Any = None,
) -> dict[str, object]:
    """Minimise weighted absolute deviations from linear goals."""
    A = as_2d_float(coefficients, "coefficients")
    goals = as_1d_float(target, "target")
    if A.shape[0] != goals.size:
        raise ValueError("coefficients 的行数必须等于 target 的长度")
    n_x = A.shape[1]
    n_goals = goals.size
    goal_weights = np.ones(n_goals) if weights is None else as_1d_float(weights, "weights")
    if goal_weights.size != n_goals or np.any(goal_weights < 0):
        raise ValueError("weights 必须非负且与目标数相同")
    objective = np.concatenate([np.zeros(n_x), goal_weights, goal_weights])
    equality = np.hstack([A, np.eye(n_goals), -np.eye(n_goals)])
    lower_x, upper_x = _bounds_arrays(x_bounds, n_x)
    solver_bounds = list(zip(lower_x, upper_x, strict=True)) + [(0, None)] * (2 * n_goals)
    result = linprog(
        objective,
        A_eq=equality,
        b_eq=goals,
        bounds=solver_bounds,
        method="highs",
    )
    if not result.success:
        raise RuntimeError(f"目标规划求解失败：{result.message}")
    return {
        "x": result.x[:n_x],
        "deviations": result.x[n_x:],
        "objective": float(result.fun),
    }


def dynamic_programming_knapsack(
    values: ArrayLike,
    weights: ArrayLike,
    capacity: int,
) -> dict[str, object]:
    """Solve the 0--1 knapsack DP recurrence and recover the selected items."""
    value_array = as_1d_float(values, "values")
    weight_array = as_1d_float(weights, "weights")
    if value_array.size != weight_array.size:
        raise ValueError("values 与 weights 长度必须相同")
    if capacity < 0 or np.any(weight_array < 0) or np.any(weight_array != np.floor(weight_array)):
        raise ValueError("capacity 与重量必须为非负整数")
    capacity = int(capacity)
    int_weights = weight_array.astype(int)
    table = np.zeros((value_array.size + 1, capacity + 1), dtype=float)
    for i in range(1, value_array.size + 1):
        for c in range(capacity + 1):
            table[i, c] = table[i - 1, c]
            w = int_weights[i - 1]
            if w <= c:
                table[i, c] = max(table[i, c], table[i - 1, c - w] + value_array[i - 1])
    selected: list[int] = []
    remaining = capacity
    for i in range(value_array.size, 0, -1):
        if table[i, remaining] != table[i - 1, remaining]:
            selected.append(i)
            remaining -= int_weights[i - 1]
    selected.reverse()
    return {
        "value": float(table[-1, -1]),
        "selected_items": selected,
        "table_shape": table.shape,
    }

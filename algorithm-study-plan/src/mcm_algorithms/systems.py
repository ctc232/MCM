"""Discrete, continuous and stochastic system algorithms (course items 27--33)."""

from __future__ import annotations

from collections.abc import Callable

import numpy as np
from numpy.typing import ArrayLike, NDArray
from scipy.integrate import solve_ivp

from ._utils import as_1d_float, as_2d_float, check_probability_rows


def difference_equation(
    initial: ArrayLike | float,
    increment: Callable[[NDArray[np.float64], int], ArrayLike] | ArrayLike,
    steps: int,
) -> NDArray[np.float64]:
    """Iterate x[t+1] = x[t] + increment(x[t], t) from a given initial state."""
    if steps < 0:
        raise ValueError("steps 必须为非负整数")
    if np.isscalar(initial):
        state = np.array([float(initial)])
    else:
        state = np.asarray(initial, dtype=float).reshape(-1)
    trajectory = [state.copy()]
    for step in range(steps):
        if callable(increment):
            delta = np.asarray(increment(state, step), dtype=float).reshape(-1)
        else:
            delta = np.asarray(increment, dtype=float).reshape(-1)
        if delta.size == 1:
            delta = np.repeat(delta, state.size)
        if delta.size != state.size:
            raise ValueError("increment 的维度必须与状态一致")
        state = state + delta
        trajectory.append(state.copy())
    return np.vstack(trajectory)


def ode_model(
    rhs: Callable[[float, NDArray[np.float64]], ArrayLike],
    y0: ArrayLike,
    t_span: tuple[float, float],
    *,
    t_eval: ArrayLike | None = None,
) -> dict[str, NDArray[np.float64]]:
    """Integrate an autonomous or non-autonomous ODE system with adaptive RK."""
    initial = as_1d_float(y0, "y0")
    if len(t_span) != 2 or t_span[0] >= t_span[1]:
        raise ValueError("t_span 必须满足起点小于终点")
    result = solve_ivp(
        rhs,
        t_span,
        initial,
        t_eval=None if t_eval is None else as_1d_float(t_eval, "t_eval"),
        method="RK45",
        rtol=1e-7,
        atol=1e-9,
    )
    if not result.success:
        raise RuntimeError(f"ODE 求解失败：{result.message}")
    return {"t": result.t, "y": result.y, "success": np.array([True])}


def malthus_model(
    growth_rate: float,
    initial: float,
    times: ArrayLike,
) -> NDArray[np.float64]:
    """Evaluate N(t) = N(0) exp(rt)."""
    step = as_1d_float(times, "times")
    if initial <= 0:
        raise ValueError("initial 必须为正")
    return float(initial) * np.exp(float(growth_rate) * step)


def logistic_model(
    growth_rate: float,
    capacity: float,
    initial: float,
    times: ArrayLike,
) -> NDArray[np.float64]:
    """Evaluate the closed-form solution of dN/dt = r N (1 - N/K)."""
    step = as_1d_float(times, "times")
    if initial <= 0 or capacity <= 0 or initial >= capacity:
        raise ValueError("要求 0 < initial < capacity")
    r = float(growth_rate)
    K = float(capacity)
    ratio = (K - float(initial)) / float(initial)
    return K / (1.0 + ratio * np.exp(-r * step))


def lotka_volterra(
    initial: tuple[float, float],
    parameters: tuple[float, float, float, float],
    times: ArrayLike,
) -> dict[str, NDArray[np.float64]]:
    """Integrate the predator-prey equations (alpha, beta, delta, gamma)."""
    prey0, predator0 = initial
    alpha, beta, delta, gamma = parameters
    step = as_1d_float(times, "times")
    if prey0 < 0 or predator0 < 0:
        raise ValueError("初始种群必须非负")

    def rhs(_t: float, state: NDArray[np.float64]) -> NDArray[np.float64]:
        prey, predator = state
        return np.array(
            [
                alpha * prey - beta * prey * predator,
                delta * prey * predator - gamma * predator,
            ]
        )

    solution = solve_ivp(rhs, (float(step[0]), float(step[-1])), [prey0, predator0], t_eval=step)
    if not solution.success:
        raise RuntimeError(f"Lotka--Volterra 求解失败：{solution.message}")
    return {"t": solution.t, "prey": solution.y[0], "predator": solution.y[1]}


def sir_model(
    initial: tuple[float, float, float],
    beta: float,
    gamma: float,
    times: ArrayLike,
) -> dict[str, NDArray[np.float64]]:
    """Integrate the closed-population SIR compartment equations."""
    susceptible0, infected0, recovered0 = initial
    step = as_1d_float(times, "times")
    if min(initial) < 0 or sum(initial) <= 0:
        raise ValueError("初始仓室必须非负且总人口为正")
    population = sum(initial)

    def rhs(_t: float, state: NDArray[np.float64]) -> NDArray[np.float64]:
        susceptible, infected, _recovered = state
        infection = beta * susceptible * infected / population
        recovery = gamma * infected
        return np.array([-infection, infection - recovery, recovery])

    solution = solve_ivp(
        rhs,
        (float(step[0]), float(step[-1])),
        [susceptible0, infected0, recovered0],
        t_eval=step,
    )
    if not solution.success:
        raise RuntimeError(f"SIR 求解失败：{solution.message}")
    return {
        "t": solution.t,
        "S": solution.y[0],
        "I": solution.y[1],
        "R": solution.y[2],
    }


def markov_chain(
    transition: ArrayLike,
    initial: ArrayLike,
    steps: int,
) -> dict[str, NDArray[np.float64]]:
    """Propagate a row-stochastic Markov chain and return every state distribution."""
    matrix = check_probability_rows(transition, "transition")
    if matrix.shape[0] != matrix.shape[1]:
        raise ValueError("transition 必须为方阵")
    distribution = as_1d_float(initial, "initial")
    if distribution.size != matrix.shape[0] or np.any(distribution < 0):
        raise ValueError("initial 必须为非负且长度等于状态数")
    if not np.isclose(distribution.sum(), 1.0):
        raise ValueError("initial 的分布之和必须为 1")
    if steps < 0:
        raise ValueError("steps 必须非负")
    history = [distribution.copy()]
    for _ in range(steps):
        distribution = distribution @ matrix
        history.append(distribution.copy())
    return {"distribution": distribution, "history": np.vstack(history)}

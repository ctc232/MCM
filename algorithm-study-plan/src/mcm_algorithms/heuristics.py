"""Heuristic optimisation algorithms (course items 67--72)."""

from __future__ import annotations

from collections.abc import Callable

import numpy as np
from numpy.typing import ArrayLike, NDArray
from scipy.optimize import differential_evolution as scipy_differential_evolution

from ._utils import as_2d_float


def _box(bounds: ArrayLike) -> tuple[NDArray[np.float64], NDArray[np.float64]]:
    array = as_2d_float(bounds, "bounds")
    if array.shape[1] != 2 or array.shape[0] < 1 or np.any(array[:, 0] > array[:, 1]):
        raise ValueError("bounds 每行必须是有效的 (下界, 上界)")
    return array[:, 0], array[:, 1]


def genetic_algorithm(
    fitness: Callable[[NDArray[np.float64]], float],
    bounds: ArrayLike,
    *,
    population_size: int = 30,
    generations: int = 40,
    crossover_rate: float = 0.8,
    mutation_rate: float = 0.15,
    seed: int = 42,
) -> dict[str, object]:
    """Minimise a bounded objective with real-coded tournament GA."""
    lower, upper = _box(bounds)
    if population_size < 4 or generations < 1:
        raise ValueError("population_size 至少为 4，generations 至少为 1")
    if not 0 <= crossover_rate <= 1 or not 0 <= mutation_rate <= 1:
        raise ValueError("crossover_rate 与 mutation_rate 必须在 [0, 1] 内")
    rng = np.random.default_rng(seed)
    population = rng.uniform(lower, upper, size=(population_size, lower.size))
    scores = np.array([fitness(candidate) for candidate in population], dtype=float)
    for _ in range(generations):
        parents = []
        for _row in range(population_size):
            candidates = rng.choice(population_size, size=3, replace=False)
            parents.append(population[candidates[np.argmin(scores[candidates])]])
        parents_array = np.vstack(parents)
        children = parents_array.copy()
        for index in range(0, population_size - 1, 2):
            if rng.random() < crossover_rate:
                mix = rng.random(lower.size)
                left = mix * parents_array[index] + (1 - mix) * parents_array[index + 1]
                right = mix * parents_array[index + 1] + (1 - mix) * parents_array[index]
                children[index], children[index + 1] = left, right
        mask = rng.random(children.shape) < mutation_rate
        scale = 0.1 * (upper - lower)
        noise = rng.normal(0.0, 1.0, size=children.shape) * scale * mask
        children = np.clip(children + noise, lower, upper)
        child_scores = np.array([fitness(candidate) for candidate in children])
        combined = np.vstack([population, children])
        combined_scores = np.concatenate([scores, child_scores])
        best_indices = np.argsort(combined_scores)[:population_size]
        population = combined[best_indices]
        scores = combined_scores[best_indices]
    best = int(np.argmin(scores))
    return {"x": population[best], "objective": float(scores[best]), "generations": generations}


def particle_swarm(
    fitness: Callable[[NDArray[np.float64]], float],
    bounds: ArrayLike,
    *,
    particles: int = 25,
    iterations: int = 40,
    seed: int = 42,
) -> dict[str, object]:
    """Minimise a bounded objective with inertia-weight PSO."""
    lower, upper = _box(bounds)
    if particles < 2 or iterations < 1:
        raise ValueError("particles 至少为 2，iterations 至少为 1")
    rng = np.random.default_rng(seed)
    width = upper - lower
    position = rng.uniform(lower, upper, size=(particles, lower.size))
    velocity = rng.uniform(-0.1, 0.1, size=position.shape) * width
    personal_best = position.copy()
    personal_score = np.array([fitness(candidate) for candidate in position])
    best_index = int(np.argmin(personal_score))
    global_best = personal_best[best_index].copy()
    global_score = float(personal_score[best_index])
    for iteration in range(iterations):
        inertia = 0.9 - 0.5 * iteration / max(iterations - 1, 1)
        velocity = (
            inertia * velocity
            + 1.5 * rng.random(position.shape) * (personal_best - position)
            + 1.5 * rng.random(position.shape) * (global_best - position)
        )
        position = np.clip(position + velocity, lower, upper)
        velocity = np.clip(velocity, -0.2 * width, 0.2 * width)
        scores = np.array([fitness(candidate) for candidate in position])
        improved = scores < personal_score
        personal_best[improved] = position[improved]
        personal_score[improved] = scores[improved]
        candidate_index = int(np.argmin(personal_score))
        if personal_score[candidate_index] < global_score:
            global_best = personal_best[candidate_index].copy()
            global_score = float(personal_score[candidate_index])
    return {"x": global_best, "objective": global_score, "iterations": iterations}


def differential_evolution_optimize(
    fitness: Callable[[NDArray[np.float64]], float],
    bounds: ArrayLike,
    *,
    population_size: int = 12,
    generations: int = 30,
    seed: int = 42,
) -> dict[str, object]:
    """Minimise a bounded objective with SciPy's differential evolution."""
    lower, upper = _box(bounds)
    result = scipy_differential_evolution(
        fitness,
        bounds=list(zip(lower, upper, strict=True)),
        popsize=max(1, int(population_size)),
        maxiter=max(1, int(generations)),
        seed=seed,
        polish=True,
    )
    if result.x is None or not np.all(np.isfinite(result.x)):
        raise RuntimeError(f"差分进化未获得可行解：{result.message}")
    return {
        "x": result.x,
        "objective": float(result.fun),
        "nfev": int(result.nfev),
        "converged": bool(result.success),
        "message": result.message,
    }


def simulated_annealing(
    fitness: Callable[[NDArray[np.float64]], float],
    x0: ArrayLike,
    bounds: ArrayLike,
    *,
    iterations: int = 1000,
    initial_temperature: float = 1.0,
    cooling_rate: float = 0.99,
    step_scale: float = 0.1,
    seed: int = 42,
) -> dict[str, object]:
    """Minimise a bounded objective with Gaussian simulated annealing."""
    lower, upper = _box(bounds)
    current = np.asarray(x0, dtype=float).reshape(-1)
    if current.size != lower.size:
        raise ValueError("x0 维度必须与 bounds 一致")
    if iterations < 1 or initial_temperature <= 0 or not 0 < cooling_rate <= 1:
        raise ValueError("迭代次数/温度必须为正，cooling_rate 在 (0, 1] 内")
    rng = np.random.default_rng(seed)
    current = np.clip(current, lower, upper)
    current_score = float(fitness(current))
    best = current.copy()
    best_score = current_score
    temperature = float(initial_temperature)
    accepted = 0
    for _ in range(iterations):
        proposal = np.clip(
            current + rng.normal(0.0, step_scale * (upper - lower)),
            lower,
            upper,
        )
        proposal_score = float(fitness(proposal))
        difference = proposal_score - current_score
        if difference <= 0 or rng.random() < np.exp(-difference / max(temperature, 1e-12)):
            current, current_score = proposal, proposal_score
            accepted += 1
            if current_score < best_score:
                best, best_score = current.copy(), current_score
        temperature *= cooling_rate
    return {
        "x": best,
        "objective": float(best_score),
        "accepted_moves": accepted,
    }


def ant_colony_tsp(
    distance_matrix: ArrayLike,
    *,
    ants: int = 20,
    iterations: int = 30,
    alpha: float = 1.0,
    beta: float = 2.0,
    evaporation: float = 0.3,
    seed: int = 42,
) -> dict[str, object]:
    """Approximate a closed TSP tour with Ant System pheromone updates."""
    distance = as_2d_float(distance_matrix, "distance_matrix")
    if distance.shape[0] != distance.shape[1] or distance.shape[0] < 2:
        raise ValueError("distance_matrix 必须为至少 2 阶方阵")
    if ants < 1 or iterations < 1 or alpha <= 0 or beta <= 0 or not 0 < evaporation < 1:
        raise ValueError("蚁群参数超出有效范围")
    n = distance.shape[0]
    rng = np.random.default_rng(seed)
    pheromone = np.full((n, n), 0.1)
    heuristic = 1.0 / np.maximum(distance, 1e-12)
    np.fill_diagonal(heuristic, 0.0)
    best_route = list(range(n))
    best_cost = float("inf")
    for _ in range(iterations):
        routes = []
        costs = []
        for _ant in range(ants):
            start = int(rng.integers(n))
            route = [start]
            unvisited = set(range(n)) - {start}
            while unvisited:
                current = route[-1]
                candidates = np.array(sorted(unvisited))
                weights = (pheromone[current, candidates] ** alpha) * (
                    heuristic[current, candidates] ** beta
                )
                probabilities = weights / weights.sum() if weights.sum() > 0 else np.full(candidates.size, 1 / candidates.size)
                nxt = int(rng.choice(candidates, p=probabilities))
                route.append(nxt)
                unvisited.remove(nxt)
            cost = float(
                sum(distance[route[i], route[(i + 1) % n]] for i in range(n))
            )
            routes.append(route)
            costs.append(cost)
            if cost < best_cost:
                best_cost, best_route = cost, route.copy()
        pheromone *= 1.0 - evaporation
        for route, cost in zip(routes, costs, strict=True):
            deposit = 1.0 / max(cost, 1e-12)
            for i in range(n):
                left, right = route[i], route[(i + 1) % n]
                pheromone[left, right] += deposit
                pheromone[right, left] += deposit
    return {"route": best_route, "cost": best_cost, "iterations": iterations}

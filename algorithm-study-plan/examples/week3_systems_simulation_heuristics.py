"""Week 3: dynamic systems, simulation, stochastic and heuristic algorithms."""

from __future__ import annotations

import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from mcm_algorithms import (  # noqa: E402
    agent_based_sir,
    ant_colony_tsp,
    bayesian_update,
    cellular_automaton,
    difference_equation,
    differential_evolution_optimize,
    discrete_event_queue_simulation,
    genetic_algorithm,
    logistic_model,
    lotka_volterra,
    malthus_model,
    markov_chain,
    mm1_queue,
    monte_carlo_simulation,
    nsga2_minimize,
    ode_model,
    particle_swarm,
    simulated_annealing,
    sir_model,
    weighted_least_squares,
)


def run(*, quick: bool = False) -> dict[str, object]:
    """Run every function assigned to week 3."""
    iterations = 12 if quick else 40
    generation_count = 10 if quick else 30
    time_grid = np.linspace(0.0, 4.0, 9)
    return {
        "27_difference_equation": difference_equation(
            [100.0], lambda state, _step: 0.1 * state, steps=6
        ),
        "28_ode": ode_model(
            lambda _t, state: [-0.2 * state[0]],
            [10.0],
            (0.0, 4.0),
            t_eval=time_grid,
        ),
        "29_malthus": malthus_model(0.18, 20.0, time_grid),
        "30_logistic": logistic_model(0.5, 100.0, 10.0, time_grid),
        "31_lotka_volterra": lotka_volterra(
            (10.0, 5.0), (1.1, 0.4, 0.1, 0.4), time_grid
        ),
        "32_sir": sir_model((990.0, 10.0, 0.0), beta=0.4, gamma=0.1, times=time_grid),
        "33_markov": markov_chain(
            [[0.9, 0.1], [0.2, 0.8]], initial=[1.0, 0.0], steps=8
        ),
        "61_bayesian_update": bayesian_update(successes=7, failures=3, prior_a=1, prior_b=1),
        "62_monte_carlo": monte_carlo_simulation(
            lambda rng: rng.normal(loc=100, scale=15),
            lambda values: np.mean(values),
            trials=500 if quick else 5000,
            seed=42,
        ),
        "63_mm1": mm1_queue(arrival_rate=4, service_rate=5),
        "64_discrete_event": discrete_event_queue_simulation(
            arrival_rate=4,
            service_rate=5,
            servers=1,
            max_arrivals=100 if quick else 500,
            seed=42,
        ),
        "65_cellular_automaton": cellular_automaton(
            [0, 0, 0, 1, 0, 0, 0, 0, 0], rule_number=30, steps=10
        ),
        "66_abm": agent_based_sir(
            population=50 if quick else 200,
            initial_infected=3,
            steps=10 if quick else 40,
            seed=42,
        ),
        "67_genetic_algorithm": genetic_algorithm(
            lambda x: float(np.sum((x - np.array([1.0, -0.5])) ** 2)),
            [[-2, 2], [-2, 2]],
            population_size=12 if quick else 30,
            generations=generation_count,
            seed=42,
        ),
        "68_particle_swarm": particle_swarm(
            lambda x: float(np.sum((x - np.array([1.0, -0.5])) ** 2)),
            [[-2, 2], [-2, 2]],
            particles=10 if quick else 25,
            iterations=iterations,
            seed=42,
        ),
        "69_differential_evolution": differential_evolution_optimize(
            lambda x: float(np.sum((x - np.array([1.0, -0.5])) ** 2)),
            [[-2, 2], [-2, 2]],
            population_size=6 if quick else 12,
            generations=10 if quick else 30,
            seed=42,
        ),
        "70_simulated_annealing": simulated_annealing(
            lambda x: float(np.sum((x - np.array([1.0, -0.5])) ** 2)),
            [0.0, 0.0],
            [[-2, 2], [-2, 2]],
            iterations=150 if quick else 1000,
            seed=42,
        ),
        "71_ant_colony": ant_colony_tsp(
            [[0, 2, 9, 10], [2, 0, 6, 4], [9, 6, 0, 8], [10, 4, 8, 0]],
            ants=5 if quick else 20,
            iterations=5 if quick else 30,
            seed=42,
        ),
        "72_nsga2": nsga2_minimize(
            lambda x: [x[0] ** 2, (x[0] - 1.0) ** 2],
            [[-2, 2]],
            pop_size=8 if quick else 20,
            generations=2 if quick else 10,
            seed=42,
        ),
        "73_weighted_least_squares": weighted_least_squares(
            [[0], [1], [2], [3], [4], [5]],
            [1.1, 2.9, 5.2, 6.8, 9.1, 11.0],
            [1, 1, 2, 2, 3, 3],
        ),
        "_parameters": {"quick": quick},
    }


if __name__ == "__main__":
    print(sorted(run(quick=True)))

"""Probability, queueing and system simulation (course items 61--66)."""

from __future__ import annotations

import heapq
from collections.abc import Callable
from typing import Any

import numpy as np
from numpy.typing import ArrayLike, NDArray


def bayesian_update(
    successes: int,
    failures: int,
    prior_a: float = 1.0,
    prior_b: float = 1.0,
) -> dict[str, float]:
    """Update a Beta(a, b) prior with Bernoulli trials."""
    if successes < 0 or failures < 0 or prior_a <= 0 or prior_b <= 0:
        raise ValueError("成功数、失败数非负，先验参数必须为正")
    posterior_a = float(prior_a + successes)
    posterior_b = float(prior_b + failures)
    return {
        "posterior_a": posterior_a,
        "posterior_b": posterior_b,
        "posterior_mean": posterior_a / (posterior_a + posterior_b),
        "posterior_sd": float(
            np.sqrt(
                posterior_a
                * posterior_b
                / ((posterior_a + posterior_b) ** 2 * (posterior_a + posterior_b + 1))
            )
        ),
    }


def monte_carlo_simulation(
    sampler: Callable[[np.random.Generator], float | ArrayLike],
    statistic: Callable[[NDArray[np.float64]], float | ArrayLike],
    *,
    trials: int = 1000,
    seed: int = 42,
) -> dict[str, object]:
    """Estimate a statistic by independently sampling a user-defined model."""
    if trials < 2:
        raise ValueError("trials 至少为 2")
    rng = np.random.default_rng(seed)
    samples = np.array([sampler(rng) for _ in range(trials)], dtype=float)
    values = np.asarray(statistic(samples), dtype=float)
    return {
        "estimate": float(values) if values.ndim == 0 else values,
        "trials": int(trials),
        "sample_mean": float(np.mean(samples)),
        "sample_sd": float(np.std(samples, ddof=1)),
    }


def monte_carlo_pi(*, trials: int = 10_000, seed: int = 42) -> dict[str, float]:
    """Estimate pi from uniform points in the unit square."""
    if trials < 1:
        raise ValueError("trials 必须为正")
    rng = np.random.default_rng(seed)
    points = rng.random((trials, 2))
    estimate = 4.0 * np.mean(np.sum(points**2, axis=1) <= 1.0)
    return {"estimate": float(estimate), "trials": float(trials)}


def mm1_queue(arrival_rate: float, service_rate: float) -> dict[str, float]:
    """Return steady-state M/M/1 metrics when arrival_rate < service_rate."""
    if arrival_rate < 0 or service_rate <= 0:
        raise ValueError("arrival_rate 非负，service_rate 必须为正")
    if arrival_rate >= service_rate:
        raise ValueError("系统不稳定：M/M/1 要求 arrival_rate < service_rate")
    rho = arrival_rate / service_rate
    return {
        "rho": float(rho),
        "L": float(rho / (1 - rho)),
        "Lq": float(rho**2 / (1 - rho)),
        "W": float(1 / (service_rate - arrival_rate)),
        "Wq": float(rho / (service_rate - arrival_rate)),
        "P0": float(1 - rho),
    }


def discrete_event_queue_simulation(
    arrival_rate: float,
    service_rate: float,
    *,
    servers: int = 1,
    max_arrivals: int = 200,
    seed: int = 42,
) -> dict[str, float]:
    """Simulate a multi-server FIFO queue using an exact next-available-server heap."""
    if arrival_rate <= 0 or service_rate <= 0 or servers < 1 or max_arrivals < 1:
        raise ValueError("rate、servers、max_arrivals 必须为正")
    rng = np.random.default_rng(seed)
    interarrival = rng.exponential(1.0 / arrival_rate, size=max_arrivals)
    service = rng.exponential(1.0 / service_rate, size=max_arrivals)
    arrival_times = np.cumsum(interarrival)
    available: list[float] = []
    waits = np.empty(max_arrivals, dtype=float)
    sojourns = np.empty(max_arrivals, dtype=float)
    for index, arrival in enumerate(arrival_times):
        if len(available) < servers:
            start = float(arrival)
        else:
            earliest = heapq.heappop(available)
            start = max(float(arrival), earliest)
        finish = start + float(service[index])
        heapq.heappush(available, finish)
        waits[index] = start - float(arrival)
        sojourns[index] = finish - float(arrival)
    return {
        "mean_wait": float(np.mean(waits)),
        "mean_sojourn": float(np.mean(sojourns)),
        "utilization": float(
            np.mean(waits > 0) if servers == 1 else min(1.0, arrival_rate / (servers * service_rate))
        ),
        "completed": float(max_arrivals),
        "simulation_end": float(arrival_times[-1] + np.max(sojourns)),
    }


def cellular_automaton(
    initial: ArrayLike,
    rule_number: int = 30,
    steps: int = 20,
) -> NDArray[np.uint8]:
    """Evolve a finite binary elementary cellular automaton with zero boundaries."""
    initial_state = np.asarray(initial, dtype=int).reshape(-1)
    if initial_state.size == 0 or np.any((initial_state != 0) & (initial_state != 1)):
        raise ValueError("initial 必须为非空 0/1 向量")
    if not 0 <= rule_number <= 255 or steps < 0:
        raise ValueError("rule_number 应在 [0, 255] 内，steps 非负")
    history = [initial_state.copy()]
    current = initial_state.copy()
    for _ in range(steps):
        padded = np.pad(current, 1, mode="constant")
        windows = np.column_stack(
            [padded[:-2], padded[1:-1], padded[2:]]
        )
        indices = windows @ np.array([4, 2, 1])
        next_state = ((rule_number >> indices) & 1).astype(np.uint8)
        history.append(next_state)
        current = next_state.astype(int)
    return np.vstack(history).astype(np.uint8)


def agent_based_sir(
    *,
    population: int = 200,
    initial_infected: int = 5,
    contacts_per_step: int = 4,
    transmission_probability: float = 0.08,
    recovery_probability: float = 0.12,
    steps: int = 40,
    seed: int = 42,
) -> dict[str, Any]:
    """Run a compact stochastic contact-network SIR agent-based model."""
    if population < 2 or not 1 <= initial_infected < population:
        raise ValueError("population 须至少为 2，感染人数须在 1 与 population-1 之间")
    if contacts_per_step < 0 or steps < 1:
        raise ValueError("contacts_per_step 与 steps 必须为非负/正")
    if not 0 <= transmission_probability <= 1 or not 0 <= recovery_probability <= 1:
        raise ValueError("传播率和恢复率必须在 [0, 1] 内")
    rng = np.random.default_rng(seed)
    # 0 = susceptible, 1 = infected, 2 = recovered
    states = np.zeros(population, dtype=np.uint8)
    states[rng.choice(population, initial_infected, replace=False)] = 1
    history = []
    for _ in range(steps + 1):
        counts = np.bincount(states, minlength=3)
        history.append({"susceptible": int(counts[0]), "infected": int(counts[1]), "recovered": int(counts[2])})
        infected = np.flatnonzero(states == 1)
        susceptible_set = set(np.flatnonzero(states == 0).tolist())
        newly_infected: set[int] = set()
        for agent in infected:
            if contacts_per_step == 0 or not susceptible_set:
                continue
            candidates = rng.choice(population, size=contacts_per_step, replace=False)
            for contact in candidates:
                if int(contact) in susceptible_set and rng.random() < transmission_probability:
                    newly_infected.add(int(contact))
        recovered = infected[rng.random(infected.size) < recovery_probability]
        states[recovered] = 2
        for agent in newly_infected:
            states[agent] = 1
    return {"history": history, "final_states": states}

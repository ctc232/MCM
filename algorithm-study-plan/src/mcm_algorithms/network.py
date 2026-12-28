"""Graph, routing and association algorithms (course items 52--60)."""

from __future__ import annotations

from itertools import combinations
from typing import Any

import networkx as nx
import numpy as np
from numpy.typing import ArrayLike, NDArray
from scipy.optimize import linprog

from ._utils import as_1d_float, as_2d_float


def _make_graph(
    graph: dict[Any, dict[Any, float]] | list[tuple[Any, ...]],
    *,
    directed: bool = False,
) -> nx.Graph:
    output: nx.Graph = nx.DiGraph() if directed else nx.Graph()
    if isinstance(graph, dict):
        for source, neighbours in graph.items():
            output.add_node(source)
            for target, weight in neighbours.items():
                output.add_edge(source, target, weight=float(weight))
    else:
        for edge in graph:
            if len(edge) == 2:
                source, target = edge
                weight = 1.0
            elif len(edge) == 3:
                source, target, weight = edge
            else:
                raise ValueError("边必须为 (u, v) 或 (u, v, weight)")
            output.add_edge(source, target, weight=float(weight))
    return output


def dijkstra(
    graph: dict[Any, dict[Any, float]] | list[tuple[Any, ...]],
    source: Any,
) -> dict[Any, Any]:
    """Compute non-negative single-source shortest paths with NetworkX Dijkstra."""
    output = _make_graph(graph)
    if source not in output:
        raise ValueError("source 不在图中")
    lengths = nx.single_source_dijkstra_path_length(output, source, weight="weight")
    paths = nx.single_source_dijkstra_path(output, source, weight="weight")
    return {"distances": dict(lengths), "paths": dict(paths)}


def floyd_warshall(
    graph: dict[Any, dict[Any, float]] | list[tuple[Any, ...]],
) -> dict[str, object]:
    """Compute all-pairs shortest paths and return a labelled distance matrix."""
    output = _make_graph(graph)
    nodes = list(output.nodes)
    matrix = nx.floyd_warshall_numpy(output, nodelist=nodes, weight="weight")
    return {"nodes": nodes, "distances": np.asarray(matrix, dtype=float)}


def mst_kruskal(
    edges: list[tuple[Any, Any, float]],
    n_nodes: int | None = None,
) -> dict[str, object]:
    """Build a minimum spanning forest by sorting edges and unioning components."""
    if not edges:
        return {"edges": [], "weight": 0.0}
    parent: dict[Any, Any] = {}
    rank: dict[Any, int] = {}

    def find(node: Any) -> Any:
        parent.setdefault(node, node)
        rank.setdefault(node, 0)
        if parent[node] != node:
            parent[node] = find(parent[node])
        return parent[node]

    def union(left: Any, right: Any) -> bool:
        left_root, right_root = find(left), find(right)
        if left_root == right_root:
            return False
        if rank[left_root] < rank[right_root]:
            left_root, right_root = right_root, left_root
        parent[right_root] = left_root
        if rank[left_root] == rank[right_root]:
            rank[left_root] += 1
        return True

    selected: list[tuple[Any, Any, float]] = []
    for source, target, weight in sorted(edges, key=lambda item: float(item[2])):
        if union(source, target):
            selected.append((source, target, float(weight)))
    if n_nodes is not None:
        for node in range(n_nodes):
            find(node)
    return {
        "edges": selected,
        "weight": float(sum(item[2] for item in selected)),
        "components": len({find(node) for node in parent}),
    }


def max_flow(
    graph: dict[Any, dict[Any, float]] | list[tuple[Any, Any, float]],
    source: Any,
    sink: Any,
) -> dict[str, object]:
    """Compute a directed maximum flow and return edge flow allocation."""
    output = _make_graph(graph, directed=True)
    if source not in output or sink not in output:
        raise ValueError("source 或 sink 不在图中")
    value, flows = nx.maximum_flow(output, source, sink, capacity="weight")
    return {"value": float(value), "flows": flows}


def min_cost_flow(
    edges: list[tuple[Any, Any, float, float]],
    supplies: dict[Any, float],
) -> dict[str, object]:
    """Solve a capacitated transportation-style flow as a network linear programme."""
    if not edges:
        return {"value": 0.0, "flows": [], "status": "empty"}
    nodes = sorted(
        set(supplies.keys())
        | {edge[0] for edge in edges}
        | {edge[1] for edge in edges},
        key=str,
    )
    index = {node: i for i, node in enumerate(nodes)}
    balance = np.array([supplies.get(node, 0.0) for node in nodes], dtype=float)
    if not np.isclose(balance.sum(), 0.0):
        raise ValueError("所有节点供给之和必须为 0")
    incidence = np.zeros((len(nodes), len(edges)), dtype=float)
    for column, (source, target, _capacity, _cost) in enumerate(edges):
        incidence[index[source], column] += 1.0
        incidence[index[target], column] -= 1.0
    costs = np.array([float(edge[3]) for edge in edges])
    capacities = np.array([float(edge[2]) for edge in edges])
    result = linprog(
        costs,
        A_eq=incidence[:-1, :],
        b_eq=balance[:-1],
        A_ub=np.eye(len(edges)),
        b_ub=capacities,
        bounds=(0, None),
        method="highs",
    )
    if not result.success:
        raise RuntimeError(f"最小费用流求解失败：{result.message}")
    return {
        "value": float(result.fun),
        "flows": [(edge, float(flow)) for edge, flow in zip(edges, result.x, strict=True)],
        "status": result.message,
    }


def tsp_dp(distance_matrix: ArrayLike, start: int = 0) -> dict[str, object]:
    """Solve a small symmetric or directed TSP by Held--Karp bitmask DP."""
    distance = as_2d_float(distance_matrix, "distance_matrix")
    n = distance.shape[0]
    if n < 1 or distance.shape[1] != n:
        raise ValueError("distance_matrix 必须为方阵")
    if not 0 <= start < n:
        raise ValueError("start 越界")
    if n > 18:
        raise ValueError("精确 Held--Karp 仅建议用于 18 个节点以内")
    if n == 1:
        return {"cost": 0.0, "route": [start]}
    dp = np.full((1 << n, n), np.inf)
    parent = np.full((1 << n, n), -1, dtype=int)
    dp[1 << start, start] = 0.0
    for mask in range(1 << n):
        if not (mask & (1 << start)):
            continue
        for current in range(n):
            if not (mask & (1 << current)) or not np.isfinite(dp[mask, current]):
                continue
            for nxt in range(n):
                if mask & (1 << nxt):
                    continue
                new_mask = mask | (1 << nxt)
                candidate = dp[mask, current] + distance[current, nxt]
                if candidate < dp[new_mask, nxt]:
                    dp[new_mask, nxt] = candidate
                    parent[new_mask, nxt] = current
    full = (1 << n) - 1
    last = int(np.argmin(dp[full] + distance[:, start]))
    cost = float(dp[full, last] + distance[last, start])
    route = [last]
    mask = full
    while last != start:
        previous = int(parent[mask, last])
        mask ^= 1 << last
        last = previous
        route.append(last)
    route.reverse()
    route.append(start)
    return {"cost": cost, "route": route}


def vrp_ortools(
    distance_matrix: ArrayLike,
    demands: ArrayLike,
    vehicle_capacities: ArrayLike,
    *,
    depot: int = 0,
    time_limit_seconds: float = 1.0,
) -> dict[str, object]:
    """Solve a capacitated vehicle-routing prototype with OR-Tools."""
    from ortools.constraint_solver import pywrapcp, routing_enums_pb2

    distance = as_2d_float(distance_matrix, "distance_matrix")
    demand_array = np.rint(as_1d_float(demands, "demands")).astype(int)
    capacity_array = np.rint(as_1d_float(vehicle_capacities, "vehicle_capacities")).astype(int)
    if distance.shape[0] != distance.shape[1] or demand_array.size != distance.shape[0]:
        raise ValueError("距离矩阵必须为方阵，且 demands 长度等于节点数")
    if np.any(demand_array < 0) or np.any(capacity_array <= 0):
        raise ValueError("需求必须非负，车辆容量必须为正")
    manager = pywrapcp.RoutingIndexManager(
        distance.shape[0], capacity_array.size, int(depot)
    )
    routing = pywrapcp.RoutingModel(manager)

    def distance_callback(from_index: int, to_index: int) -> int:
        from_node = manager.IndexToNode(from_index)
        to_node = manager.IndexToNode(to_index)
        return int(round(distance[from_node, to_node] * 1000))

    distance_callback_index = routing.RegisterTransitCallback(distance_callback)
    routing.SetArcCostEvaluatorOfAllVehicles(distance_callback_index)

    def demand_callback(from_index: int) -> int:
        return int(demand_array[manager.IndexToNode(from_index)])

    demand_callback_index = routing.RegisterUnaryTransitCallback(demand_callback)
    routing.AddDimensionWithVehicleCapacity(
        demand_callback_index,
        0,
        capacity_array.tolist(),
        True,
        "Capacity",
    )
    search_parameters = pywrapcp.DefaultRoutingSearchParameters()
    search_parameters.first_solution_strategy = (
        routing_enums_pb2.FirstSolutionStrategy.PATH_CHEAPEST_ARC
    )
    search_parameters.local_search_metaheuristic = (
        routing_enums_pb2.LocalSearchMetaheuristic.GUIDED_LOCAL_SEARCH
    )
    search_parameters.time_limit.FromMilliseconds(
        max(int(time_limit_seconds * 1000), 50)
    )
    solution = routing.SolveWithParameters(search_parameters)
    if solution is None:
        raise RuntimeError("VRP 在限定时间内未找到可行解")
    routes: list[list[int]] = []
    total_distance = 0.0
    for vehicle in range(capacity_array.size):
        route: list[int] = []
        index = routing.Start(vehicle)
        while not routing.IsEnd(index):
            route.append(manager.IndexToNode(index))
            previous = index
            index = solution.Value(routing.NextVar(index))
            total_distance += routing.GetArcCostForVehicle(previous, index, vehicle) / 1000.0
        route.append(manager.IndexToNode(index))
        routes.append(route)
    return {"routes": routes, "total_distance": float(total_distance)}


def complex_network_centrality(
    graph: dict[Any, dict[Any, float]] | list[tuple[Any, ...]],
    metric: str = "betweenness",
) -> dict[str, float]:
    """Compute a node-centrality ranking using NetworkX."""
    output = _make_graph(graph)
    metrics = {
        "degree": nx.degree_centrality,
        "betweenness": nx.betweenness_centrality,
        "closeness": nx.closeness_centrality,
        "eigenvector": nx.eigenvector_centrality_numpy,
    }
    if metric not in metrics:
        raise ValueError(f"metric 必须是 {sorted(metrics)} 之一")
    values = metrics[metric](output)
    return {str(node): float(value) for node, value in values.items()}


def apriori(
    transactions: list[list[str] | set[str]],
    *,
    min_support: float = 0.3,
    min_confidence: float = 0.6,
) -> dict[str, object]:
    """Mine frequent itemsets and association rules with the Apriori lattice."""
    if not transactions:
        raise ValueError("transactions 不能为空")
    if not 0 < min_support <= 1 or not 0 < min_confidence <= 1:
        raise ValueError("min_support 与 min_confidence 必须在 (0, 1] 内")
    sets = [frozenset(transaction) for transaction in transactions]
    n = len(sets)
    items = sorted(set().union(*sets))
    candidates = [frozenset([item]) for item in items]
    frequent: dict[frozenset[str], float] = {}
    level = 1
    while candidates:
        current = {
            candidate: sum(candidate <= transaction for transaction in sets) / n
            for candidate in candidates
        }
        accepted = {candidate: support for candidate, support in current.items() if support >= min_support}
        frequent.update(accepted)
        accepted_list = list(accepted)
        next_candidates: set[frozenset[str]] = set()
        for left, right in combinations(accepted_list, 2):
            union = left | right
            if len(union) != level + 1:
                continue
            if all((union - {item}) in accepted for item in union):
                next_candidates.add(union)
        candidates = sorted(next_candidates, key=lambda item: sorted(item))
        level += 1
    rules: list[dict[str, object]] = []
    for itemset, support in frequent.items():
        if len(itemset) < 2:
            continue
        for consequent in combinations(sorted(itemset), 1):
            consequent_set = frozenset(consequent)
            antecedent = itemset - consequent_set
            antecedent_support = frequent.get(antecedent, 0.0)
            if antecedent_support <= 0:
                continue
            confidence = support / antecedent_support
            if confidence >= min_confidence:
                rules.append(
                    {
                        "antecedent": sorted(antecedent),
                        "consequent": sorted(consequent_set),
                        "support": float(support),
                        "confidence": float(confidence),
                    }
                )
    return {
        "frequent_itemsets": [
            {"items": sorted(itemset), "support": float(support)}
            for itemset, support in frequent.items()
        ],
        "rules": rules,
    }

"""Week 2: clustering, statistical tests, dimension reduction and graphs."""

from __future__ import annotations

import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from mcm_algorithms import (  # noqa: E402
    anova,
    apriori,
    chi_square_independence,
    complex_network_centrality,
    correlation_analysis,
    dbscan_fit_predict,
    dijkstra,
    factor_analysis,
    fcm_fit_predict,
    floyd_warshall,
    gaussian_mixture_fit_predict,
    hierarchical_clustering,
    kmeans_fit_predict,
    max_flow,
    min_cost_flow,
    mst_kruskal,
    partial_correlation,
    pca_analysis,
    svd_analysis,
    t_test,
    topsis,
    tsp_dp,
    tsne_analysis,
    vrp_ortools,
)


def run(*, quick: bool = False) -> dict[str, object]:
    """Run every function assigned to week 2."""
    clusters = [
        [0.0, 0.0], [0.2, 0.1], [0.1, 0.3], [0.3, 0.2],
        [5.0, 5.0], [5.2, 5.1], [5.1, 5.3], [5.3, 5.2],
    ]
    reduced = [
        [1, 2, 1, 0], [2, 4, 1, 1], [3, 5, 2, 1],
        [4, 8, 3, 2], [5, 9, 3, 2], [6, 12, 4, 3],
        [7, 14, 4, 3], [8, 16, 5, 4],
    ]
    graph = [
        ("A", "B", 4), ("A", "C", 2), ("B", "C", 1),
        ("B", "D", 5), ("C", "D", 8), ("C", "E", 10), ("D", "E", 2),
    ]
    flow_edges = [
        ("S", "A", 3), ("S", "B", 2), ("A", "T", 2),
        ("A", "B", 1), ("B", "T", 3),
    ]
    distances = [
        [0, 2, 3, 3, 4],
        [2, 0, 1, 3, 2],
        [3, 1, 0, 2, 3],
        [3, 3, 2, 0, 1],
        [4, 2, 3, 1, 0],
    ]
    return {
        "38_kmeans": kmeans_fit_predict(clusters, n_clusters=2, seed=42),
        "39_hierarchical": hierarchical_clustering(clusters, n_clusters=2),
        "40_gmm": gaussian_mixture_fit_predict(clusters, n_components=2, seed=42),
        "41_fcm": fcm_fit_predict(clusters, n_clusters=2, seed=42),
        "42_dbscan": dbscan_fit_predict(clusters, eps=0.8, min_samples=2),
        "43_correlation": correlation_analysis([1, 2, 3, 4, 5], [2, 4, 5, 8, 9]),
        "44_partial_correlation": partial_correlation(
            [1, 3, 2, 5, 4, 7, 6],
            [2, 4, 5, 6, 8, 9, 10],
            [[0], [1], [2], [2], [3], [4], [5]],
        ),
        "45_t_test": t_test([10.1, 9.8, 10.3, 9.9], [11.2, 10.8, 11.0, 11.1]),
        "46_anova": anova([[1, 2, 3], [3, 4, 5], [6, 7, 8]]),
        "47_chi_square": chi_square_independence([[20, 10], [10, 20]]),
        "48_pca": pca_analysis(reduced, n_components=2),
        "49_svd": svd_analysis(reduced, k=2),
        "50_factor_analysis": factor_analysis(reduced, n_factors=2, seed=42),
        "51_tsne": tsne_analysis(reduced, n_components=2, seed=42),
        "52_dijkstra": dijkstra(graph, source="A"),
        "53_floyd_warshall": floyd_warshall(graph),
        "54_mst": mst_kruskal(graph),
        "55_max_flow": max_flow(flow_edges, source="S", sink="T"),
        "56_min_cost_flow": min_cost_flow(
            [("A", "B", 3, 2), ("A", "C", 2, 4), ("B", "D", 3, 1), ("C", "D", 2, 3)],
            {"A": 4, "D": -4},
        ),
        "57_tsp": tsp_dp(distances, start=0),
        "58_vrp": vrp_ortools(
            distances,
            [0, 1, 1, 1, 1],
            [2, 2],
            time_limit_seconds=0.2,
        ),
        "59_centrality": complex_network_centrality(graph, metric="betweenness"),
        "60_apriori": apriori(
            [["面包", "牛奶"], ["面包", "啤酒"], ["面包", "牛奶", "啤酒"], ["牛奶", "啤酒"]],
            min_support=0.5,
            min_confidence=0.6,
        ),
        "demo_topsis_from_model_table": topsis(
            [[8, 3, 7], [9, 2, 6], [7, 1, 8]], benefit=[True, False, True]
        ),
        "_parameters": {"quick": quick},
    }


if __name__ == "__main__":
    print(sorted(run(quick=True)))

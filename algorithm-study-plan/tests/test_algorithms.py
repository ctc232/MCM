from __future__ import annotations

import csv
import json
import subprocess
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

import mcm_algorithms as algorithms  # noqa: E402


def test_all_mapped_functions_are_public() -> None:
    with (ROOT / "model-to-algorithm.csv").open(encoding="utf-8", newline="") as handle:
        rows = list(csv.DictReader(handle))
    assert len(rows) == 73
    assert [int(row["编号"]) for row in rows] == list(range(1, 74))
    missing = [
        row["直接调用函数"]
        for row in rows
        if not callable(getattr(algorithms, row["直接调用函数"], None))
    ]
    assert missing == []


def test_source_lock_is_consistent() -> None:
    manifest = json.loads((ROOT / "sources.lock.json").read_text(encoding="utf-8"))
    packages = {item["package"] for item in manifest["sources"]}
    assert len(packages) == len(manifest["sources"])
    assert {"scipy", "statsmodels", "scikit-learn", "networkx"} <= packages
    for item in manifest["sources"]:
        assert len(item["commit"]) == 40
        assert item["repository"].startswith("https://github.com/")


def test_evaluation_and_optimisation_known_cases() -> None:
    ahp_result = algorithms.ahp([[1, 2, 6], [0.5, 1, 3], [1 / 6, 1 / 3, 1]])
    assert np.allclose(ahp_result["weights"], [0.6, 0.3, 0.1])
    assert ahp_result["cr"] < 1e-10

    knapsack = algorithms.dynamic_programming_knapsack(
        values=[60, 100, 120], weights=[10, 20, 30], capacity=50
    )
    assert knapsack["value"] == 220
    assert knapsack["selected_items"] == [2, 3]


def test_system_and_graph_known_cases() -> None:
    population = algorithms.malthus_model(0.0, 20.0, [0, 1, 2])
    assert np.allclose(population, 20.0)

    tour = algorithms.tsp_dp(
        [[0, 2, 9, 10], [2, 0, 6, 4], [9, 6, 0, 8], [10, 4, 8, 0]]
    )
    assert tour["cost"] == 23.0

    flow = algorithms.max_flow(
        [("S", "A", 3), ("S", "B", 2), ("A", "T", 2), ("A", "B", 1), ("B", "T", 3)],
        "S",
        "T",
    )
    assert flow["value"] == 5.0


def test_quick_runner_covers_all_73_models() -> None:
    completed = subprocess.run(
        [sys.executable, str(ROOT / "scripts" / "run_all.py"), "--quick"],
        cwd=ROOT,
        text=True,
        capture_output=True,
        check=False,
    )
    assert completed.returncode == 0, completed.stderr
    summary = json.loads(completed.stdout)
    model_keys = {
        key
        for week in summary.values()
        for key in week
        if key[:2].isdigit()
    }
    assert len(model_keys) == 73

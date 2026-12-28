"""Run every teaching case and print a compact JSON summary."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any

import numpy as np

EXAMPLES = Path(__file__).resolve().parent
sys.path.insert(0, str(EXAMPLES))

from week1_evaluation_optimization import run as run_week1
from week2_clustering_statistics_networks import run as run_week2
from week3_systems_simulation_heuristics import run as run_week3


def compact(value: Any) -> Any:
    """Convert NumPy-rich return values to a stable, compact summary."""
    if isinstance(value, dict):
        return {str(key): compact(item) for key, item in value.items()}
    if isinstance(value, (list, tuple)):
        if len(value) <= 4 and all(
            isinstance(item, (str, int, float, bool)) for item in value
        ):
            return value
        return {"type": type(value).__name__, "length": len(value)}
    if isinstance(value, np.ndarray):
        if value.size <= 8:
            return value.tolist()
        return {"ndarray_shape": list(value.shape), "dtype": str(value.dtype)}
    if isinstance(value, np.generic):
        return value.item()
    return value


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--quick",
        action="store_true",
        help="Use small populations and sample counts for a fast smoke run.",
    )
    parser.add_argument("--output", type=Path, default=None)
    args = parser.parse_args()
    raw = {
        "week1": run_week1(quick=args.quick),
        "week2": run_week2(quick=args.quick),
        "week3": run_week3(quick=args.quick),
    }
    summary = compact(raw)
    text = json.dumps(summary, ensure_ascii=False, indent=2)
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(text + "\n", encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()

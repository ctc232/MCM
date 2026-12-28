#!/usr/bin/env python3
"""Render the editable Markdown view of model-to-algorithm.csv."""

from __future__ import annotations

import csv
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "model-to-algorithm.csv"
OUTPUT = ROOT / "model-to-algorithm.md"


def escape(value: str) -> str:
    return value.replace("|", r"\|").replace("\n", " ")


def main() -> None:
    with SOURCE.open(encoding="utf-8", newline="") as handle:
        rows = list(csv.DictReader(handle))
    if len(rows) != 73:
        raise RuntimeError(f"对应表应有 73 行，当前为 {len(rows)}")
    lines = [
        "# 73 项模型—算法对应表",
        "",
        "本表从 `model-to-algorithm.csv` 生成。编号与《数学建模三周自学课程》保持一致。"
        "“直接调用函数”均从 `mcm_algorithms` 导入；主要开源来源的版本、标签和许可证见"
        " `sources.lock.json` 与 `THIRD_PARTY.md`。",
        "",
        "| 教学次序 | 模型 | 对应算法 | 直接调用函数 | 主要开源来源 | 层级 |",
        "|---|---|---|---|---|---|",
    ]
    for row in rows:
        lines.append(
            "| {编号} | {模型} | {对应算法} | `{直接调用函数}` | {主要开源来源} | {学习层级} |".format(
                **{key: escape(value) for key, value in row.items()}
            )
        )
    lines.extend(["", "## 按 21 天编排", ""])
    grouped: dict[int, list[dict[str, str]]] = defaultdict(list)
    for row in rows:
        grouped[int(row["学习日"])].append(row)
    for day in sorted(grouped):
        week = grouped[day][0]["周次"]
        lines.append(
            f"### 第 {day} 天（第 {week} 周）："
            + "、".join(row["编号"] for row in grouped[day])
        )
        lines.append("")
        lines.append("；".join(f"{row['模型']} → {row['对应算法']}" for row in grouped[day]) + "。")
        lines.append("")
    OUTPUT.write_text("\n".join(lines).rstrip() + "\n", encoding="utf-8")
    print(f"Wrote {OUTPUT} with {len(rows)} mappings")


if __name__ == "__main__":
    main()

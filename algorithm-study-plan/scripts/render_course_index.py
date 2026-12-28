#!/usr/bin/env python3
"""Render the editable reading guide and 73-item index."""

from __future__ import annotations

import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "course-source" / "00-阅读说明与73项总索引.md"


def escape(value: str) -> str:
    return value.replace("|", r"\|").replace("\n", " ")


def main() -> None:
    with (ROOT / "model-to-algorithm.csv").open(encoding="utf-8", newline="") as handle:
        rows = list(csv.DictReader(handle))
    lines = [
        "# 数学算法三周自学课程",
        "",
        "本课程接在《数学建模三周自学课程》之后。开始前应已学习高等数学、线性代数、概率统计，"
        "并能把题意写成变量、目标与约束。课程不重复讲模型本身，而是逐项回答：模型由什么算法求解、"
        "从哪里取得可直接调用的实现、怎样判断程序算对、何时不能相信结果。",
        "",
        "先读 `01-算法方法与核心算法.pdf` 的路线与三周安排，再按当天任务打开"
        " `02-常用算法查阅手册.pdf`。练习用 `03-算法练习与真题模拟.pdf` 完成；第一次安装或"
        "带领小组时先看独立的 `04-小组使用说明.pdf`。",
        "",
        "## 文件说明",
        "",
        "- 四份 PDF 均由本目录的可编辑 Typst 稿编译；配图在 `figures/`。",
        "- 73 项映射同时保存在 `../model-to-algorithm.csv`（便于筛选）和对应 Markdown 文件中。",
        "- 全部函数位于 `../src/mcm_algorithms/`，示例位于 `../examples/`，测试位于 `../tests/`。",
        "- GitHub 仓库、标签、提交、许可证固定在 `../sources.lock.json`；说明见 `../THIRD_PARTY.md`。",
        "- 完整压缩包同时含四份 PDF、可编辑稿与代码；仓库中的源码和 CSV 始终是权威版本。",
        "",
        "## 快速验证",
        "",
        "在项目根目录运行：",
        "",
        "```bash",
        "python -m pip install -r requirements.txt",
        "python scripts/run_all.py --quick",
        "python -m pytest -q",
        "```",
        "",
        "Windows 可依次使用 `py -m venv .venv`、`.venv\\Scripts\\Activate.ps1`。若想直接查看"
        "官方 GitHub 源码，运行 `python scripts/fetch_github_sources.py download --package scipy`；"
        "第一次核验全部固定版本使用 `python scripts/fetch_github_sources.py verify`。",
        "",
        "## 73 项算法总索引",
        "",
        "编号与原模型课程一致。教学日按本课程重排，使“数据评价 → 数学优化 → 预测分类 →"
        " 统计图论 → 动态仿真”逐步推进。",
        "",
        "| 编号 | 模型 | 对应算法 | 直接调用函数 | 开源来源 | 周/日 |",
        "|---|---|---|---|---|---|",
    ]
    values = []
    for row in rows:
        values.append(
            "| {编号} | {模型} | {对应算法} | `{直接调用函数}` | {主要开源来源} | 第 {周次} 周 / 第 {学习日} 天 |".format(
                **{key: escape(value) for key, value in row.items()}
            )
        )
    lines.extend(values)
    lines.extend(
        [
            "",
            "## 如何判断真的学会",
            "",
            "证明“学会”的不是看过多少页，而是能在新题上做四件事：写出输入输出；从两个独立角度"
            "复算一个数值；指出结论随哪项假说改变；说明程序在什么数据上会失败。三人小组每天按"
            "“讲关系—提反例—重算数值”轮换，第三次独立考核以综合任务作为进入真题模拟的门槛。",
        ]
    )
    OUTPUT.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"Wrote {OUTPUT}")


if __name__ == "__main__":
    main()

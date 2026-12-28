#!/usr/bin/env python3
"""Generate the editable figures used by the course PDFs."""

from __future__ import annotations

import csv
import os
from collections import Counter
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "course-source" / "figures"
OUTPUT.mkdir(parents=True, exist_ok=True)

ACCENT = "#31568A"
DARK = "#183A49"
TEAL = "#2B7A78"
INK = "#1B3140"
MUTED = "#587078"
PALE = "#EFF5F4"
LIGHT = "#F7FAF9"
GRID = "#CAD8D8"
GOLD = "#C59A45"


def font_properties() -> font_manager.FontProperties:
    candidates = [
        os.environ.get("MCM_CHINESE_FONT", ""),
        "/mnt/c/Windows/Fonts/msyh.ttc",
        "/mnt/c/Windows/Fonts/NotoSansSC-VF.ttf",
        "C:/Windows/Fonts/msyh.ttc",
    ]
    for candidate in candidates:
        if candidate and Path(candidate).exists():
            return font_manager.FontProperties(fname=candidate)
    return font_manager.FontProperties(family="DejaVu Sans")


FP = font_properties()


def text(ax: plt.Axes, x: float, y: float, value: str, **kwargs: object) -> None:
    settings = {
        "ha": "center",
        "va": "center",
        "fontproperties": FP,
        "fontsize": 15,
        "color": INK,
        "fontweight": "bold",
    }
    settings.update(kwargs)
    ax.text(x, y, value, **settings)


def box(
    ax: plt.Axes,
    x: float,
    y: float,
    width: float,
    height: float,
    value: str,
    *,
    face: str = "white",
    edge: str = GRID,
    color: str = INK,
    size: int = 14,
    weight: str = "bold",
) -> None:
    patch = FancyBboxPatch(
        (x - width / 2, y - height / 2),
        width,
        height,
        boxstyle="round,pad=0.02,rounding_size=0.035",
        linewidth=1.6,
        edgecolor=edge,
        facecolor=face,
    )
    ax.add_patch(patch)
    text(ax, x, y, value, fontsize=size, color=color, fontweight=weight)


def arrow(
    ax: plt.Axes,
    start: tuple[float, float],
    end: tuple[float, float],
    *,
    color: str = ACCENT,
    connection: str = "arc3",
) -> None:
    ax.add_patch(
        FancyArrowPatch(
            start,
            end,
            arrowstyle="-|>",
            mutation_scale=16,
            linewidth=1.8,
            color=color,
            connectionstyle=connection,
        )
    )


def canvas(title: str, subtitle: str | None = None) -> tuple[plt.Figure, plt.Axes]:
    figure, ax = plt.subplots(figsize=(12, 6.4), dpi=180)
    figure.patch.set_facecolor(LIGHT)
    ax.set_facecolor(LIGHT)
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis("off")
    text(ax, 0.045, 0.94, title, ha="left", fontsize=21, color=DARK)
    if subtitle:
        text(
            ax,
            0.045,
            0.895,
            subtitle,
            ha="left",
            fontsize=11.5,
            color=MUTED,
            fontweight="normal",
        )
    return figure, ax


def save(figure: plt.Figure, name: str) -> None:
    figure.savefig(OUTPUT / name, bbox_inches="tight", facecolor=figure.get_facecolor())
    plt.close(figure)
    print(f"Wrote {OUTPUT / name}")


def roadmap() -> None:
    figure, ax = canvas("21 天算法路线", "模型学习之后：把 73 项模型逐一变成可运行、可验证、可互审的算法任务")
    weeks = [
        (
            "第一周",
            "评价、优化与预测",
            ACCENT,
            [
                "D1  评价六法",
                "D2  规划六法",
                "D3  DP 与回归",
                "D4  时间序列",
                "D5  树与网络",
                "D6  分类四法",
                "D7  自测复核",
            ],
        ),
        (
            "第二周",
            "聚类、统计与图",
            TEAL,
            [
                "D8  聚类五法",
                "D9  统计五法",
                "D10 降维四法",
                "D11 图算法五法",
                "D12 路径与关联",
                "D13 独立训练",
                "D14 阶段考核",
            ],
        ),
        (
            "第三周",
            "系统、仿真与决策",
            GOLD,
            [
                "D15 ODE 与增长",
                "D16 网络动力学",
                "D17 贝叶斯/MC",
                "D18 排队/事件/CA",
                "D19 ABM/GA/PSO",
                "D20 多目标/WLS",
                "D21 综合交付",
            ],
        ),
    ]
    centers = [0.19, 0.50, 0.81]
    for center, (week, topic, color, days) in zip(centers, weeks, strict=True):
        box(ax, center, 0.79, 0.25, 0.10, f"{week}  ·  {topic}", face=color, edge=color, color="white", size=14)
        for index, day in enumerate(days):
            y = 0.67 - index * 0.087
            box(
                ax,
                center,
                y,
                0.235,
                0.064,
                day,
                face="white",
                edge=color,
                color=INK,
                size=11.2,
                weight="bold" if index in {0, 6} else "normal",
            )
        if center < 0.5:
            arrow(ax, (center + 0.13, 0.79), (center + 0.18, 0.79), color=color)
    save(figure, "chart-roadmap.png")


def workflow() -> None:
    figure, ax = canvas("从模型到可复核代码", "每一步都留下可检查的输入、假设、数值证据和失败条件")
    labels = [
        "① 明确交付物\n数值 / 排序 / 路线 / 概率",
        "② 固定变量与单位\n解释域、样本、决策时点",
        "③ 选算法\n精度、规模、可解释性",
        "④ 调用固定接口\n检查形状、方向与随机种子",
        "⑤ 先算基线\n简单规则与穷举小例",
        "⑥ 验证约束\n守恒、边界、残差、稳定性",
        "⑦ 扰动与反例\n改变一项关键假设",
        "⑧ 交给 Agent 验收\n独立复算关键数值",
    ]
    positions = [(0.16, 0.67), (0.39, 0.67), (0.62, 0.67), (0.85, 0.67),
                 (0.85, 0.32), (0.62, 0.32), (0.39, 0.32), (0.16, 0.32)]
    colors = [ACCENT, ACCENT, TEAL, TEAL, GOLD, GOLD, ACCENT, DARK]
    for (x, y), label, color in zip(positions, labels, colors, strict=True):
        box(ax, x, y, 0.19, 0.16, label, edge=color, size=11.2)
    arrow(ax, (0.255, 0.67), (0.295, 0.67))
    arrow(ax, (0.485, 0.67), (0.525, 0.67))
    arrow(ax, (0.715, 0.67), (0.755, 0.67))
    arrow(ax, (0.85, 0.59), (0.85, 0.40), color=TEAL)
    arrow(ax, (0.755, 0.32), (0.715, 0.32), color=GOLD)
    arrow(ax, (0.525, 0.32), (0.485, 0.32), color=GOLD)
    arrow(ax, (0.295, 0.32), (0.255, 0.32), color=ACCENT)
    arrow(ax, (0.16, 0.40), (0.16, 0.59), color=ACCENT, connection="arc3,rad=0.45")
    text(ax, 0.50, 0.12, "验收失败：回到输入、假设或目标函数，不把头两次碰巧通过当作正确性",
         fontsize=11, color=ACCENT, fontweight="normal")
    save(figure, "chart-workflow.png")


def architecture() -> None:
    figure, ax = canvas("代码与来源结构", "官方 GitHub 源码固定到标签和提交，课程封装层提供一致接口")
    rows = [
        (0.80, "官方 GitHub 仓库", "NumPy · SciPy · statsmodels · scikit-learn · NetworkX · OR-Tools · pymoo 等", ACCENT),
        (0.62, "sources.lock.json", "仓库 + 标签 + 40 位提交 + 许可证；verify 脚本逐项核验", TEAL),
        (0.44, "requirements.txt", "按同一发布版本安装；requirements-github.txt 可选源码安装", GOLD),
        (0.26, "mcm_algorithms 封装", "73 个公开函数：统一输入检查、结果字典、中文错误", ACCENT),
        (0.08, "examples + tests + PDF", "三周示例 → 快速自测 → 课程手册 → 小组验收", DARK),
    ]
    for index, (y, title_value, detail, color) in enumerate(rows):
        box(ax, 0.50, y, 0.84, 0.115, "", edge=color, face="white")
        text(ax, 0.12, y, title_value, ha="left", fontsize=14, color=color)
        text(ax, 0.42, y, detail, ha="left", fontsize=10.8, color=MUTED, fontweight="normal")
        if index < len(rows) - 1:
            arrow(ax, (0.50, y - 0.06), (0.50, y - 0.095), color=color)
    save(figure, "chart-architecture.png")


def selection() -> None:
    figure, ax = canvas("先看输出，再选算法", "同一张数据表可能对应完全不同的任务；输出形式决定验证指标和首选实现")
    choices = [
        ("要权重", "AHP / 熵权 / CRITIC", ACCENT),
        ("要排序", "TOPSIS / 灰色关联", ACCENT),
        ("要可行方案", "linprog / milp / minimize", TEAL),
        ("要未来数值", "回归 / 平滑 / ARIMA", TEAL),
        ("要类别", "逻辑回归 / 树 / SVM", GOLD),
        ("要未知分组", "K-Means / GMM / DBSCAN", GOLD),
        ("要演化轨迹", "ODE / Markov / CA / ABM", DARK),
        ("要组合决策", "DP / Dijkstra / TSP / VRP", ACCENT),
    ]
    xs = [0.14, 0.38, 0.62, 0.86]
    ys = [0.64, 0.29]
    grid_positions = [(x, y) for y in ys for x in xs]
    for (label, detail, color), (x, y) in zip(choices, grid_positions, strict=True):
        box(ax, x, y, 0.20, 0.23, "", edge=color)
        text(ax, x, y + 0.055, label, fontsize=14.5, color=color)
        text(ax, x, y - 0.045, detail, fontsize=10.5, color=INK, fontweight="normal")
    save(figure, "chart-selection.png")


def validation() -> None:
    figure, ax = canvas("验证闭环", "算法结果必须同时通过数值、结构、边界和解释四类检查")
    nodes = [
        (0.18, 0.61, "小例手算", "先算到能定位中间量", ACCENT),
        (0.50, 0.76, "独立实现", "换公式、穷举或官方求解器", TEAL),
        (0.82, 0.61, "留出数据", "按时间或对象分组，不泄漏", GOLD),
        (0.82, 0.29, "基线与扰动", "简单规则、随机种子、参数区间", TEAL),
        (0.50, 0.15, "约束与守恒", "行列和、边界、可行域、概率和", ACCENT),
        (0.18, 0.29, "解释变化点", "结论何时翻转，谁承担错误代价", DARK),
    ]
    for x, y, title_value, detail, color in nodes:
        box(ax, x, y, 0.23, 0.16, "", edge=color)
        text(ax, x, y + 0.036, title_value, fontsize=13, color=color)
        text(ax, x, y - 0.038, detail, fontsize=9.8, color=INK, fontweight="normal")
    connections = [(0.295, 0.61, 0.385, 0.72), (0.615, 0.72, 0.705, 0.61),
                   (0.82, 0.53, 0.82, 0.37), (0.705, 0.29, 0.615, 0.19),
                   (0.385, 0.19, 0.295, 0.29), (0.18, 0.37, 0.18, 0.53)]
    for x1, y1, x2, y2 in connections:
        arrow(ax, (x1, y1), (x2, y2), color=ACCENT)
    text(ax, 0.50, 0.45, "验证不过：回到上一环", fontsize=12, color=ACCENT)
    save(figure, "chart-validation.png")


def coverage() -> None:
    with (ROOT / "model-to-algorithm.csv").open(encoding="utf-8", newline="") as handle:
        rows = list(csv.DictReader(handle))
    counts = Counter(row["算法类别"] for row in rows)
    ordered = counts.most_common()
    figure, ax = plt.subplots(figsize=(12, 6.2), dpi=180)
    figure.patch.set_facecolor(LIGHT)
    ax.set_facecolor(LIGHT)
    labels = [item[0] for item in ordered]
    values = [item[1] for item in ordered]
    palette = ([TEAL, ACCENT, GOLD, DARK] * ((len(labels) // 4) + 1))[: len(labels)]
    bars = ax.barh(labels[::-1], values[::-1], color=palette[: len(labels)], height=0.62)
    ax.set_xlabel("对应模型数", fontproperties=FP, color=MUTED)
    ax.set_title("73 项模型覆盖的算法类别", fontproperties=FP, fontsize=21, color=DARK, loc="left", pad=22, fontweight="bold")
    ax.tick_params(labelsize=10, colors=INK)
    for label in ax.get_yticklabels():
        label.set_fontproperties(FP)
    ax.spines[["top", "right", "left", "bottom"]].set_visible(False)
    ax.grid(axis="x", color=GRID, alpha=0.55)
    ax.set_axisbelow(True)
    for bar, value in zip(bars, values[::-1], strict=True):
        ax.text(bar.get_width() + 0.25, bar.get_y() + bar.get_height() / 2, str(value),
                va="center", fontproperties=FP, color=INK, fontsize=11)
    save(figure, "chart-coverage.png")


def main() -> None:
    roadmap()
    workflow()
    architecture()
    selection()
    validation()
    coverage()


if __name__ == "__main__":
    main()

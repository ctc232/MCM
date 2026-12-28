#!/usr/bin/env python3
"""Assemble the complete course ZIP from the compiled PDFs and sources."""

from __future__ import annotations

import shutil
import tempfile
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DIST = ROOT / "dist"
PDFS = [
    "01-算法方法与核心算法.pdf",
    "02-常用算法查阅手册.pdf",
    "03-算法学习目录与执行清单.pdf",
    "04-小组使用说明.pdf",
]
PACKAGE_NAME = "数学算法三周自学课程-完整包.zip"


def copy_tree(source: Path, target: Path) -> None:
    if not source.exists():
        raise FileNotFoundError(source)
    shutil.copytree(
        source,
        target,
        ignore=shutil.ignore_patterns(
            "__pycache__",
            ".pytest_cache",
            "*.pyc",
            "*.egg-info",
            ".venv",
            ".cache",
            "output",
        ),
    )


def main() -> None:
    missing = [name for name in PDFS if not (DIST / name).is_file()]
    if missing:
        raise SystemExit("缺少 PDF：" + "、".join(missing))
    with tempfile.TemporaryDirectory(prefix="mcm-algorithm-package-") as temp_name:
        staging = Path(temp_name) / "package"
        staging.mkdir()

        for pdf_name in PDFS:
            shutil.copy2(DIST / pdf_name, staging / pdf_name)

        course_source = staging / "可编辑稿"
        shutil.copytree(
            ROOT / "course-source",
            course_source,
            ignore=shutil.ignore_patterns("*.pdf", ".DS_Store"),
        )

        code = staging / "可直接调用代码"
        code.mkdir()
        for directory in ("src", "examples", "tests", "scripts"):
            copy_tree(ROOT / directory, code / directory)
        for filename in (
            "README.md",
            "pyproject.toml",
            "requirements.txt",
            "requirements-github.txt",
            "model-to-algorithm.csv",
            "model-to-algorithm.md",
            "sources.lock.json",
            "THIRD_PARTY.md",
            "LICENSE",
        ):
            shutil.copy2(ROOT / filename, code / filename)

        for filename in (
            "model-to-algorithm.csv",
            "model-to-algorithm.md",
            "sources.lock.json",
            "THIRD_PARTY.md",
            "LICENSE",
        ):
            shutil.copy2(ROOT / filename, staging / filename)

        (staging / "包内说明.md").write_text(
            """# 数学算法三周自学课程 · 完整包

## 阅读顺序

1. `01-算法方法与核心算法.pdf`：定位、三周安排、核心推导与代码验收；
2. `02-常用算法查阅手册.pdf`：73 项模型、算法、函数、来源与验证重点；
3. `03-算法学习目录与执行清单.pdf`：21 天逐日目录、代码入口、验收清单与打卡表；
4. `04-小组使用说明.pdf`：独立安装、每日协作、Agent 审计与排错说明。

## 后续编辑与运行

- `可编辑稿/` 是 Typst 源稿及配图，编号 `00` 文件是 Markdown 总索引；
- `可直接调用代码/` 是可独立运行的项目，按其中 `README.md` 创建虚拟环境并安装；
- `model-to-algorithm.csv` 是 73 项映射的权威表；
- `sources.lock.json`、`THIRD_PARTY.md` 与 `LICENSE` 说明 GitHub 来源、提交和许可证。

课程代码为教学原型。用于真实决策前，应补充数据隐私、统计假设、留出验证与敏感性分析。
""",
            encoding="utf-8",
        )

        archive_path = DIST / PACKAGE_NAME
        if archive_path.exists():
            resolved = archive_path.resolve()
            if resolved.parent != DIST.resolve():
                raise RuntimeError("压缩包输出路径异常")
            archive_path.unlink()
        with zipfile.ZipFile(
            archive_path,
            mode="w",
            compression=zipfile.ZIP_DEFLATED,
            compresslevel=9,
        ) as archive:
            for item in sorted(staging.rglob("*")):
                if item.is_file():
                    archive.write(item, item.relative_to(staging))
    print(f"Wrote {DIST / PACKAGE_NAME}")


if __name__ == "__main__":
    main()

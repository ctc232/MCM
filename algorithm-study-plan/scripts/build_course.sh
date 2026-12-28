#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT"

TYPST_BIN="${TYPST_BIN:-typst}"
FONT_PATH="${MCM_FONT_PATH:-/mnt/c/Windows/Fonts}"

python3 scripts/render_mapping.py
python3 scripts/render_course_index.py
python3 scripts/generate_figures.py

"$TYPST_BIN" compile --font-path "$FONT_PATH" \
  course-source/01-算法方法与核心算法.typ dist/01-算法方法与核心算法.pdf
"$TYPST_BIN" compile --font-path "$FONT_PATH" \
  course-source/02-常用算法查阅手册.typ dist/02-常用算法查阅手册.pdf
"$TYPST_BIN" compile --font-path "$FONT_PATH" \
  course-source/03-算法学习目录与执行清单.typ dist/03-算法学习目录与执行清单.pdf
"$TYPST_BIN" compile --font-path "$FONT_PATH" \
  course-source/04-小组使用说明.typ dist/04-小组使用说明.pdf

python3 scripts/build_distribution.py

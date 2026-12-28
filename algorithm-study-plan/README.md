# 数学算法三周自学课程

这是《数学建模三周自学课程》之后的算法续篇。面向已经掌握模型概念、但还不能稳定把
模型转成可运行代码的同学。课程把原学习包的 73 个模型逐项对应到算法、官方开源实现和
可直接调用的函数，并按 21 天安排训练。

主交付物在 [`dist/`](dist/)：

- `01-算法方法与核心算法.pdf`：算法思维、三周安排和核心推导；
- `02-常用算法查阅手册.pdf`：73 项模型—算法—函数—来源速查；
- `03-算法学习目录与执行清单.pdf`：21 天逐日目录、代码入口、验收标准和打卡表；
- `04-小组使用说明.pdf`：独立的安装、分工、运行和验收说明；
- `数学算法三周自学课程-完整包.zip`：四份 PDF、可编辑稿、配图、代码和对应表。

## 快速运行

需要 Python 3.12 或更高版本。Linux/macOS：

```bash
cd algorithm-study-plan
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -e ".[test]"
python scripts/run_all.py --quick
```

Windows PowerShell：

```powershell
cd algorithm-study-plan
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -e ".[test]"
python scripts\run_all.py --quick
```

`--quick` 用缩小参数的测试覆盖全部 73 项接口。去掉该参数会运行教学尺寸示例。测试
命令为 `python -m pytest -q`。若所在网络不能直接访问 PyPI，可先配置镜像，或按
`requirements-github.txt` 从 GitHub 固定提交安装源码；后一种方式可能编译原生扩展。

## 直接调用

```python
from mcm_algorithms import entropy_weight, topsis

# 行是对象，列是指标；benefit 表示指标方向：True 为越大越好。
scores = [[90, 4], [80, 3], [70, 2]]
weights = entropy_weight(scores, benefit=[True, False])
rank = topsis(scores, weights=weights, benefit=[True, False])
print(rank)
```

`src/mcm_algorithms/` 内每个公开函数都写明输入、输出、单位/方向要求与验证方法。
`model-to-algorithm.csv` 是可以筛选的完整对应表，`model-to-algorithm.md` 是便于阅读
的同内容版本。

## 目录

| 路径 | 内容 |
|---|---|
| `src/mcm_algorithms/` | 73 项算法的统一 Python 接口 |
| `examples/` | 三周示例和统一演示入口 |
| `tests/` | 快速回归测试 |
| `scripts/` | 安装、来源检查、配图与 PDF 构建脚本 |
| `course-source/` | 可编辑课程稿 |
| `dist/` | 成品 PDF 和完整压缩包 |
| `sources.lock.json` | GitHub 仓库、标签、提交和许可证锁定表 |

## 学习边界

这些实现用于数学建模教学、算法比较和快速原型。用于真实决策前，必须检查样本泄漏、
随机种子、收敛、约束、单位、置信区间和分布假设，并至少保留一份未参与调参的数据。
复杂问题应优先验证小规模穷举或独立求解器，再相信启发式结果。

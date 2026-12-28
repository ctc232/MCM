#import "style.typ": *

#show: course-document.with(
  title: "数学算法三周自学课程 · 小组使用说明",
  links: (
    (<start>, "开始使用"),
    (<roles>, "角色分工"),
    (<agent>, "Agent 验收"),
    (<rebuild>, "重做材料"),
  ),
)

#cover(
  title: "算法学习小组使用说明",
  subtitle: "数学算法三周自学课程",
  volume: "独立手册　/　安装、分工、运行与验收",
  links: (
    (<start>, "开始使用"),
    (<roles>, "小组运行"),
    (<agent>, "Agent 验收"),
    (<rebuild>, "重建 PDF"),
  ),
)

#block(fill: pale-blue, inset: 13pt, width: 100%)[
  #text(font: "Microsoft YaHei", size: 11.5pt)[这份说明给第一次使用算法课程包的同学。]
  照着第 #page-ref(<start>) 页完成安装和 73 项自测，再把第 #page-ref(<roles>) 页的角色表
  发给全组。四份 PDF 可以直接阅读，Python 代码不需要联网也能在安装后运行；从 GitHub
  取上游源码是可选步骤。
]

= 十分钟完成第一次运行 <start>

== 先确认拿到的是哪个版本

算法续篇在仓库分支 `add/algorithm-study-plan` 中，尚未提交到 `main`。第一次 clone 或更新：

#code-card("Git")[
```bash
git fetch origin
git switch --track origin/add/algorithm-study-plan
cd algorithm-study-plan
```
]

若已经 clone 且本地有同名分支，用 `git switch add/algorithm-study-plan` 与
`git pull --ff-only`。不要把成员个人目录中的未提交论文、实验或数据一起暂存；本课程只需
`algorithm-study-plan/` 目录。

== 准备好 Python

要求 Python 3.12 或更高版本，本发布在 Python 3.14.4 上完成全部 73 项快速测试。Linux、
macOS 或 WSL 使用：

#code-card("创建隔离环境")[
```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -e ".[test]"
```
]

Windows PowerShell 使用：

#code-card("Windows PowerShell")[
```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -e ".[test]"
```
]

安装提示符前出现 `(.venv)` 才表示环境已激活。若 PowerShell 阻止脚本，可以直接运行
`.\.venv\Scripts\python.exe` 而不激活，或把当前进程策略临时设为
`Set-ExecutionPolicy -Scope Process Bypass`；不要全局关闭系统安全策略。

== 运行自测，不只看截图

#code-card("验收命令")[
```bash
python scripts/run_all.py --quick
python -m pytest -q
```
]

第一条命令应输出三周 JSON 摘要，覆盖编号 01 至 73 的全部教学接口；第二条应显示
`5 passed`。如果只看到部分输出，先确认当前目录是 `algorithm-study-plan/`，而不是仓库
根目录或 `src/`。

`scripts/run_all.py` 去掉 `--quick` 后可运行教学规模示例，耗时更长。测试不会修改原始数据，
但会在 `examples/output/` 保留你主动指定的摘要文件。每次改动代码后，至少重跑这两条命令。

#figure(image("figures/chart-architecture.png", width: 100%), caption: [代码、来源和交付物的结构。])

== 四个文件夹分别做什么

#compact-table((25fr, 42fr, 33fr),
  [路径], [内容], [什么时候看],
  [`dist/`], [四份成品 PDF 与完整压缩包], [只想阅读或转交材料],
  [`course-source/`], [Typst 可编辑稿与 PNG 配图], [准备改课程文字或重做 PDF],
  [`src/mcm_algorithms/`], [73 项调用接口], [实现算法和写实验代码],
  [`examples/ tests/ scripts/`], [示例、回归测试与安装/来源工具], [运行、核对和排错],
)

#pagebreak()

= 直接调用与源码核验

== 用统一函数完成第一个结果

把下面代码保存为 `first.py` 并从已激活环境的项目根目录运行。它使用第二列越小越好的设定，
先由熵权求权重，再进入 TOPSIS：

#code-card("first.py")[
```python
from mcm_algorithms import entropy_weight, topsis

scores = [
    [90, 4],
    [80, 3],
    [70, 2],
]
direction = [True, False]

weights = entropy_weight(scores, benefit=direction)
result = topsis(scores, weights=weights, benefit=direction)

print("weights:", weights)
print("scores:", result["scores"])
print("ranking:", result["ranking"])
```
]

运行 `python first.py`。结果中的三个贴近度与原对象一行对应，排名使用从 1 开始的编号。
拿到任何函数结果，先检查形状、方向和边界，再讨论数值是否合理。

== 从 GitHub 检查一个官方实现

课程封装调用官方开源库，`sources.lock.json` 固定了 12 个仓库的发布标签与提交。验证锁定
信息是否仍指向同一提交：

#code-card("核验与查看上游源码")[
```bash
python scripts/fetch_github_sources.py verify
python scripts/fetch_github_sources.py download --package scipy
```
]

第二条命令会把与该发布版本对应的 GitHub 官方归档解压到 `.cache/github-sources/scipy`，缓存已
被 `.gitignore` 排除。想看其他库，把 `scipy` 换成 `networkx`、`scikit-learn`、`statsmodels`、
`pymoo` 等清单中的包名；一次取全部源码会下载很大的仓库，不建议第一次就执行。

`requirements.txt` 使用由这些标签构建的发布包；`requirements-github.txt` 能从锁定提交
直接安装源码，但 NumPy、SciPy、OR-Tools、XGBoost 等编译时间长，仅用于必须查看或修改
上游源码的场景。任何第三方源码仍遵循其自身许可证，课程编写的封装和文档采用 MIT。

== 遇到错误先定位在哪一层

#compact-table((31fr, 35fr, 34fr),
  [现象], [常见原因], [处理],
  [`python` 不存在], [系统只注册了 `py` 或 `python3`], [改用对应命令，再确认版本至少 3.12。],
  [`No module named mcm_algorithms`], [未运行 `pip install -e ".[test]"`], [回到激活环境后重新安装 editable 包。],
  [PowerShell 拒绝激活], [执行策略限制], [仅对当前进程使用 Bypass，或直接调用 `.venv` 中的 python。],
  [安装很慢], [XGBoost 当前包会下载大型运行库], [保持网络稳定等待；不要在安装中重复开多个 pip 进程。],
  [测试数不是 5，或 JSON 少项], [旧版本、错误目录或依赖未装全], [检查 `git status`、路径与 `pip list`，再运行自测。],
  [随机结果每次不同], [函数未传固定种子], [记录 seed 与库版本；课程示例默认使用 42。],
)

#note[不要做的事][
  不要从未知网页复制并执行脚本；不要把私有原始数据上传到外部 Agent；不要为了让结果通过
  而删除输入校验、改变测试断言或删掉失败样本。
]

#pagebreak()

= 四天轮换的协作方式 <roles>

== 每次任务保留一份可交接包

推荐至少三人参与，四人时把验证与记录拆开。每天轮换角色，避免固定一人只会运行代码、另一人
只会读文档。交接包只含六个文件或表：

1. `problem.md`：原始题意、单位、决策时点和不可违反的约束；
2. `contract.yaml`：输入形状、指标方向、参数、随机种子、目标方向；
3. 可运行代码与运行命令；
4. 结果表：一个对象一行，保留中间量而不只留最终排名；
5. 验证记录：基线、内部约束、外部复算和一次扰动；
6. `handoff.md`：未解决的问题、失败日志和需要成员决定的选择。

#compact-table((17fr, 30fr, 28fr, 25fr),
  [角色], [当天主要动作], [必须交出的证据], [复核问题],
  [关系讲清], [把题意缩成变量、目标、状态], [输入/输出契约与一个公式], [变量单位与决策时点一致吗？],
  [实现主责], [写代码、跑小例与基线], [可运行命令和原始结果], [是否有训练测试泄漏？],
  [验证主责], [独立推导、反例、扰动], [第二个数值与翻转条件], [换了公式或实现仍一致吗？],
  [记录与整合], [拼报告、压图、写限制], [一页结论与复现步骤], [不读源码能重做吗？],
)

== 每日流程

*开始前 10 分钟。* 四人各自看当天模型编号和算法函数，独立写出输入、输出与失败条件。
先不要看别人写的计划，防止一个人最早发言后其他人只做确认。

*实现 45 分钟。* 实现主责调用课程函数并保存原始 JSON；关系讲清者另做一个小规模手算；
验证主责选择最简单基线；记录者整理没有解决的冲突。

*交叉复算 25 分钟。* 验证者不看实现者的中间输出，使用原数据重算一个可定位的数值。若结论
不同，不讨论谁更有经验，先交换输入、方向和版本，直到差异被定位。

*结束前 20 分钟。* 每人用一句话回答：我们交付什么、什么算对、结论何时会变、下一步缺少
什么信息。把失败项写入交接文件，不把报错藏到截图外。

== 三周检查点

#compact-table((16fr, 36fr, 48fr),
  [时间], [集中任务], [过关证据],
  [第 7 天], [第一周评价/优化/预测自测], [73 接口中的第一周项全部跑通；能改权重看出排名变化。],
  [第 14 天], [聚类、统计、图与降维阶段考核], [能区分簇内指标、泛化指标和结构约束；有一次独立复算。],
  [第 21 天], [T18 综合交付], [排名、权重、资源分配、扰动和限制形成闭环；三人互换评分。],
)

#warn[进入真题模拟的门槛][
  四人独立面对新题，各用一页写出交付物、变量、算法选择、一个可复算数值和一个反例。
  四人全部能完成，才把课程时间转成完整真题模拟；否则只复习未过关的那一关。
]

#pagebreak()

= 让 Agent 复核，而不是替你做决定 <agent>

== 给 Agent 的最小任务包

Agent 适合做机械复算、代码审查和反例搜索，不适合替你决定题目目标、补造关键假设或直接给
“论文级结论”。把下面模板与原始数据、课程函数名、结果表一起提交：

#code-card("可直接复制的 Agent 指令")[
```text
请作为独立审计员检查数学建模算法任务。目标是发现错误，不是替我润色结论。

原始题意：[粘贴题面，不改写]
原始数据：[文件名或表，说明行列与单位]
我的交付物：[权重/排序/预测/分组/轨迹/路线]
模型与约束：[变量、目标、状态、方向、决策时点]
实现：[函数名、参数、库版本、随机种子]
结果：[数值表和关键图]

要求：
1. 先独立复述输入、输出、单位、方向与时间顺序。
2. 从原始数据重算至少一个关键数值，不读取我的中间过程。
3. 检查形状、边界、守恒、概率、训练测试划分和优化约束。
4. 至少提出一个可能改变结论的反例或扰动，并给出数值结果。
5. 区分“已证明”“只跑了样例”“不能判断”。
6. 输出格式：问题、证据、影响、建议复算步骤。没有证据不要给泛泛建议。
```
]

== 怎样评价 Agent 的回答

#compact-table((28fr, 38fr, 34fr),
  [回答特征], [为什么不够], [要求补充],
  [“结果看起来合理”], [没有数值或独立路径], [给出重算公式、输入与一个数值。],
  [只复述代码注释], [没有验证模型], [从原始题意重建目标与约束。],
  [给出全新函数包], [版本、许可证与来源不明], [只用项目锁定依赖或提供提交与许可证。],
  [只列缺点], [不能确定是否影响决策], [按影响大小排序，并给反例的数值。],
  [运行失败仍下结论], [证据链中断], [贴出错误、环境和最小复现命令。],
)

== 数据与结论的安全边界

- 不把未公开的原始数据、成员姓名、联系方式或内部约束发给外部服务。
- 任务输出必须由本地命令复算；Agent 给出的代码也要在隔离环境中运行。
- 不让 Agent 根据测试集反馈反复调参；验证与测试划分由人提前固定。
- 不让 Agent 擅自修改测试、删除失败点或缩小题面范围。
- 重要结论保留主责、验证者和时间戳，错误也保留在修订日志里。

#figure(image("figures/chart-validation.png", width: 100%), caption: [验证闭环。])

每条审计任务完成后，把可复算的问题与修订写回 `handoff.md`。一次审计的价值不是得到一句
“通过”，而是把隐藏假设变成具体数值和可重复的检查。

#pagebreak()

= 修改内容与重新生成 PDF <rebuild>

成品 PDF 已放在 `dist/`；日常学习不需要重编译。只有修改正文、配图或版式后再执行本节。
Typst 0.15.1 与 Python 3.12+ 环境用于生成本发布。

== 修改映射与索引

`model-to-algorithm.csv` 是 73 项映射的权威表。修改后运行：

#code-card("更新映射与索引")[
```bash
python scripts/render_mapping.py
python scripts/render_course_index.py
```
]

这会在仓库根目录生成 `model-to-algorithm.md`，并更新
`course-source/00-阅读说明与73项总索引.md`。代码函数名改变时，同步更新 CSV、手册和测试；
测试会检查 73 个函数的公开性。

== 配图

#code-card("重新生成配图")[
```bash
python scripts/generate_figures.py
```
]

脚本优先使用 Windows 微软雅黑；其他系统可把环境变量 `MCM_CHINESE_FONT` 设为可用的中文
TrueType/OpenType 字体路径。没有中文字体时图仍可能生成，但中文可能显示为方框，不能直接
发布。

== 编译四份 PDF

安装 Typst 0.15.1 并确保 `typst` 在 `PATH`，同时准备宋体、微软雅黑或同许可中文字体：

#code-card("Linux / WSL 编译")[
```bash
cd course-source
typst compile --font-path /mnt/c/Windows/Fonts 01-算法方法与核心算法.typ ../dist/01-算法方法与核心算法.pdf
typst compile --font-path /mnt/c/Windows/Fonts 02-常用算法查阅手册.typ ../dist/02-常用算法查阅手册.pdf
typst compile --font-path /mnt/c/Windows/Fonts 03-算法练习与真题模拟.typ ../dist/03-算法练习与真题模拟.pdf
typst compile --font-path /mnt/c/Windows/Fonts 04-小组使用说明.typ ../dist/04-小组使用说明.pdf
cd ..
```
]

Windows 把字体路径换成 `C:/Windows/Fonts`。Typst 会报告重复标签、缺图或数学解析错误；
必须修到四条命令都以 0 退出，不能只凭文件存在认定成功。

== 打包并做发布前检查

完整包应包含四份 PDF、`可编辑稿/`（含配图）、全部 Python 代码、对应表、许可证和来源清单。
打包前运行：

#code-card("发布前四步")[
```bash
python scripts/render_mapping.py
python scripts/render_course_index.py
python scripts/run_all.py --quick
python -m pytest -q
```
]

最后人工检查：四份 PDF 都能打开；第 02 册包含 73 项；第 03 册解析数值能由相应用例复算；
压缩包中没有 `.venv`、`.cache`、个人论文或未提交实验；许可证与 `sources.lock.json` 在包内。

== 课程边界

本课程教授如何选择、调用和验证算法，不替代完整的高等数值分析、统计推断或优化理论课程。
真实决策前，仍需检查数据来源、因果含义、隐私、公平性、样本代表性和长期外推风险。把输出转成
建议时，应明确说明假设、误差和对决策的影响；不能把程序运行成功等同于现实结论正确。

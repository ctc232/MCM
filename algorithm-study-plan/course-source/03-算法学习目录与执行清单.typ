#import "style.typ": *

#show: course-document.with(
  title: "数学算法三周自学课程 · 学习目录与执行清单",
  links: (
    (<contents>, "总目录"),
    (<daily>, "21 天目录"),
    (<code>, "代码目录"),
    (<checklist>, "验收打卡"),
  ),
)

#cover(
  title: "学习目录与执行清单",
  subtitle: "数学算法三周自学课程",
  volume: "第三册　/　目录、逐日任务、代码入口与验收记录",
  links: (
    (<contents>, "总目录"),
    (<daily>, "逐日目录"),
    (<code>, "代码目录"),
    (<checklist>, "验收打卡"),
  ),
)

#block(fill: pale-blue, inset: 13pt, width: 100%)[
  本册不再设置练习题目和参考答案，只保留可执行的课程目录。每天按“算法编号 → 直接调用函数
  → 当日产物 → 验收动作”推进；完成后在第 #page-ref(<checklist>) 页起的打卡表登记日期、
  负责人和返工结论。
]

= 整套材料目录 <contents>

#compact-table((18fr, 37fr, 45fr),
  [册次], [内容], [用途],
  [第一册], [算法方法与核心算法], [理解算法选型、数值验证与代码验收方法。],
  [第二册], [常用算法查阅手册], [按 01 至 73 编号查算法、函数、来源和验证重点。],
  [第三册], [学习目录与执行清单], [安排 21 天进度、保存产物并登记验收结果。],
  [独立手册], [算法学习小组使用说明], [安装环境、分角色协作、运行代码和交接材料。],
)

== 三周总目录

#compact-table((16fr, 28fr, 26fr, 30fr),
  [周次], [主题], [覆盖编号], [核心输出],
  [第一周], [评价、优化、预测与分类], [01–26、34–37], [权重、方案、预测、分类结果与基线],
  [第二周], [聚类、统计、降维与图], [38–60], [分组、检验、投影、路线、流和关联表],
  [第三周], [系统、仿真与综合决策], [27–33、61–73], [状态轨迹、情景分布、启发式对照和综合建议],
)

#figure(image("figures/chart-roadmap.png", width: 100%), caption: [21 天学习路线。])

== 算法类别目录

#compact-table((24fr, 18fr, 58fr),
  [类别], [编号], [目录入口],
  [评价算法], [01–06], [权重、排序、关联度、模糊合成],
  [数学优化], [07–12], [线性/整数/非线性/多目标/目标规划与动态规划],
  [回归与时间序列], [13–20], [OLS、多项式、平滑、ARIMA/SARIMA 与 GM(1,1)],
  [机器学习与分类], [21–26、34–37], [树、提升、神经网络、逻辑回归、NB、KNN、SVM],
  [聚类与降维], [38–42、48–51], [K-Means、层次、GMM、FCM、DBSCAN、PCA、SVD、FA、t-SNE],
  [统计检验], [43–47、73], [相关、偏相关、t 检验、ANOVA、卡方与 WLS],
  [图与关联], [52–60], [最短路、最小生成树、流、TSP/VRP、中心性、Apriori],
  [系统与仿真], [27–33、61–66], [递推、ODE、Markov、贝叶斯、蒙特卡洛、排队、CA、ABM],
  [启发式优化], [67–72], [GA、PSO、DE、SA、ACO 与 NSGA-II],
)

#note[使用顺序][
  每天先在本册找到当日目录，再打开第一册的对应推导，遇到函数名和边界条件时查第二册；
  安装或交接有疑问时看独立使用说明。不要从最后一页倒着查目录。
]

#pagebreak()

= 21 天逐日目录 <daily>

#let day-block(
  id: "",
  title: "",
  numbers: "",
  functions: none,
  output: none,
) = block(
  width: 100%,
  inset: (x: 10pt, y: 8pt),
  stroke: (left: 1.7pt + accent),
  fill: rgb("F7FAF9"),
  radius: 1.5pt,
  above: 6pt,
  below: 7pt,
  breakable: true,
)[
  #text(font: "Microsoft YaHei", size: 11.2pt, weight: "bold", fill: accent)[#id]
  #h(8pt)
  #text(font: "Microsoft YaHei", size: 11.2pt, weight: "bold", fill: dark)[#title]
  #h(1fr)
  #text(size: 9.4pt, fill: muted)[编号 #numbers]
  #v(3pt)
  #set par(leading: 0.82em)
  *调用入口*　#functions

  *当日产物*　#output
]

== 第一周　评价、优化与预测

#day-block(
  id: "第 1 天",
  title: "评价与选型",
  numbers: "01–06",
  functions: [`ahp`、`entropy_weight`、`critic_weight`、`topsis`、`gray_relational_analysis`、`fuzzy_comprehensive_evaluation`],
  output: [一份指标方向表、一组权重、一次尺度/方向扰动记录。],
)

#day-block(
  id: "第 2 天",
  title: "规划与多目标",
  numbers: "07–11",
  functions: [`linear_program`、`integer_program`、`nonlinear_program`、`pareto_front`、`goal_program`],
  output: [最优解、目标值、约束回代、求解器状态和支配关系检查。],
)

#day-block(
  id: "第 3 天",
  title: "动态规划与回归",
  numbers: "12–15",
  functions: [`dynamic_programming_knapsack`、`simple_linear_regression`、`multiple_linear_regression`、`polynomial_regression`],
  output: [状态递推表、所选方案、回归系数、预测与残差检查。],
)

#day-block(
  id: "第 4 天",
  title: "时间序列",
  numbers: "16–20",
  functions: [`simple_moving_average`、`exponential_smoothing`、`arima_forecast`、`sarima_forecast`、`gm11_forecast`],
  output: [固定预测起点、多步/滚动预测对照、残差与区间说明。],
)

#day-block(
  id: "第 5 天",
  title: "树、提升与神经网络",
  numbers: "21–26",
  functions: [`decision_tree_fit_predict`、`random_forest_fit_predict`、`gbdt_fit_predict`、`xgboost_fit_predict`、`feedforward_nn_fit_predict`、`lstm_encode`],
  output: [训练/验证划分、模型基线、随机种子和收敛记录。],
)

#day-block(
  id: "第 6 天",
  title: "分类基线",
  numbers: "34–37",
  functions: [`logistic_regression_fit_predict`、`naive_bayes_fit_predict`、`knn_fit_predict`、`svm_fit_predict`],
  output: [混淆矩阵、精确率/召回率、阈值改变后的误报与漏报。],
)

#day-block(
  id: "第 7 天",
  title: "第一周整理",
  numbers: "01–26、34–37",
  functions: [`scripts/run_all.py --quick`、`pytest -q`],
  output: [第一周目录清单、失败日志、一个基线和一次复算结论。],
)

== 第二周　聚类、统计、降维与图

#day-block(
  id: "第 8 天",
  title: "聚类",
  numbers: "38–42",
  functions: [`kmeans_fit_predict`、`hierarchical_clustering`、`gaussian_mixture_fit_predict`、`fcm_fit_predict`、`dbscan_fit_predict`],
  output: [标准化记录、簇标签、簇数/半径设置和初始化稳定性。],
)

#day-block(
  id: "第 9 天",
  title: "统计检验",
  numbers: "43–47",
  functions: [`correlation_analysis`、`partial_correlation`、`t_test`、`anova`、`chi_square_independence`],
  output: [零假设、检验统计量、显著水平、效应量或限制说明。],
)

#day-block(
  id: "第 10 天",
  title: "降维",
  numbers: "48–51",
  functions: [`pca_analysis`、`svd_analysis`、`factor_analysis`、`tsne_analysis`],
  output: [中心化/缩放方式、解释方差、载荷与可视化随机种子。],
)

#day-block(
  id: "第 11 天",
  title: "图与流",
  numbers: "52–56",
  functions: [`dijkstra`、`floyd_warshall`、`mst_kruskal`、`max_flow`、`min_cost_flow`],
  output: [邻接关系、边权/容量、路径长度、流守恒或供给平衡。],
)

#day-block(
  id: "第 12 天",
  title: "路径、网络与关联",
  numbers: "57–60",
  functions: [`tsp_dp`、`vrp_ortools`、`complex_network_centrality`、`apriori`],
  output: [闭合路线、车辆容量、中心性口径、频繁项集与规则表。],
)

#day-block(
  id: "第 13 天",
  title: "跨方法整合",
  numbers: "38–60",
  functions: [按当日方法组合调用第二册函数],
  output: [简单基线、一个跨方法结果表和一份失败/返工日志。],
)

#day-block(
  id: "第 14 天",
  title: "第二周整理",
  numbers: "38–60",
  functions: [`scripts/run_all.py --quick`、`pytest -q`],
  output: [分组与统计结论、图/网络读数、独立复算和指标口径说明。],
)

== 第三周　系统、仿真与综合决策

#day-block(
  id: "第 15 天",
  title: "差分方程与 ODE",
  numbers: "27–30",
  functions: [`difference_equation`、`ode_model`、`malthus_model`、`logistic_model`],
  output: [状态递推、时间网格、容量/增长率参数和守恒检查。],
)

#day-block(
  id: "第 16 天",
  title: "相互作用与状态转移",
  numbers: "31–33",
  functions: [`lotka_volterra`、`sir_model`、`markov_chain`],
  output: [非负/概率检查、参数含义、稳态或长期状态解释。],
)

#day-block(
  id: "第 17 天",
  title: "贝叶斯与蒙特卡洛",
  numbers: "61–62",
  functions: [`bayesian_update`、`monte_carlo_simulation`],
  output: [先验/后验、抽样次数、随机种子、标准误和重复实验。],
)

#day-block(
  id: "第 18 天",
  title: "排队、事件与元胞",
  numbers: "63–65",
  functions: [`mm1_queue`、`discrete_event_queue_simulation`、`cellular_automaton`],
  output: [稳态指标、事件时间、服务器数量、邻域规则与边界条件。],
)

#day-block(
  id: "第 19 天",
  title: "个体与群体搜索",
  numbers: "66–68",
  functions: [`agent_based_sir`、`genetic_algorithm`、`particle_swarm`],
  output: [群体计数、目标值、变量界线、多次随机种子和基线。],
)

#day-block(
  id: "第 20 天",
  title: "启发式、多目标与估计",
  numbers: "69–73",
  functions: [`differential_evolution_optimize`、`simulated_annealing`、`ant_colony_tsp`、`nsga2_minimize`、`weighted_least_squares`],
  output: [收敛/失败次数、支配关系、权重来源和可行解回填。],
)

#day-block(
  id: "第 21 天",
  title: "综合交付",
  numbers: "01–73",
  functions: [运行脚本、测试与来源核验],
  output: [模型契约、可运行命令、数值表、图、基线、扰动和交接说明。],
)

#pagebreak()

= 代码与产物目录 <code>

== 代码目录

#compact-table((30fr, 70fr),
  [路径], [目录内容],
  [`src/mcm_algorithms/`], [73 项函数的统一入口；按评价、优化、回归、机器学习、统计、图、系统、仿真与启发式分文件。],
  [`examples/`], [三周教学示例与统一运行入口；用 `--quick` 缩小随机算法参数。],
  [`tests/`], [5 项回归测试；检查 73 项映射、来源锁定、已知小例和全量接口。],
  [`scripts/`], [安装、来源验证、目录生成、配图和 PDF 构建脚本。],
  [`course-source/`], [四册可编辑 Typst 稿、样式、总索引和配图。],
  [`dist/`], [四份成品 PDF 与完整压缩包。],
  [`sources.lock.json`], [12 个 GitHub 官方项目的版本、标签、提交与许可证。],
)

== 建议保留的交付目录

每组每天建议建立一个连续日期目录，不覆盖旧结果：

```text
week-01/
  day-01/
    contract.md
    run.json
    result.csv
    verify.md
  day-02/
  ...
handoff.md
```

`contract.md` 写变量、单位、方向、决策时点；`run.json` 保存函数参数与随机种子；
`result.csv` 保留对象顺序；`verify.md` 写基线、复算和扰动；`handoff.md` 记录尚未解决的事项。

== 统一运行入口

#code-card("启动与自测")[
```bash
python -m pip install -e ".[test]"
python scripts/run_all.py --quick
python -m pytest -q
```
]

#code-card("查看官方 GitHub 源码")[
```bash
python scripts/fetch_github_sources.py verify
python scripts/fetch_github_sources.py download --package networkx
```
]

== 每日保存顺序

1. 先保存原始数据和参数，不在原表上手改；
2. 再运行函数，把输出数组与对象顺序一起保存；
3. 写一条结构检查，例如行和、流量守恒、残差或范围；
4. 换一条基线或另一实现复算一个数值；
5. 最后写结论与限制，不用截图代替数据文件。

#pagebreak()

= 验收标准与 21 天打卡表 <checklist>

== 每项结果的验收目录

#compact-table((23fr, 42fr, 35fr),
  [检查项], [看到什么才算完成], [留下的文件或证据],
  [契约], [单位、方向、变量和决策时点清楚], [`contract.md`],
  [可运行], [同一命令在固定环境可重复运行], [运行命令与版本],
  [数值], [至少一个关键值能独立复算], [中间表或基线表],
  [结构], [约束、形状、守恒、概率或可行性满足], [检查结果与差值],
  [扰动], [改变一项关键输入后知道结论何时翻转], [扰动对照表],
  [交接], [另一位成员不读源码也能重现], [`handoff.md`],
)

== 三周阶段产物

#compact-table((16fr, 38fr, 46fr),
  [节点], [应形成的目录], [验收动作],
  [第 7 天], [第一周目录、基线与预测/分类对照], [运行 quick 脚本和测试，交换复算。],
  [第 14 天], [聚类、检验、降维和图网络对照], [核对形状、方向、容量和统计口径。],
  [第 21 天], [完整模型契约与综合建议], [三段交付：主结果、验证证据、限制与返工项。],
)

== 21 天打卡表

表中只记录学习与交付，不设置考试题目。每行完成后在“状态”栏写“完成”或“返工”，返工项
写清缺少的证据。

#compact-table((10fr, 18fr, 28fr, 24fr, 20fr),
  [日], [日期], [目录重点], [负责人], [状态],
  [D1], [], [评价 01–06], [], [],
  [D2], [], [优化 07–11], [], [],
  [D3], [], [DP 与回归 12–15], [], [],
  [D4], [], [时间序列 16–20], [], [],
  [D5], [], [树与网络 21–26], [], [],
  [D6], [], [分类 34–37], [], [],
  [D7], [], [第一周整理], [], [],
  [D8], [], [聚类 38–42], [], [],
  [D9], [], [统计 43–47], [], [],
  [D10], [], [降维 48–51], [], [],
  [D11], [], [图与流 52–56], [], [],
  [D12], [], [路径与关联 57–60], [], [],
  [D13], [], [跨方法整合], [], [],
  [D14], [], [第二周整理], [], [],
  [D15], [], [ODE 与增长 27–30], [], [],
  [D16], [], [动力学与 Markov 31–33], [], [],
  [D17], [], [贝叶斯与蒙特卡洛 61–62], [], [],
  [D18], [], [排队、事件与 CA 63–65], [], [],
  [D19], [], [ABM、GA 与 PSO 66–68], [], [],
  [D20], [], [启发式与估计 69–73], [], [],
  [D21], [], [综合交付], [], [],
)

#note[完成标准][
  能运行、能复算、能说明假设、能指出返工点，四件事都出现再勾选“完成”。
  对随机算法至少保留一个正确种子；对优化问题至少保留一个可行解；对预测任务至少保留一个
  未参与拟合的评价段。
]

#warn[交接底线][
  不把未提交的工作、个人论文、外部临时下载或含隐私数据放在课程目录中。
  任何结论若没有数值证据、复算路径或限制说明，应退回“返工”而不是写“基本完成”。
]

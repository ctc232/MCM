# 73 项模型—算法对应表

本表从 `model-to-algorithm.csv` 生成。编号与《数学建模三周自学课程》保持一致。“直接调用函数”均从 `mcm_algorithms` 导入；主要开源来源的版本、标签和许可证见 `sources.lock.json` 与 `THIRD_PARTY.md`。

| 教学次序 | 模型 | 对应算法 | 直接调用函数 | 主要开源来源 | 层级 |
|---|---|---|---|---|---|
| 01 | 层次分析法（AHP） | 特征向量定权与一致性检验 | `ahp` | NumPy / SciPy | 精读 |
| 02 | 熵权法 | 信息熵差异赋权 | `entropy_weight` | NumPy | 精读 |
| 03 | CRITIC 赋权法 | 对比强度与冲突性赋权 | `critic_weight` | NumPy | 重点 |
| 04 | 优劣解距离法（TOPSIS） | 理想点距离与贴近度排序 | `topsis` | NumPy | 精读 |
| 05 | 灰色关联分析 | 参考序列关联度 | `gray_relational_analysis` | NumPy | 重点 |
| 06 | 模糊综合评价法 | 模糊关系矩阵合成 | `fuzzy_comprehensive_evaluation` | NumPy | 重点 |
| 07 | 线性规划 | 单纯形/内点法 | `linear_program` | SciPy HiGHS | 精读 |
| 08 | 整数规划与 0-1 规划 | 分支定界与割平面 | `integer_program` | SciPy HiGHS | 精读 |
| 09 | 非线性规划 | 梯度型约束优化 | `nonlinear_program` | SciPy | 重点 |
| 10 | 多目标规划 | Pareto 非支配筛选 | `pareto_front` | NumPy | 重点 |
| 11 | 目标规划 | 偏差变量线性化 | `goal_program` | SciPy HiGHS | 拓展 |
| 12 | 动态规划 | 状态转移与 0-1 背包 | `dynamic_programming_knapsack` | NumPy | 重点 |
| 13 | 一元线性回归 | 最小二乘正规方程 | `simple_linear_regression` | statsmodels | 重点 |
| 14 | 多元线性回归 | 多解释变量 OLS | `multiple_linear_regression` | statsmodels | 精读 |
| 15 | 多项式回归 | 多项式特征最小二乘 | `polynomial_regression` | scikit-learn | 拓展 |
| 16 | 简单移动平均法 | 滚动窗口平均 | `simple_moving_average` | NumPy | 重点 |
| 17 | 指数平滑法 | 单指数递推 | `exponential_smoothing` | NumPy | 精读 |
| 18 | 自回归积分滑动平均模型（ARIMA） | 差分与 ARMA 极大似然 | `arima_forecast` | statsmodels | 精读 |
| 19 | 季节性自回归积分滑动平均模型（SARIMA） | 季节差分与 SARIMA | `sarima_forecast` | statsmodels | 重点 |
| 20 | 灰色预测模型（GM(1,1)） | 一次累加与灰微分拟合 | `gm11_forecast` | NumPy | 拓展 |
| 21 | 决策树 | CART 递归划分 | `decision_tree_fit_predict` | scikit-learn | 重点 |
| 22 | 随机森林 | Bootstrap 与袋装决策树 | `random_forest_fit_predict` | scikit-learn | 重点 |
| 23 | 梯度提升树（GBDT） | 逐轮拟合负梯度 | `gbdt_fit_predict` | scikit-learn | 重点 |
| 24 | XGBoost | 正则化二阶提升树 | `xgboost_fit_predict` | XGBoost | 拓展 |
| 25 | 前馈神经网络 | 多层感知机反向传播 | `feedforward_nn_fit_predict` | scikit-learn | 拓展 |
| 26 | 长短期记忆网络（LSTM） | LSTM 门控序列编码 | `lstm_encode` | NumPy | 拓展 |
| 27 | 差分方程模型 | 离散状态递推 | `difference_equation` | NumPy | 精读 |
| 28 | 常微分方程模型 | RK45 自适应积分 | `ode_model` | SciPy | 精读 |
| 29 | 指数增长模型（Malthus） | 指数闭式解 | `malthus_model` | NumPy | 拓展 |
| 30 | Logistic 增长模型 | Logistic 闭式解 | `logistic_model` | NumPy | 重点 |
| 31 | 捕食者与被捕食者模型（Lotka-Volterra） | 耦合 ODE 数值积分 | `lotka_volterra` | SciPy | 拓展 |
| 32 | SIR 模型 | 仓室 ODE 数值积分 | `sir_model` | SciPy | 拓展 |
| 33 | 马尔可夫链 | 状态转移矩阵迭代 | `markov_chain` | NumPy | 精读 |
| 34 | 逻辑回归 | Logit 极大似然与正则化 | `logistic_regression_fit_predict` | scikit-learn | 精读 |
| 35 | 朴素贝叶斯分类器 | 条件独立高斯似然 | `naive_bayes_fit_predict` | scikit-learn | 拓展 |
| 36 | K 近邻算法（KNN） | 距离邻域投票 | `knn_fit_predict` | scikit-learn | 拓展 |
| 37 | 支持向量机（SVM） | 核函数最大间隔分类 | `svm_fit_predict` | scikit-learn | 重点 |
| 38 | K 均值聚类（K-Means） | Lloyd 分配—更新 | `kmeans_fit_predict` | scikit-learn | 精读 |
| 39 | 层次聚类 | 凝聚合并与连接准则 | `hierarchical_clustering` | scikit-learn | 拓展 |
| 40 | 高斯混合模型（GMM） | EM 参数估计 | `gaussian_mixture_fit_predict` | scikit-learn | 拓展 |
| 41 | 模糊 C 均值聚类（FCM） | 隶属度交替优化 | `fcm_fit_predict` | 课程实现 | 拓展 |
| 42 | 密度聚类（DBSCAN） | 核心点与密度可达 | `dbscan_fit_predict` | scikit-learn | 重点 |
| 43 | 相关分析 | Pearson/Spearman 相关 | `correlation_analysis` | SciPy | 重点 |
| 44 | 偏相关分析 | 线性残差化偏相关 | `partial_correlation` | statsmodels/SciPy | 拓展 |
| 45 | t 检验 | 单样本与双样本 t 统计量 | `t_test` | SciPy | 重点 |
| 46 | 单因素方差分析（ANOVA） | F 检验分解组间方差 | `anova` | SciPy | 拓展 |
| 47 | 卡方独立性检验 | 期望频数与卡方统计量 | `chi_square_independence` | SciPy | 拓展 |
| 48 | 主成分分析（PCA） | 协方差特征分解/SVD | `pca_analysis` | NumPy | 重点 |
| 49 | 奇异值分解（SVD） | 截断奇异值分解 | `svd_analysis` | NumPy | 拓展 |
| 50 | 因子分析 | 潜变量似然估计 | `factor_analysis` | scikit-learn | 拓展 |
| 51 | t 分布随机邻域嵌入（t-SNE） | 条件概率与 KL 降维 | `tsne_analysis` | scikit-learn | 拓展 |
| 52 | Dijkstra 算法 | 非负权单源最短路 | `dijkstra` | NetworkX | 精读 |
| 53 | Floyd-Warshall 算法 | 所有点对最短路 | `floyd_warshall` | NetworkX/NumPy | 拓展 |
| 54 | 最小生成树（Kruskal 算法） | 排序加并查集 | `mst_kruskal` | 课程实现 | 重点 |
| 55 | 最大流模型 | 残量网络最大流 | `max_flow` | NetworkX | 重点 |
| 56 | 最小费用流模型 | 容量约束网络线性规划 | `min_cost_flow` | SciPy HiGHS | 重点 |
| 57 | 旅行商问题（TSP） | Held-Karp 状态压缩 DP | `tsp_dp` | 课程实现 | 拓展 |
| 58 | 车辆路径问题（VRP） | 容量约束路径搜索 | `vrp_ortools` | OR-Tools | 重点 |
| 59 | 复杂网络中心性分析 | 度/介数/接近/特征向量 | `complex_network_centrality` | NetworkX | 拓展 |
| 60 | Apriori 算法 | 频繁项集与规则生成 | `apriori` | 课程实现 | 拓展 |
| 61 | 贝叶斯更新 | Beta-二项共轭更新 | `bayesian_update` | NumPy | 重点 |
| 62 | 蒙特卡洛模拟 | 随机抽样与统计估计 | `monte_carlo_simulation` | NumPy | 精读 |
| 63 | M/M/1 排队模型 | 生灭过程稳态公式 | `mm1_queue` | NumPy | 重点 |
| 64 | 离散事件仿真 | 事件时间推进与服务器堆 | `discrete_event_queue_simulation` | 课程实现 | 拓展 |
| 65 | 元胞自动机（CA） | 邻域规则同步更新 | `cellular_automaton` | NumPy | 拓展 |
| 66 | 多智能体模型（ABM） | 个体状态与接触传播 | `agent_based_sir` | 课程实现 | 拓展 |
| 67 | 遗传算法（GA） | 选择交叉变异 | `genetic_algorithm` | 课程实现 | 拓展 |
| 68 | 粒子群优化算法（PSO） | 惯性速度与群体记忆 | `particle_swarm` | 课程实现 | 拓展 |
| 69 | 差分进化算法（DE） | 差分变异与贪婪选择 | `differential_evolution_optimize` | SciPy | 拓展 |
| 70 | 模拟退火算法（SA） | Metropolis 接受准则 | `simulated_annealing` | 课程实现 | 拓展 |
| 71 | 蚁群算法（ACO） | 信息素与启发式边选择 | `ant_colony_tsp` | 课程实现 | 拓展 |
| 72 | 非支配排序遗传算法（NSGA-II） | 快速非支配排序与拥挤距离 | `nsga2_minimize` | pymoo | 拓展 |
| 73 | 加权最小二乘法（WLS） | 方差异方差加权 OLS | `weighted_least_squares` | statsmodels | 重点 |

## 按 21 天编排

### 第 1 天（第 1 周）：01、02、03、04、05、06

层次分析法（AHP） → 特征向量定权与一致性检验；熵权法 → 信息熵差异赋权；CRITIC 赋权法 → 对比强度与冲突性赋权；优劣解距离法（TOPSIS） → 理想点距离与贴近度排序；灰色关联分析 → 参考序列关联度；模糊综合评价法 → 模糊关系矩阵合成。

### 第 2 天（第 1 周）：07、08、09、10、11

线性规划 → 单纯形/内点法；整数规划与 0-1 规划 → 分支定界与割平面；非线性规划 → 梯度型约束优化；多目标规划 → Pareto 非支配筛选；目标规划 → 偏差变量线性化。

### 第 3 天（第 1 周）：12、13、14、15

动态规划 → 状态转移与 0-1 背包；一元线性回归 → 最小二乘正规方程；多元线性回归 → 多解释变量 OLS；多项式回归 → 多项式特征最小二乘。

### 第 4 天（第 1 周）：16、17、18、19、20

简单移动平均法 → 滚动窗口平均；指数平滑法 → 单指数递推；自回归积分滑动平均模型（ARIMA） → 差分与 ARMA 极大似然；季节性自回归积分滑动平均模型（SARIMA） → 季节差分与 SARIMA；灰色预测模型（GM(1,1)） → 一次累加与灰微分拟合。

### 第 5 天（第 1 周）：21、22、23、24、25、26

决策树 → CART 递归划分；随机森林 → Bootstrap 与袋装决策树；梯度提升树（GBDT） → 逐轮拟合负梯度；XGBoost → 正则化二阶提升树；前馈神经网络 → 多层感知机反向传播；长短期记忆网络（LSTM） → LSTM 门控序列编码。

### 第 6 天（第 1 周）：34、35、36、37

逻辑回归 → Logit 极大似然与正则化；朴素贝叶斯分类器 → 条件独立高斯似然；K 近邻算法（KNN） → 距离邻域投票；支持向量机（SVM） → 核函数最大间隔分类。

### 第 8 天（第 2 周）：38、39、40、41、42

K 均值聚类（K-Means） → Lloyd 分配—更新；层次聚类 → 凝聚合并与连接准则；高斯混合模型（GMM） → EM 参数估计；模糊 C 均值聚类（FCM） → 隶属度交替优化；密度聚类（DBSCAN） → 核心点与密度可达。

### 第 9 天（第 2 周）：43、44、45、46、47

相关分析 → Pearson/Spearman 相关；偏相关分析 → 线性残差化偏相关；t 检验 → 单样本与双样本 t 统计量；单因素方差分析（ANOVA） → F 检验分解组间方差；卡方独立性检验 → 期望频数与卡方统计量。

### 第 10 天（第 2 周）：48、49、50、51

主成分分析（PCA） → 协方差特征分解/SVD；奇异值分解（SVD） → 截断奇异值分解；因子分析 → 潜变量似然估计；t 分布随机邻域嵌入（t-SNE） → 条件概率与 KL 降维。

### 第 11 天（第 2 周）：52、53、54、55、56

Dijkstra 算法 → 非负权单源最短路；Floyd-Warshall 算法 → 所有点对最短路；最小生成树（Kruskal 算法） → 排序加并查集；最大流模型 → 残量网络最大流；最小费用流模型 → 容量约束网络线性规划。

### 第 12 天（第 2 周）：57、58、59、60

旅行商问题（TSP） → Held-Karp 状态压缩 DP；车辆路径问题（VRP） → 容量约束路径搜索；复杂网络中心性分析 → 度/介数/接近/特征向量；Apriori 算法 → 频繁项集与规则生成。

### 第 15 天（第 3 周）：27、28、29、30

差分方程模型 → 离散状态递推；常微分方程模型 → RK45 自适应积分；指数增长模型（Malthus） → 指数闭式解；Logistic 增长模型 → Logistic 闭式解。

### 第 16 天（第 3 周）：31、32、33

捕食者与被捕食者模型（Lotka-Volterra） → 耦合 ODE 数值积分；SIR 模型 → 仓室 ODE 数值积分；马尔可夫链 → 状态转移矩阵迭代。

### 第 17 天（第 3 周）：61、62

贝叶斯更新 → Beta-二项共轭更新；蒙特卡洛模拟 → 随机抽样与统计估计。

### 第 18 天（第 3 周）：63、64、65

M/M/1 排队模型 → 生灭过程稳态公式；离散事件仿真 → 事件时间推进与服务器堆；元胞自动机（CA） → 邻域规则同步更新。

### 第 19 天（第 3 周）：66、67、68

多智能体模型（ABM） → 个体状态与接触传播；遗传算法（GA） → 选择交叉变异；粒子群优化算法（PSO） → 惯性速度与群体记忆。

### 第 20 天（第 3 周）：69、70、71、72、73

差分进化算法（DE） → 差分变异与贪婪选择；模拟退火算法（SA） → Metropolis 接受准则；蚁群算法（ACO） → 信息素与启发式边选择；非支配排序遗传算法（NSGA-II） → 快速非支配排序与拥挤距离；加权最小二乘法（WLS） → 方差异方差加权 OLS。

#import "style.typ": *

#show: course-document.with(
  title: "数学算法三周自学课程 · 常用算法查阅手册",
  links: (
    (<quick>, "速查"),
    (<evaluation>, "评价优化"),
    (<predict>, "预测统计"),
    (<systems>, "系统决策"),
  ),
)

#cover(
  title: "常用算法查阅手册",
  subtitle: "数学算法三周自学课程",
  volume: "第二册　/　73 项模型—算法—函数—来源速查",
  links: (
    (<quick>, "选型"),
    (<evaluation>, "评价与优化"),
    (<predict>, "预测与图论"),
    (<systems>, "系统与仿真"),
  ),
)

#let handbook(
  number,
  name,
  meta,
  algorithm,
  source,
  api,
  when,
  check,
) = block(above: 9pt, below: 10pt, breakable: false)[
  #heading(level: 2)[#number　#name]
  #text(size: 8.9pt, fill: muted, font: "Microsoft YaHei")[#meta]
  #v(-3pt)
  *对应算法*　#algorithm　　*主要来源*　#source

  *直接调用*　#raw(api)　　*适用*　#when

  *验证重点*　#check
]

= 先按输出选，再查编号 <quick>

手册与第一册的 73 个模型编号完全一致。先确定最终交付物：权重、排序、可行方案、未来值、
类别、分组、轨迹、事件、路线还是概率。再查本节的选型表；凡遇到“训练得分高”，先问是否
有独立留出集；凡遇到启发式，先问是否已回填约束并与基线比较。

#compact-table((23fr, 30fr, 47fr),
  [输出形态], [算法族], [首先检查],
  [权重或综合得分], [AHP、熵权、CRITIC], [指标方向、判断矩阵一致性、权重是否随尺度改变。],
  [方案排序], [TOPSIS、灰色关联], [正负理想点、对象行列、权重和是否健康。],
  [可行决策], [LP/MILP/NLP/目标规划/DP], [约束回代、变量类型、目标方向、局部最优。],
  [未来数值], [回归、平滑、ARIMA/SARIMA、GM], [预测起点、残差、留出、外推范围。],
  [类别或概率], [逻辑回归、NB、KNN、SVM、树、NN], [阈值、误报/漏报、校准、训练测试泄漏。],
  [未知分组], [K-Means、层次、GMM、FCM、DBSCAN], [标准化、簇数、初始化、噪声、稳定性。],
  [轨迹或情景], [ODE、Markov、MC、排队、DES、CA、ABM], [步长、守恒、概率、半径、随机种子。],
  [路径或网络], [Dijkstra、Floyd、MST、流、TSP、VRP], [边权、容量、闭环、每点访问、上下界。],
)

#warn[不要倒推选型][
  不要从“我会某个算法”开始匹配题目。先写出最终输出和评价标准，再选择精度、规模、
  可解释性能够满足要求的最小方案。能穷举就不必启发式，能线性化就不先做全局黑箱。
]

#note[函数返回值][
  所有公开函数均从 `mcm_algorithms` 导入。结果为字典时，字段名对应本册已验证含义；
  返回的数组不会擅自调整对象顺序。遇到 NaN、形状不符或无可行解，函数会抛出异常或
  带状态的错误，不应删掉校验后继续。
]

#pagebreak()

= 评价与优化　01 至 12 <evaluation>

#handbook(
  "01",
  "层次分析法（AHP）",
  "评价模型　/　精读　/　第 1 周第 1 天",
  "正互反矩阵最大特征向量与一致性比例",
  "NumPy / SciPy",
  "ahp(matrix)",
  "专家能做两两比较且指标层级清楚时。",
  "矩阵为正互反；权重和为 1；核对 lambda_max、CI、CR；改变量纲不应改变判断矩阵。",
)

#handbook(
  "02",
  "熵权法",
  "评价模型　/　精读　/　第 1 周第 1 天",
  "标准化后按信息熵差异赋权",
  "NumPy",
  "entropy_weight(matrix, benefit)",
  "多对象之间有明显离散差异、希望数据客观赋权时。",
  "先确认越大越好/越小越好；恒定列权重应为 0；权重非负和为 1；复制列不增加独立信息。",
)

#handbook(
  "03",
  "CRITIC 赋权法",
  "评价模型　/　重点　/　第 1 周第 1 天",
  "对比强度乘以指标冲突性",
  "NumPy",
  "critic_weight(matrix, benefit)",
  "指标之间相关较强，需要降低重复信息影响时。",
  "检查样本标准差；高相关指标应被削弱；尺度变换不得改变结论；与熵权差异要有解释。",
)

#handbook(
  "04",
  "优劣解距离法（TOPSIS）",
  "评价模型　/　精读　/　第 1 周第 1 天",
  "正负理想点欧氏距离与贴近度",
  "NumPy",
  "topsis(matrix, weights, benefit)",
  "需要按多个同向化指标给候选项排序时。",
  "理想点方向正确；贴近度在 0 到 1；对象顺序改变时结果随对象走；权重改变时报告翻转点。",
)

#handbook(
  "05",
  "灰色关联分析",
  "评价模型　/　重点　/　第 1 周第 1 天",
  "参考序列与候选序列的关联系数平均",
  "NumPy",
  "gray_relational_analysis(reference, candidates, rho)",
  "小样本、序列形态相似度比较时。",
  "rho 在 0 到 1；参考序列长度等于候选列数；完全一致候选关联度为 1；核对标准化口径。",
)

#handbook(
  "06",
  "模糊综合评价法",
  "评价模型　/　重点　/　第 1 周第 1 天",
  "权重与模糊关系矩阵合成",
  "NumPy",
  "fuzzy_comprehensive_evaluation(weights, relation)",
  "评价语言为“优、良、差”等模糊等级时。",
  "权重非负和为 1；关系矩阵行/列含义明确且元素在 0 到 1；合成后总和保持 1。",
)

#handbook(
  "07",
  "线性规划",
  "优化模型　/　精读　/　第 1 周第 2 天",
  "单纯形/内点法；HiGHS 后端",
  "SciPy",
  "linear_program(objective, A_ub, b_ub, bounds)",
  "目标与约束均可线性表达且变量连续时。",
  "把最优解回代所有约束；最大化方向正确；状态为最优；检查退化、无界和冗余约束。",
)

#handbook(
  "08",
  "整数规划与 0-1 规划",
  "优化模型　/　精读　/　第 1 周第 2 天",
  "分支定界、割平面与 MILP",
  "SciPy HiGHS",
  "integer_program(objective, A_ub, b_ub, bounds, binary)",
  "数量只能取整数，或存在是否开工的 0-1 决策时。",
  "核对变量类型和整数性；二进制变量上界为 1；最优值回代；设置合理时间限制与最优间隙。",
)

#handbook(
  "09",
  "非线性规划",
  "优化模型　/　重点　/　第 1 周第 2 天",
  "梯度、拟牛顿与约束迭代",
  "SciPy",
  "nonlinear_program(function, x0, bounds, constraints)",
  "目标或约束含平方、指数、乘积等非线性项时。",
  "多初值比较；检查约束残差、梯度/停止准则；局部最优不等于全局；必要时缩放变量。",
)

#handbook(
  "10",
  "多目标规划",
  "优化模型　/　重点　/　第 1 周第 2 天",
  "支配关系与 Pareto 前沿筛选",
  "NumPy",
  "pareto_front(objectives, minimize)",
  "目标互相冲突，不能先拍成一个权重时。",
  "目标方向统一；逐点做全对比较；被支配点必须删除；最终选择要说明偏好或约束。",
)

#handbook(
  "11",
  "目标规划",
  "优化模型　/　拓展　/　第 1 周第 2 天",
  "正负偏差变量线性化与加权最小化",
  "SciPy HiGHS",
  "goal_program(coefficients, target, weights)",
  "不能精确达到多个目标，需度量偏离程度时。",
  "偏差变量非负；目标等式方向正确；权重之和可归一；检查哪个目标承担主要偏差。",
)

#handbook(
  "12",
  "动态规划",
  "优化模型　/　重点　/　第 1 周第 3 天",
  "状态、决策、转移与边界递推",
  "NumPy（课程实现）",
  "dynamic_programming_knapsack(values, weights, capacity)",
  "能分阶段做决策，且未来只依赖当前状态时。",
  "验证最优子结构和无后效性；用穷举核对小例；从终态恢复选择；容量单位必须为整数。",
)

#pagebreak()

= 回归、机器学习与分类　13 至 26、34 至 37 <predict>

#handbook(
  "13",
  "一元线性回归",
  "回归　/　重点　/　第 1 周第 3 天",
  "最小二乘与正规方程",
  "statsmodels",
  "simple_linear_regression(x, y)",
  "一个解释变量与响应近似线性关系时。",
  "残差和、残差与 x 内积接近 0；至少检查散点与残差；外推范围之外的预测要标记。",
)

#handbook(
  "14",
  "多元线性回归",
  "回归　/　精读　/　第 1 周第 3 天",
  "多变量 OLS 与诊断",
  "statsmodels",
  "multiple_linear_regression(X, y)",
  "多个解释变量共同预测连续响应时。",
  "检查设计矩阵秩、共线性、残差图；比较训练与留出 R²；系数单位与解释一致。",
)

#handbook(
  "15",
  "多项式回归",
  "回归　/　拓展　/　第 1 周第 3 天",
  "多项式特征的最小二乘",
  "scikit-learn",
  "polynomial_regression(x, y, degree)",
  "响应有明显弯曲，但样本足以支持高阶项时。",
  "比较不同阶数的留出误差；检查两端外推；高次项可能因尺度造成病态。",
)

#handbook(
  "16",
  "简单移动平均法",
  "时间序列　/　重点　/　第 1 周第 4 天",
  "固定窗口滚动平均",
  "NumPy",
  "simple_moving_average(series, window, horizon)",
  "短期平稳且没有明显趋势/季节性的序列。",
  "窗口不能包含未来值；预测值重复末窗均值；比较上期值和历史均值基线。",
)

#handbook(
  "17",
  "指数平滑法",
  "时间序列　/　精读　/　第 1 周第 4 天",
  "递推水平估计",
  "NumPy",
  "exponential_smoothing(series, alpha, horizon)",
  "持续水平且希望近期观测权重更大时。",
  "alpha 在 0 到 1；固定起点做滚动；与上期值、移动平均比较；alpha 需用训练段选择。",
)

#handbook(
  "18",
  "ARIMA",
  "时间序列　/　精读　/　第 1 周第 4 天",
  "差分、自回归与移动平均极大似然",
  "statsmodels",
  "arima_forecast(series, order, horizon)",
  "差分后近似平稳的短/中期单序列预测。",
  "p、d、q 含义正确；检查残差和新信息；滚动一步与多步分别评价；区间宽度合理。",
)

#handbook(
  "19",
  "SARIMA",
  "时间序列　/　重点　/　第 1 周第 4 天",
  "季节差分与 SARIMA",
  "statsmodels",
  "sarima_forecast(series, order, seasonal_order, horizon)",
  "已确认周期依赖且至少有多个完整周期时。",
  "周期 s 与样本长度匹配；对照非季节模型；避免过度参数；固定季节起点评价。",
)

#handbook(
  "20",
  "灰色预测 GM(1,1)",
  "时间序列　/　拓展　/　第 1 周第 4 天",
  "一次累加、灰微分参数估计与还原",
  "NumPy（课程实现）",
  "gm11_forecast(series, horizon)",
  "正数、样本很短且增长形态较平滑时。",
  "原始序列为正；核对参数 a、还原差分；留出末项检验；短期外推，不替代长期因果模型。",
)

#pagebreak()

#handbook(
  "21",
  "决策树",
  "机器学习　/　重点　/　第 1 周第 5 天",
  "CART 递归分裂",
  "scikit-learn",
  "decision_tree_fit_predict(X, y, task)",
  "需要可解释规则或非线性交互时。",
  "限制深度与叶样本；训练得分不能当泛化；改变种子/深度看结构稳定性；检查类别编码。",
)

#handbook(
  "22",
  "随机森林",
  "机器学习　/　重点　/　第 1 周第 5 天",
  "Bootstrap 样本与多棵树平均/投票",
  "scikit-learn",
  "random_forest_fit_predict(X, y, task)",
  "中小规模表格数据，需要稳健非线性基线时。",
  "固定树数与种子；比较单棵树；查看重要性与置换影响；防训练测试泄漏。",
)

#handbook(
  "23",
  "梯度提升树（GBDT）",
  "机器学习　/　重点　/　第 1 周第 5 天",
  "逐轮拟合负梯度的提升树",
  "scikit-learn",
  "gbdt_fit_predict(X, y, task)",
  "表格数据中非线性误差可通过序列校正时。",
  "学习率、轮数、深度共同影响；使用验证段早停；小样本不要追求训练满分。",
)

#handbook(
  "24",
  "XGBoost",
  "机器学习　/　拓展　/　第 1 周第 5 天",
  "带正则化的二阶提升树",
  "XGBoost",
  "xgboost_fit_predict(X, y, task)",
  "大规模表格预测与已有调参预算时。",
  "二分类标签必须编码为 0/1；固定种子和轮数；与 GBDT/简单树比较；检查特征泄漏。",
)

#handbook(
  "25",
  "前馈神经网络",
  "机器学习　/　拓展　/　第 1 周第 5 天",
  "多层感知机与前向/反向传播",
  "scikit-learn",
  "feedforward_nn_fit_predict(X, y, task)",
  "特征交互复杂且样本量足以训练时。",
  "输入标准化；多个种子；早停或留出；记录网络宽度、迭代与收敛警告。",
)

#handbook(
  "26",
  "长短期记忆网络（LSTM）",
  "机器学习　/　拓展　/　第 1 周第 5 天",
  "输入门、遗忘门、输出门与细胞状态",
  "NumPy（轻量前向）",
  "lstm_encode(sequences, hidden_size, seed)",
  "理解序列依赖和三维张量；正式训练需专门框架。",
  "形状应为 batch × time × feature；本课程实现只作门控教学；预测任务应另做训练与留出。",
)

#handbook(
  "34",
  "逻辑回归",
  "分类　/　精读　/　第 1 周第 6 天",
  "Logit 极大似然与 L2 正则化",
  "scikit-learn",
  "logistic_regression_fit_predict(X, y)",
  "需要条件概率和可解释线性决策边界时。",
  "标准化；输出概率而非只看类别；固定阈值再计算精确率/召回率/代价；检查校准。",
)

#handbook(
  "35",
  "朴素贝叶斯分类器",
  "分类　/　拓展　/　第 1 周第 6 天",
  "条件独立假设下的贝叶斯分类",
  "scikit-learn",
  "naive_bayes_fit_predict(X, y)",
  "特征维度高且需要快速概率基线时。",
  "相关特征会重复计数；小类别方差退化；检查先验和连续变量分布假设。",
)

#handbook(
  "36",
  "K 近邻算法（KNN）",
  "分类　/　拓展　/　第 1 周第 6 天",
  "距离邻域中的多数投票",
  "scikit-learn",
  "knn_fit_predict(X, y, n_neighbors)",
  "局部相似模式明显、样本规模不大时。",
  "标准化；k 不宜等于类别数；查看邻域平票；改变距离和 k 做稳定性检查。",
)

#handbook(
  "37",
  "支持向量机（SVM）",
  "分类　/　重点　/　第 1 周第 6 天",
  "核函数与最大间隔分类",
  "scikit-learn",
  "svm_fit_predict(X, y, kernel)",
  "中小样本、边界清晰但特征交互复杂时。",
  "标准化；选择核和核参数要用验证；概率输出需校准；核模型解释有限。",
)

#pagebreak()

= 聚类、统计与降维　38 至 51 <learning>

#handbook(
  "38",
  "K 均值聚类（K-Means）",
  "聚类　/　精读　/　第 2 周第 8 天",
  "Lloyd 分配—中心更新最小化组内平方和",
  "scikit-learn",
  "kmeans_fit_predict(X, n_clusters, seed)",
  "簇近似球形、样本量较大且预先知道簇数时。",
  "标准化；多初始化；不要用簇号解释大小；比较惯性、轮廓系数和随机种子。",
)

#handbook(
  "39",
  "层次聚类",
  "聚类　/　拓展　/　第 2 周第 8 天",
  "凝聚合并与连接准则",
  "scikit-learn",
  "hierarchical_clustering(X, n_clusters, linkage)",
  "需要树状层级结构、样本规模较小时。",
  "连接方法会改变簇；距离需标准化；绘制树状图检查合并高度和离群对象。",
)

#handbook(
  "40",
  "高斯混合模型（GMM）",
  "聚类　/　拓展　/　第 2 周第 8 天",
  "EM 估计混合比例、均值与协方差",
  "scikit-learn",
  "gaussian_mixture_fit_predict(X, n_components, seed)",
  "簇大小/协方差不同，或需要软概率归属时。",
  "协方差可能奇异；多初始化；比较 BIC；概率和为 1；核对异常对象与标签稳定性。",
)

#handbook(
  "41",
  "模糊 C 均值聚类（FCM）",
  "聚类　/　拓展　/　第 2 周第 8 天",
  "模糊隶属度与中心交替更新",
  "NumPy（课程实现）",
  "fcm_fit_predict(X, n_clusters, fuzzy_index)",
  "对象可同时接近多个簇，需要软归属时。",
  "模糊指数大于 1；每行隶属度非负和为 1；检查中心与迭代变化；与硬聚类区分。",
)

#handbook(
  "42",
  "密度聚类（DBSCAN）",
  "聚类　/　重点　/　第 2 周第 8 天",
  "核心点、邻域密度与密度可达",
  "scikit-learn",
  "dbscan_fit_predict(X, eps, min_samples)",
  "簇形状任意且允许噪声点时。",
  "标准化；eps 与 min_samples 共同决定结果；查看噪声比例；不要强迫每个点都有标签。",
)

#handbook(
  "43",
  "相关分析",
  "统计　/　重点　/　第 2 周第 9 天",
  "Pearson 与 Spearman 相关及显著性",
  "SciPy",
  "correlation_analysis(x, y)",
  "判断两变量的线性或单调关联时。",
  "先画散点检查离群与非线性；Pearson 对离群敏感；显著不等于因果或效应足够大。",
)

#handbook(
  "44",
  "偏相关分析",
  "统计　/　拓展　/　第 2 周第 9 天",
  "对控制变量回归后的残差相关",
  "statsmodels / SciPy",
  "partial_correlation(x, y, controls)",
  "怀疑第三个变量同时影响两个变量时。",
  "控制变量不可包含结果或未来信息；自由度要够；报告与零阶相关差异。",
)

#handbook(
  "45",
  "t 检验",
  "统计　/　重点　/　第 2 周第 9 天",
  "单样本与独立双样本 t 统计量",
  "SciPy",
  "t_test(sample1, sample2, equal_var)",
  "比较均值与基准或两组均值时。",
  "组间独立；查看分布与异常；方差不齐用 Welch；报告置信区间和效应量。",
)

#handbook(
  "46",
  "单因素方差分析（ANOVA）",
  "统计　/　拓展　/　第 2 周第 9 天",
  "组间/组内方差 F 统计量",
  "SciPy",
  "anova(groups)",
  "比较三个及以上独立组的均值时。",
  "组独立、方差近似齐性；显著只说明至少一组不同，事后比较需校正多重检验。",
)

#handbook(
  "47",
  "卡方独立性检验",
  "统计　/　拓展　/　第 2 周第 9 天",
  "期望频数与卡方距离",
  "SciPy",
  "chi_square_independence(contingency)",
  "两个分类变量的列联表频数分析时。",
  "频数而非比例；每格期望不小于常用阈值；自由度正确；结论不等于强关联。",
)

#handbook(
  "48",
  "主成分分析（PCA）",
  "降维　/　重点　/　第 2 周第 10 天",
  "中心化协方差分解或 SVD",
  "NumPy",
  "pca_analysis(X, n_components)",
  "指标相关、需要压缩或发现线性主方向时。",
  "先中心化；按指标量纲决定是否缩放；核对解释方差；主成分符号翻转不改变子空间。",
)

#handbook(
  "49",
  "奇异值分解（SVD）",
  "降维　/　拓展　/　第 2 周第 10 天",
  "矩阵截断奇异值分解",
  "NumPy",
  "svd_analysis(X, k)",
  "低秩近似、压缩和潜在方向分析时。",
  "核对 U、奇异值与 Vᵀ 形状；重构误差随 k 变化；旋转/符号不唯一不影响子空间。",
)

#handbook(
  "50",
  "因子分析",
  "降维　/　拓展　/　第 2 周第 10 天",
  "潜变量因子模型与似然估计",
  "scikit-learn",
  "factor_analysis(X, n_factors, seed)",
  "相关指标背后存在不可直接观测的潜在因素时。",
  "样本不能过少；标准化；因子旋转使载荷更易解释；区分因子分析与 PCA。",
)

#handbook(
  "51",
  "t-SNE",
  "降维　/　拓展　/　第 2 周第 10 天",
  "条件相似度与 KL 散度优化",
  "scikit-learn",
  "tsne_analysis(X, n_components, seed)",
  "仅用于探索局部邻域可视化时。",
  "perplexity 必须小于样本数；多个种子；坐标轴无绝对含义；簇间距离不能当原距离。",
)

#pagebreak()

= 图论、关联、仿真与启发式　52 至 73 <systems>

#handbook(
  "52",
  "Dijkstra 算法",
  "图论　/　精读　/　第 2 周第 11 天",
  "优先队列与单源最短路松弛",
  "NetworkX",
  "dijkstra(graph, source)",
  "边权非负、需要源点到各点最短路时。",
  "边权非负；抽样核对路径长度；不可达点缺失要说明；并列最短路的报告口径一致。",
)

#handbook(
  "53",
  "Floyd-Warshall 算法",
  "图论　/　拓展　/　第 2 周第 11 天",
  "按中间顶点集合递推所有点对最短路",
  "NetworkX / NumPy",
  "floyd_warshall(graph)",
  "节点规模较小且需要全部点对距离时。",
  "对角为 0；无向图对称；不可达用无穷；与 Dijkstra 随机抽样结果一致。",
)

#handbook(
  "54",
  "最小生成树（Kruskal）",
  "图论　/　重点　/　第 2 周第 11 天",
  "边排序与并查集",
  "课程实现",
  "mst_kruskal(edges)",
  "在连通无向加权图中选择总权最小且不成环的连接时。",
  "边数等于节点数减 1 且无环；断图会形成森林；核对边权求和；比较 Prim 结论。",
)

#handbook(
  "55",
  "最大流模型",
  "图论　/　重点　/　第 2 周第 11 天",
  "残量路径增广",
  "NetworkX",
  "max_flow(graph, source, sink)",
  "有向容量网络求最大输送量时。",
  "每边流量不超过容量；中间节点流入等于流出；与一个可构造割的值一致。",
)

#handbook(
  "56",
  "最小费用流模型",
  "图论　/　重点　/　第 2 周第 11 天",
  "容量约束下最小化边费用和",
  "SciPy HiGHS",
  "min_cost_flow(edges, supplies)",
  "在供给、需求、容量和边费用同时存在时。",
  "总供给为 0；节点流平衡；容量和费用符号正确；费用可由流量表独立重算。",
)

#handbook(
  "57",
  "旅行商问题（TSP）",
  "图论　/　拓展　/　第 2 周第 12 天",
  "Held–Karp 状态压缩动态规划",
  "课程实现",
  "tsp_dp(distance_matrix, start)",
  "最多约 18 个节点且要求精确闭环路线时。",
  "路线含起点与终点；每个节点恰访问一次；长度重算等于目标；与贪心/蚁群比较。",
)

#handbook(
  "58",
  "车辆路径问题（VRP）",
  "图论　/　重点　/　第 2 周第 12 天",
  "容量约束的车辆路径搜索",
  "OR-Tools",
  "vrp_ortools(distance_matrix, demands, vehicle_capacities)",
  "多辆车从仓库出发服务节点且容量有限时。",
  "每节点一次；每车总需求不超容量；从仓库出发并返回；时间限制与最优性间隙须报告。",
)

#handbook(
  "59",
  "复杂网络中心性分析",
  "网络关联　/　拓展　/　第 2 周第 12 天",
  "度、介数、接近、特征向量中心性",
  "NetworkX",
  "complex_network_centrality(graph, metric)",
  "识别网络节点重要性或传播枢纽时。",
  "先声明有向/无向；各中心性定义不同；断图上的接近/特征向量需解释；标准化口径一致。",
)

#handbook(
  "60",
  "Apriori 算法",
  "网络关联　/　拓展　/　第 2 周第 12 天",
  "频繁项集连接剪枝与关联规则生成",
  "课程实现",
  "apriori(transactions, min_support, min_confidence)",
  "事务型数据中寻找共现项集和规则时。",
  "支持度分母为全部事务；置信度方向正确；提升度可选补充；低频项目小样本规则不轻信。",
)

#handbook(
  "61",
  "贝叶斯更新",
  "概率系统　/　重点　/　第 3 周第 17 天",
  "Beta–二项共轭更新",
  "NumPy",
  "bayesian_update(successes, failures, prior_a, prior_b)",
  "用少量二元观测更新成功率先验时。",
  "先验参数大于 0；失败数不为负；后验均值和方差独立计算；检查先验敏感性。",
)

#handbook(
  "62",
  "蒙特卡洛模拟",
  "概率系统　/　精读　/　第 3 周第 17 天",
  "随机抽样与统计量估计",
  "NumPy",
  "monte_carlo_simulation(sampler, statistic, trials, seed)",
  "分布传播、积分或随机情景难以解析时。",
  "固定种子；样本数与标准误；多批重跑；抽样独立；用小规模解析例检查无偏。",
)

#handbook(
  "63",
  "M/M/1 排队模型",
  "仿真　/　重点　/　第 3 周第 18 天",
  "生灭过程稳态公式",
  "NumPy",
  "mm1_queue(arrival_rate, service_rate)",
  "到达与服务近似泊松、单服务台且服务强度小于 1 时。",
  "lambda 小于 mu；单位一致；核对 L、Lq、W、Wq、P0 的 Little 定律关系。",
)

#handbook(
  "64",
  "离散事件仿真",
  "仿真　/　拓展　/　第 3 周第 18 天",
  "最早事件时间推进与服务器可用时刻",
  "课程实现",
  "discrete_event_queue_simulation(arrival_rate, service_rate, servers)",
  "排队、资源占用、服务台切换等事件顺序重要时。",
  "事件顺序和不透支未来；服务器数量；预热期；抽样次数与置信区间；与稳态公式比较。",
)

#handbook(
  "65",
  "元胞自动机（CA）",
  "仿真　/　拓展　/　第 3 周第 18 天",
  "邻域规则同步更新",
  "NumPy",
  "cellular_automaton(initial, rule_number, steps)",
  "规则局部、空间网格和同步传播明显的系统。",
  "规则编号 0–255；边界模式；同步而非顺序更新；保存时间快照与翻转条件。",
)

#handbook(
  "66",
  "多智能体模型（ABM）",
  "仿真　/　拓展　/　第 3 周第 19 天",
  "个体状态、接触网络与随机传播",
  "课程实现 / Mesa 生态",
  "agent_based_sir(population, contacts_per_step, steps, seed)",
  "群体交互产生宏观涌现结果时。",
  "群体计数守恒；接触机制；随机种子；多次复制；结果随参数变化的解释。",
)

#handbook(
  "67",
  "遗传算法（GA）",
  "启发式　/　拓展　/　第 3 周第 19 天",
  "锦标赛选择、交叉与变异",
  "课程实现",
  "genetic_algorithm(fitness, bounds, generations, seed)",
  "目标不光滑、离散或组合变量的全局搜索。",
  "对随机种子多次运行；与穷举/基线比较；变异率与早熟；最终解回填原始约束。",
)

#handbook(
  "68",
  "粒子群优化（PSO）",
  "启发式　/　拓展　/　第 3 周第 19 天",
  "惯性速度、个体最优与全局最优",
  "课程实现",
  "particle_swarm(fitness, bounds, iterations, seed)",
  "连续空间、目标可计算且维数不高的搜索。",
  "速度和位置不越界；迭代曲线；多初值；不要将局部最优当全局最优。",
)

#handbook(
  "69",
  "差分进化（DE）",
  "启发式　/　拓展　/　第 3 周第 20 天",
  "差分变异、交叉与选择",
  "SciPy",
  "differential_evolution_optimize(fitness, bounds, generations)",
  "连续全局优化、目标不平滑或存在多个局部谷。",
  "边界和种子；记录最大迭代/收敛状态；目标值重算；对参数和多随机种子比较。",
)

#handbook(
  "70",
  "模拟退火（SA）",
  "启发式　/　拓展　/　第 3 周第 20 天",
  "Metropolis 接受准则与冷却",
  "课程实现",
  "simulated_annealing(fitness, x0, bounds, iterations)",
  "离散或连续组合搜索、希望逃离局部最优时。",
  "温度计划、接受率和重启；多随机种子；与局部搜索/精确小例比较。",
)

#handbook(
  "71",
  "蚁群算法（ACO）",
  "启发式　/　拓展　/　第 3 周第 20 天",
  "信息素、启发式边权与挥发",
  "课程实现",
  "ant_colony_tsp(distance_matrix, ants, iterations)",
  "图规模超过精确 TSP 范围、需要近似路径时。",
  "距离矩阵、信息素更新方向；与 Held–Karp 小例比较；多次运行与上界。",
)

#handbook(
  "72",
  "NSGA-II",
  "启发式　/　拓展　/　第 3 周第 20 天",
  "非支配排序、拥挤距离与精英保留",
  "pymoo",
  "nsga2_minimize(objective, bounds, pop_size, generations)",
  "连续/混合多目标、需要近似 Pareto 前沿时。",
  "目标最小化方向；非支配与拥挤度；多随机种子；可行解约束；与解析/网格前沿比较。",
)

#handbook(
  "73",
  "加权最小二乘（WLS）",
  "参数估计　/　重点　/　第 3 周第 20 天",
  "异方差权重下的二次最小化",
  "statsmodels",
  "weighted_least_squares(X, y, weights)",
  "各观测误差方差不同或可靠度明确不同。",
  "权重为正且来源可解释；与 OLS 对照；大权重不制造虚假精度；报告权重敏感性。",
)

# 第三方来源与许可证

本项目不把大型科学计算库复制进仓库。`src/mcm_algorithms/` 的封装层从下列官方 GitHub
项目调用实现；`requirements.txt` 使用对应发布标签构建的二进制包，版本、标签和提交
标识固定在 `sources.lock.json`。

| Python 包 | 官方源码 | 锁定版本 | 许可证 | 在课程中的主要用途 |
|---|---|---:|---|---|
| NumPy | [numpy/numpy](https://github.com/numpy/numpy) | 2.5.5 | BSD-3-Clause | 向量计算、线性代数、矩阵 |
| pandas | [pandas-dev/pandas](https://github.com/pandas-dev/pandas) | 3.1.2 | BSD-3-Clause | 表格数据处理 |
| SciPy | [scipy/scipy](https://github.com/scipy/scipy) | 1.18.1 | BSD-3-Clause | 优化、统计检验、微分方程、稀疏与图算法 |
| statsmodels | [statsmodels/statsmodels](https://github.com/statsmodels/statsmodels) | 0.15.0 | BSD-3-Clause | OLS、WLS、ARIMA、SARIMA、ANOVA |
| scikit-learn | [scikit-learn/scikit-learn](https://github.com/scikit-learn/scikit-learn) | 1.10.0 | BSD-3-Clause | 回归、分类、聚类、降维、神经网络 |
| NetworkX | [networkx/networkx](https://github.com/networkx/networkx) | 3.7 | BSD-3-Clause | 最短路、最小生成树、最大流、中心性 |
| CVXPY | [cvxpy/cvxpy](https://github.com/cvxpy/cvxpy) | 1.10.0 | Apache-2.0 | 凸优化与二次规划 |
| OR-Tools | [google/or-tools](https://github.com/google/or-tools) | 9.15.6755 | Apache-2.0 | 整数规划、TSP、VRP |
| pymoo | [the-dual-space/pymoo](https://github.com/the-dual-space/pymoo) | 0.6.2 | Apache-2.0 | NSGA-II 多目标优化 |
| Mesa | [mesa/mesa](https://github.com/mesa/mesa) | 3.5.5 | Apache-2.0 | 多智能体仿真框架 |
| XGBoost | [dmlc/xgboost](https://github.com/dmlc/xgboost) | 3.5.0 | Apache-2.0 | 梯度提升树 |
| Matplotlib | [matplotlib/matplotlib](https://github.com/matplotlib/matplotlib) | 3.11.2 | Matplotlib License | 图表与课程配图 |

包装、教学示例、课程文本与执行目录由本项目编写，采用根目录 `LICENSE` 中的 MIT
许可证。第三方项目仍分别采用表中许可证；再分发其源码或二进制时，请保留各自许可证和
版权声明。`requirements-github.txt` 提供了按上述提交直接安装源码的可选路径，默认安装
不采用该路径，以免花费大量时间编译 NumPy、SciPy、OR-Tools 等原生扩展。

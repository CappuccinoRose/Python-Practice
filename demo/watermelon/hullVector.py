import numpy as np
import matplotlib.pyplot as plt
from sklearn.datasets import make_blobs
from sklearn.svm import SVC
from scipy.spatial import ConvexHull
import matplotlib as mpl

# 设置中文字体
mpl.rcParams['font.family'] = 'Microsoft YaHei'
mpl.rcParams['axes.unicode_minus'] = False  # 解决负号显示问题


# --- 辅助函数：计算并提取壳向量 ---
def get_hull_vectors(X, y):
    """
    对正负两类样本分别计算凸壳，并返回所有壳向量及其标签。
    """
    hull_vectors_X = []
    hull_vectors_y = []

    # 分别处理正类(1)和负类(-1)
    for label in np.unique(y):
        # 筛选出当前类的所有样本
        class_points = X[y == label]

        # 计算凸壳，需要至少3个点才能形成凸包
        if len(class_points) >= 3:
            hull = ConvexHull(class_points)
            # 提取凸包顶点，这些就是壳向量
            hull_points = class_points[hull.vertices]
            hull_vectors_X.append(hull_points)
            # 为这些壳向量赋予对应的标签
            hull_vectors_y.append(np.full(len(hull_points), label))
        else:
            # 如果点数少于3，则所有点都视为壳向量
            hull_vectors_X.append(class_points)
            hull_vectors_y.append(np.full(len(class_points), label))

    # 合并正负类的壳向量
    if hull_vectors_X:
        return np.vstack(hull_vectors_X), np.hstack(hull_vectors_y)
    else:  # 处理空数据集的边缘情况
        return np.array([]).reshape(0, 2), np.array([])


# --- 1. 初始化阶段 ---
print("--- 初始化阶段 ---")
# 生成初始数据集
X_initial, y_initial = make_blobs(n_samples=100, centers=2, n_features=2, random_state=42, cluster_std=1.2)
y_initial = np.where(y_initial == 0, -1, 1)

# (1) 计算正负样本的凸壳，提取壳向量
HV_X, HV_y = get_hull_vectors(X_initial, y_initial)
print(f"从初始数据中提取了 {len(HV_X)} 个壳向量。")

# (2) 以壳向量集HV为输入，训练初始SVM分类器
initial_svm = SVC(kernel='linear', C=1.0)
initial_svm.fit(HV_X, HV_y)
print("初始SVM分类器训练完成。")

# --- 2. 增量学习阶段 ---
print("\n--- 增量学习阶段 ---")
# 生成增量数据集
X_incremental, y_incremental = make_blobs(n_samples=30, centers=2, n_features=2, random_state=6, cluster_std=1.2)
y_incremental = np.where(y_incremental == 0, -1, 1)

# (1) 用当前SVM模型检查新增样本，找出不满足KKT条件的样本
y_pred = initial_svm.predict(X_incremental)
decision_values = initial_svm.decision_function(X_incremental)

# 违反KKT条件的样本：被错误分类 或 在间隔边界内
violating_indices = np.where((y_pred != y_incremental) | (np.abs(decision_values) < 1))[0]
work_set_X = X_incremental[violating_indices]
work_set_y = y_incremental[violating_indices]

print(f"在 {len(X_incremental)} 个新样本中，找到 {len(work_set_X)} 个不满足KKT条件的样本，组成工作集W。")

# (2) 判断工作集W是否为空
if len(work_set_X) == 0:
    print("工作集W为空，模型无需更新。")
    final_svm = initial_svm
    new_HV_X = HV_X  # 保证可视化时有数据
else:
    print("工作集W非空，开始更新模型...")

    # 3) 合并工作集W与历史壳向量集HV
    combined_X = np.vstack((HV_X, work_set_X))
    combined_y = np.hstack((HV_y, work_set_y))

    # 4) 对新合并集求解新的壳向量集
    new_HV_X, new_HV_y = get_hull_vectors(combined_X, combined_y)
    print(f"合并后重新计算，得到 {len(new_HV_X)} 个新的壳向量。")

    # 5) 用更新后的HV重新训练SVM
    final_svm = SVC(kernel='linear', C=1.0)
    final_svm.fit(new_HV_X, new_HV_y)
    print("模型更新完成。")


# --- 3. 可视化结果 ---
def plot_svm_decision_boundary(svm, X_all, y_all, hull_X, title):
    plt.figure(figsize=(12, 8))

    # 定义自定义颜色
    colors = ['#87CEFA', '#FFB6C1']  # 淡蓝色 和 淡粉色
    cmap = plt.matplotlib.colors.ListedColormap(colors)

    # 绘制所有数据点（半透明）
    plt.scatter(X_all[:, 0], X_all[:, 1], c=y_all, s=50, cmap=cmap, alpha=0.3, edgecolors='k')

    # 高亮显示当前用于训练的壳向量
    plt.scatter(hull_X[:, 0], hull_X[:, 1], c='red', s=80, edgecolors='k', label='Hull Vectors (Training Set)')

    # 高亮显示SVM模型最终的支持向量
    plt.scatter(svm.support_vectors_[:, 0], svm.support_vectors_[:, 1], s=150,
                facecolors='none', edgecolors='gold', linewidths=2, label='SVM Support Vectors')

    # 绘制决策边界和间隔
    ax = plt.gca()
    xlim = ax.get_xlim()
    ylim = ax.get_ylim()
    xx, yy = np.meshgrid(np.linspace(xlim[0], xlim[1], 50), np.linspace(ylim[0], ylim[1], 50))

    # 【关键修正】将网格点按正确方式堆叠
    xy = np.c_[xx.ravel(), yy.ravel()]  # 使用 np.c_ 按列连接，形状为 (2500, 2)

    Z = svm.decision_function(xy).reshape(xx.shape)
    ax.contour(xx, yy, Z, colors='k', levels=[-1, 0, 1], alpha=0.8, linestyles=['--', '-', '--'])

    plt.title(title)
    plt.xlabel('Feature 1')
    plt.ylabel('Feature 2')
    plt.legend()
    plt.show()


# 可视化初始模型
X_all_initial = X_initial
plot_svm_decision_boundary(initial_svm, X_all_initial, y_initial, HV_X, '初始SVM模型 (基于初始壳向量)')

# 可视化最终模型
X_all_final = np.vstack((X_initial, X_incremental))
y_all_final = np.hstack((y_initial, y_incremental))
plot_svm_decision_boundary(final_svm, X_all_final, y_all_final, new_HV_X, '更新后的SVM模型 (基于新壳向量)')


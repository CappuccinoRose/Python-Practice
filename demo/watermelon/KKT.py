import numpy as np
import matplotlib.pyplot as plt
from sklearn.datasets import make_blobs
from sklearn.svm import SVC
import matplotlib as mpl

# 设置中文字体
mpl.rcParams['font.family'] = 'Microsoft YaHei'
mpl.rcParams['axes.unicode_minus'] = False  # 解决负号显示问题

# --- 1. 生成初始数据集 ---
X_initial, y_initial = make_blobs(n_samples=100, centers=2, n_features=2, random_state=42, cluster_std=1.2)
y_initial = np.where(y_initial == 0, -1, 1)

# --- 2. 初始训练 ---
initial_svm = SVC(kernel='linear', C=1.0)
initial_svm.fit(X_initial, y_initial)
initial_support_vectors = initial_svm.support_vectors_
print(f"初始训练完成，共找到 {len(initial_support_vectors)} 个支持向量。")

# --- 3. 生成增量数据集 ---
X_incremental, y_incremental = make_blobs(n_samples=30, centers=2, n_features=2, random_state=6, cluster_std=1.2)
y_incremental = np.where(y_incremental == 0, -1, 1)


# --- 4. 实现基于KKT条件的增量SVM算法 ---
def incremental_svm_kkt(old_svm, X_old, y_old, X_new, y_new):
    y_pred = old_svm.predict(X_new)
    decision_values = old_svm.decision_function(X_new)

    # 找出违反KKT条件的样本
    violating_indices = np.where((y_pred != y_new) | (np.abs(decision_values) < 1))[0]
    violating_samples_X = X_new[violating_indices]
    violating_samples_y = y_new[violating_indices]

    print(f"在 {len(X_new)} 个新样本中，找到 {len(violating_samples_X)} 个违反KKT条件的样本。")

    # 构建新的训练集
    old_sv_indices = old_svm.support_
    X_train_new = np.vstack((X_old[old_sv_indices], violating_samples_X))
    y_train_new = np.hstack((y_old[old_sv_indices], violating_samples_y))

    # 重新训练
    new_svm = SVC(kernel='linear', C=1.0)
    new_svm.fit(X_train_new, y_train_new)

    return new_svm


# --- 5. 执行增量学习 ---
updated_svm = incremental_svm_kkt(initial_svm, X_initial, y_initial, X_incremental, y_incremental)
print(f"增量训练完成，新模型共找到 {len(updated_svm.support_vectors_)} 个支持向量。")


# --- 6. 可视化结果 (使用自定义颜色) ---
def plot_svm_decision_boundary(svm, X, y, title):
    plt.figure(figsize=(10, 7))

    # 定义自定义颜色
    colors = ['#87CEFA', '#FFB6C1']  # 淡蓝色 和 淡粉色
    cmap = plt.matplotlib.colors.ListedColormap(colors)

    # 绘制数据点
    plt.scatter(X[:, 0], X[:, 1], c=y, s=50, cmap=cmap, edgecolors='k', label='Data Points')

    # 高亮显示支持向量
    plt.scatter(svm.support_vectors_[:, 0], svm.support_vectors_[:, 1], s=150,
                facecolors='none', edgecolors='r', linewidths=1.5, label='Support Vectors')

    # 获取当前图的轴
    ax = plt.gca()
    xlim = ax.get_xlim()
    ylim = ax.get_ylim()

    # 创建网格来绘制决策边界
    xx = np.linspace(xlim[0], xlim[1], 30)
    yy = np.linspace(ylim[0], ylim[1], 30)
    YY, XX = np.meshgrid(yy, xx)
    xy = np.vstack([XX.ravel(), YY.ravel()]).T
    Z = svm.decision_function(xy).reshape(XX.shape)

    # 绘制决策边界和间隔
    ax.contour(XX, YY, Z, colors='k', levels=[-1, 0, 1], alpha=0.8, linestyles=['--', '-', '--'])

    plt.title(title)
    plt.xlabel('Feature 1')
    plt.ylabel('Feature 2')
    plt.legend()
    plt.show()


# 可视化初始模型
plot_svm_decision_boundary(initial_svm, X_initial, y_initial, '初始SVM模型决策边界')

# 可视化更新后的模型（包含所有数据）
X_all = np.vstack((X_initial, X_incremental))
y_all = np.hstack((y_initial, y_incremental))
plot_svm_decision_boundary(updated_svm, X_all, y_all, '增量更新后的SVM模型决策边界')
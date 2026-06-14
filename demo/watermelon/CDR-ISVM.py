import numpy as np
import matplotlib.pyplot as plt
from sklearn.svm import SVC
import pandas as pd
import matplotlib as mpl

# 设置中文字体
mpl.rcParams['font.family'] = 'Microsoft YaHei'
mpl.rcParams['axes.unicode_minus'] = False  # 解决负号显示问题
# --- 0. 数据准备 ---
# 从你提供的数据创建DataFrame
data = {
    '密度': [0.697, 0.774, 0.634, 0.608, 0.556, 0.403, 0.481, 0.437, 0.666, 0.243, 0.245, 0.343, 0.639, 0.657, 0.36,
             0.593, 0.719],
    '含糖率': [0.46, 0.376, 0.264, 0.318, 0.215, 0.237, 0.149, 0.211, 0.091, 0.267, 0.057, 0.099, 0.161, 0.198, 0.37,
               0.042, 0.103],
    '好瓜': ['是', '是', '是', '是', '是', '是', '是', '是', '否', '否', '否', '否', '否', '否', '否', '否', '否']
}
df = pd.DataFrame(data)

# 将特征和标签分开，并将标签'是'/'否'转换为1/-1
X_full = df[['密度', '含糖率']].values
y_full = np.where(df['好瓜'] == '是', 1, -1)


# --- 1. 第一步：预抽取边界向量集 ---
def extract_boundary_vectors(X, y):
    """
    利用中心距离比值方法预抽取边界向量集。
    这是一个简化的实现，实际算法可能更复杂。
    我们计算每个样本到其类中心的距离，并选择距离较远的点作为候选边界点。
    """
    bvs_X = []
    bvs_y = []

    for label in np.unique(y):
        class_points = X[y == label]
        # 计算类中心
        center = np.mean(class_points, axis=0)
        # 计算每个点到中心的距离
        distances = np.linalg.norm(class_points - center, axis=1)
        # 选择距离大于中位数的点作为边界向量
        threshold = np.median(distances)
        boundary_indices = np.where(distances > threshold)[0]
        bvs_X.extend(class_points[boundary_indices])
        bvs_y.extend([label] * len(boundary_indices))

    return np.array(bvs_X), np.array(bvs_y)


# 从整个数据集中预抽取BVS
BVS_X, BVS_y = extract_boundary_vectors(X_full, y_full)
print(f"第一步：预抽取边界向量集完成，共 {len(BVS_X)} 个样本。")

# --- 2. 第二步：初始化阶段 ---
epsilon = 0.01  # 给定精度要求
W_k_X = BVS_X  # 初始工作集
W_k_y = BVS_y
k = 0  # 迭代计数器
print(f"第二步：初始化完成，初始工作集大小为 {len(W_k_X)}。")

# --- 3. 迭代求解过程 ---
max_iter = 10  # 设置最大迭代次数防止死循环
svm_model = None

for k in range(max_iter):
    print(f"\n--- 第 {k + 1} 次迭代 ---")

    # --- 3. 第三步：求解二次规划问题 ---
    # 在工作集上训练SVM
    svm_model = SVC(kernel='linear', C=1.0)
    svm_model.fit(W_k_X, W_k_y)

    # --- 4. 第四步：构造完整解并检验停机准则 ---
    # 用当前模型检查所有样本
    decision_values = svm_model.decision_function(X_full)
    y_pred = svm_model.predict(X_full)

    # 检查KKT条件：y_i * f(x_i) >= 1
    # 对于不满足条件的样本，计算其违反程度
    violations = 1 - y_full * decision_values
    # 我们只关心那些真正违反了条件的样本（violations > 0）
    violating_samples_mask = violations > epsilon

    print(f"在工作集上训练模型，发现 {np.sum(violating_samples_mask)} 个样本在精度 {epsilon} 内违反KKT条件。")

    # --- 5. 第五步：停机判定 ---
    if not np.any(violating_samples_mask):
        print("停机准则满足，算法停止。")
        break

    # --- 6. 第六步：迭代更新 ---
    # 在非支持向量集中找出破坏KKT条件的样本点集
    # 获取当前模型的非支持向量
    is_sv = np.zeros(len(X_full), dtype=bool)
    sv_indices = []
    for sv in svm_model.support_vectors_:
        # 在工作集中找到支持向量的原始索引
        idx_in_W = np.where((W_k_X == sv).all(axis=1))[0][0]
        # 在全集中找到该样本的索引（简化处理，假设数据点唯一）
        original_idx = np.where((X_full == sv).all(axis=1))[0][0]
        sv_indices.append(original_idx)
    is_sv[sv_indices] = True

    # 找出不在当前支持向量集中，但违反KKT的样本
    new_W_indices = np.where(violating_samples_mask & ~is_sv)[0]

    if len(new_W_indices) == 0:
        print("未找到新的违反KKT条件的样本，算法停止。")
        break

    # 组成新的工作集
    new_W_X = X_full[new_W_indices]
    new_W_y = y_full[new_W_indices]

    # 将新找到的样本加入工作集
    W_k_X = np.vstack((W_k_X, new_W_X))
    W_k_y = np.hstack((W_k_y, new_W_y))
    print(f"将 {len(new_W_X)} 个新样本加入工作集，新工作集大小为 {len(W_k_X)}。")


# --- 7. 可视化结果 ---
def plot_svm_decision_boundary(svm, X, y, title, working_set_X=None):
    plt.figure(figsize=(12, 8))

    # 定义自定义颜色
    colors = ['#87CEFA', '#FFB6C1']  # 淡蓝色 和 淡粉色
    cmap = plt.matplotlib.colors.ListedColormap(colors)

    # 绘制所有数据点
    plt.scatter(X[:, 0], X[:, 1], c=y, s=50, cmap=cmap, edgecolors='k', alpha=0.5, label='All Data Points')

    # 高亮显示SVM模型的支持向量
    plt.scatter(svm.support_vectors_[:, 0], svm.support_vectors_[:, 1], s=150,
                facecolors='none', edgecolors='gold', linewidths=2, label='SVM Support Vectors')

    # 如果提供了工作集，则高亮显示
    if working_set_X is not None:
        plt.scatter(working_set_X[:, 0], working_set_X[:, 1], s=80, c='red', marker='x', label='Final Working Set')

    # 绘制决策边界和间隔
    ax = plt.gca()
    xlim = ax.get_xlim()
    ylim = ax.get_ylim()
    xx, yy = np.meshgrid(np.linspace(xlim[0], xlim[1], 50), np.linspace(ylim[0], ylim[1], 50))
    xy = np.c_[xx.ravel(), yy.ravel()]
    Z = svm.decision_function(xy).reshape(xx.shape)
    ax.contour(xx, yy, Z, colors='k', levels=[-1, 0, 1], alpha=0.8, linestyles=['--', '-', '--'])

    plt.title(title)
    plt.xlabel('Density')
    plt.ylabel('Sugar Content')
    plt.legend()
    plt.show()


# 可视化最终模型
if svm_model:
    plot_svm_decision_boundary(svm_model, X_full, y_full, '基于中心距离比值的增量SVM最终模型', W_k_X)
else:
    print("模型未能成功训练。")


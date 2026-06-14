import numpy as np
import matplotlib.pyplot as plt
from sklearn.svm import SVC
import pandas as pd
import matplotlib as mpl

# 设置中文字体
mpl.rcParams['font.family'] = 'Microsoft YaHei'
mpl.rcParams['axes.unicode_minus'] = False  # 解决负号显示问题
# --- 0. 数据准备 ---
data = {
    '密度': [0.697, 0.774, 0.634, 0.608, 0.556, 0.403, 0.481, 0.437, 0.666, 0.243, 0.245, 0.343, 0.639, 0.657, 0.36,
             0.593, 0.719],
    '含糖率': [0.46, 0.376, 0.264, 0.318, 0.215, 0.237, 0.149, 0.211, 0.091, 0.267, 0.057, 0.099, 0.161, 0.198, 0.37,
               0.042, 0.103],
    '好瓜': ['是', '是', '是', '是', '是', '是', '是', '是', '否', '否', '否', '否', '否', '否', '否', '否', '否']
}
df = pd.DataFrame(data)
X_full = df[['密度', '含糖率']].values
y_full = np.where(df['好瓜'] == '是', 1, -1)

# --- 1. 初始化阶段 ---
print("--- 初始化阶段 ---")
# 【关键修改】重新划分数据，确保初始集和增量集都包含两个类别
# 前5个“好瓜”和前4个“坏瓜”作为初始数据
X_0 = np.vstack((X_full[y_full == 1][:5], X_full[y_full == -1][:4]))
y_0 = np.hstack((y_full[y_full == 1][:5], y_full[y_full == -1][:4]))

# 剩下的作为增量数据
X_1 = np.vstack((X_full[y_full == 1][5:], X_full[y_full == -1][4:]))
y_1 = np.hstack((y_full[y_full == 1][5:], y_full[y_full == -1][4:]))

# 训练初始SVM模型
svm_0 = SVC(kernel='linear', C=0.1)
svm_0.fit(X_0, y_0)

sv_0 = svm_0.support_vectors_
print(f"初始模型训练完成，支持向量数量: {len(sv_0)}")

retention_set = {'samples': sv_0, 'weights': np.ones(len(sv_0))}
print(f"初始化保留集，样本数量: {len(retention_set['samples'])}")

# --- 2. 处理新增数据的循环 ---
R_h = 0.05
print("\n--- 处理新增数据 ---")

# 1. KKT条件检查
y_pred = svm_0.predict(X_1)
decision_values = svm_0.decision_function(X_1)

is_violating = (y_pred != y_1) | (np.abs(decision_values) < 1)
X_vio = X_1[is_violating]
y_vio = y_1[is_violating]

X_sat = X_1[~is_violating]
y_sat = y_1[~is_violating]

print(f"在 {len(X_1)} 个新样本中，找到 {len(X_vio)} 个违背KKT条件的样本，{len(X_sat)} 个满足KKT条件的样本。")

# 2. 稳定样本 X_sat 的处理
new_retention_samples = []
new_retention_weights = []
if len(X_sat) > 0:
    distances_to_boundary = np.abs(decision_values[~is_violating])
    to_retain_indices = np.where(distances_to_boundary <= R_h)[0]

    if len(to_retain_indices) > 0:
        new_retention_samples = X_sat[to_retain_indices]
        new_retention_weights = np.ones(len(new_retention_samples))
        print(f"从满足KKT的样本中，有 {len(new_retention_samples)} 个因距离边界过近被加入保留集。")

# 3. 合并样本集并训练新模型
parts_to_stack = [sv_0]
if len(X_vio) > 0:
    parts_to_stack.append(X_vio)
if len(new_retention_samples) > 0:
    parts_to_stack.append(new_retention_samples)

X_train_new = np.vstack(parts_to_stack)

# 【关键修改】正确地获取每个部分的标签
labels_to_stack = []
# 旧支持向量的标签需要从原始数据中查找
for sv in sv_0:
    # 在初始数据中找到该支持向量，获取其真实标签
    index = np.where((X_0 == sv).all(axis=1))[0][0]
    labels_to_stack.append(y_0[index])

if len(y_vio) > 0:
    labels_to_stack.extend(y_vio)
if len(new_retention_weights) > 0:
    labels_to_stack.extend(new_retention_weights)

y_train_new = np.array(labels_to_stack)

# 【健壮性检查】再次确保训练数据包含两个类别
if len(np.unique(y_train_new)) < 2:
    print("警告：合并后的训练集只有一个类别，跳过模型更新。")
    svm_1 = svm_0
    updated_retention_set = retention_set
else:
    # 训练新的SVM分类器 SVM_1
    svm_1 = SVC(kernel='linear', C=0.1)
    svm_1.fit(X_train_new, y_train_new)
    print(f"新模型训练完成，支持向量数量: {len(svm_1.support_vectors_)}")
    # 更新保留集
    updated_retention_set = {'samples': svm_1.support_vectors_, 'weights': np.ones(len(svm_1.support_vectors_))}
    print(f"保留集已更新，当前样本数量: {len(updated_retention_set['samples'])}")


# --- 3. 可视化结果 ---
def plot_svm_decision_boundary(svm, X, y, title, retention_samples=None):
    plt.figure(figsize=(12, 8))
    colors = ['#87CEFA', '#FFB6C1']
    cmap = plt.matplotlib.colors.ListedColormap(colors)
    plt.scatter(X[:, 0], X[:, 1], c=y, s=50, cmap=cmap, edgecolors='k', label='Data Points')
    plt.scatter(svm.support_vectors_[:, 0], svm.support_vectors_[:, 1], s=150,
                facecolors='none', edgecolors='gold', linewidths=2, label='SVM Support Vectors')
    if retention_samples is not None and len(retention_samples) > 0:
        plt.scatter(retention_samples[:, 0], retention_samples[:, 1], s=100, c='red', marker='x', label='Retention Set')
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


# 可视化初始模型
plot_svm_decision_boundary(svm_0, X_0, y_0, '初始SVM模型 (SVM_0)')

# 可视化最终模型（在所有数据上）
plot_svm_decision_boundary(svm_1, X_full, y_full, '更新后的SVM模型 (SVM_1)', updated_retention_set['samples'])

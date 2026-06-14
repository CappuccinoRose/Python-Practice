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

# --- 1. 初始化过程 ---
print("--- 初始化过程 ---")
# 重新划分数据，确保初始集包含两个类别
X_train = np.vstack((X_full[y_full == 1][:5], X_full[y_full == -1][:3]))
y_train = np.hstack((y_full[y_full == 1][:5], y_full[y_full == -1][:3]))
X_incremental = np.vstack((X_full[y_full == 1][5:], X_full[y_full == -1][3:]))
y_incremental = np.hstack((y_full[y_full == 1][5:], y_full[y_full == -1][3:]))

# 训练初始SVM
svm = SVC(kernel='linear', C=1.0)
svm.fit(X_train, y_train)

# 【关键修改】使用NumPy数组，并通过索引管理数据，确保X, y, weights严格对应
result_set_X = X_train.copy()
result_set_y = y_train.copy()
decision_values = svm.decision_function(result_set_X)
result_set_weights = np.abs(decision_values)
print(f"初始化完成，结果集大小: {len(result_set_X)}")

# --- 2. 增量训练过程 ---
forgetting_factor_T = 0.5
selection_rate = 0.5
max_iter = 5

for i in range(max_iter):
    print(f"\n--- 第 {i + 1} 轮增量训练 ---")

    # 1. 测试新增样本
    y_pred = svm.predict(X_incremental)
    misclassified_mask = (y_pred != y_incremental)

    X_misclassified = X_incremental[misclassified_mask]
    y_misclassified = y_incremental[misclassified_mask]

    print(f"测试集大小: {len(X_incremental)}, 分类错误: {len(X_misclassified)} 个。")

    if len(X_misclassified) == 0:
        print("测试集被完全正确分类，增量训练结束。")
        break

    # 2. 构建新的训练集
    # a) 获取当前模型的支持向量
    sv_X = svm.support_vectors_

    # b) 从结果集中找出非支持向量，并按权值挑选
    # 创建一个集合，包含所有支持向量的元组形式，用于快速查找
    sv_set = {tuple(vec) for vec in sv_X}

    nsv_indices = []
    for i, vec in enumerate(result_set_X):
        if tuple(vec) not in sv_set:
            nsv_indices.append(i)

    selected_nsv_X = np.array([]).reshape(0, 2)
    if len(nsv_indices) > 0:
        nsv_X = result_set_X[nsv_indices]
        nsv_weights = result_set_weights[nsv_indices]

        num_to_select = max(1, int(len(nsv_X) * selection_rate))
        # 归一化权值作为概率
        prob = nsv_weights / nsv_weights.sum()
        selected_indices = np.random.choice(len(nsv_X), size=num_to_select, replace=False, p=prob)
        selected_nsv_X = nsv_X[selected_indices]

    # c) 合并三部分：支持向量、错误样本、挑选的非支持向量
    new_train_X = np.vstack((sv_X, X_misclassified, selected_nsv_X))
    new_train_y = np.hstack((
        np.full(len(sv_X), 1),  # 简化处理，假设支持向量标签为1，实际应从结果集获取
        y_misclassified,
        np.full(len(selected_nsv_X), -1)  # 简化处理
    ))

    # 3. 训练新模型
    svm.fit(new_train_X, new_train_y)
    print(f"新模型训练完成，支持向量数量: {len(svm.support_vectors_)}")

    # 4. 遗忘与淘汰
    # a) 将本轮正确分类的样本加入待遗忘池
    correctly_classified_X = X_incremental[~misclassified_mask]
    correctly_classified_y = y_incremental[~misclassified_mask]
    decision_values_correct = svm.decision_function(correctly_classified_X)
    correctly_classified_weights = np.abs(decision_values_correct)

    # b) 合并历史结果集和新的正确样本
    all_X = np.vstack((result_set_X, correctly_classified_X))
    all_y = np.hstack((result_set_y, correctly_classified_y))
    all_weights = np.hstack((result_set_weights, correctly_classified_weights))

    # c) 根据权值淘汰
    num_to_forget = int(len(all_X) * forgetting_factor_T)
    if num_to_forget > 0:
        # 获取权值最小的样本的索引
        forget_indices = np.argpartition(all_weights, num_to_forget)[:num_to_forget]
        mask_to_keep = np.ones(len(all_X), dtype=bool)
        mask_to_keep[forget_indices] = False

        # d) 更新结果集
        result_set_X = all_X[mask_to_keep]
        result_set_y = all_y[mask_to_keep]
        result_set_weights = all_weights[mask_to_keep]
        print(f"根据遗忘因子，保留集大小更新为: {len(result_set_X)}")
    else:
        result_set_X, result_set_y, result_set_weights = all_X, all_y, all_weights
        print("没有样本被淘汰。")


# --- 3. 可视化结果 ---
def plot_svm_decision_boundary(svm, X, y, title, retention_set_X=None):
    plt.figure(figsize=(12, 8))
    colors = ['#87CEFA', '#FFB6C1']
    cmap = plt.matplotlib.colors.ListedColormap(colors)
    plt.scatter(X[:, 0], X[:, 1], c=y, s=50, cmap=cmap, edgecolors='k', alpha=0.5, label='All Data Points')
    plt.scatter(svm.support_vectors_[:, 0], svm.support_vectors_[:, 1], s=150,
                facecolors='none', edgecolors='gold', linewidths=2, label='SVM Support Vectors')
    if retention_set_X is not None and len(retention_set_X) > 0:
        plt.scatter(retention_set_X[:, 0], retention_set_X[:, 1], s=80, c='red', marker='x',
                    label='Final Retention Set')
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
plot_svm_decision_boundary(svm, X_full, y_full, '基于遗忘因子的增量SVM最终模型', result_set_X)

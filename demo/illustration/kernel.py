import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn import svm
from sklearn.preprocessing import StandardScaler
import matplotlib as mpl

# 设置中文字体
mpl.rcParams['font.family'] = 'Microsoft YaHei'
mpl.rcParams['axes.unicode_minus'] = False # 解决负号显示问题

# 示例数据
X = np.array([[0.697, 0.46], [0.774, 0.376], [0.634, 0.264], [0.608, 0.318],
              [0.556, 0.215], [0.403, 0.237], [0.481, 0.149], [0.437, 0.211],
              [0.666, 0.091], [0.243, 0.267], [0.245, 0.057], [0.343, 0.099],
              [0.639, 0.161], [0.657, 0.198], [0.36, 0.37], [0.593, 0.042], [0.719, 0.103]])
y = np.array([1, 1, 1, 1, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0])

# 数据标准化
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)


# 定义函数以绘制不同核函数的SVM决策边界
def plot_svm_decision_boundary(kernel, **kwargs):
    # 创建SVM模型
    model = svm.SVC(kernel=kernel, **kwargs)
    model.fit(X_scaled, y)

    # 创建网格以绘制决策边界
    xx, yy = np.meshgrid(np.linspace(X_scaled[:, 0].min() - 1, X_scaled[:, 0].max() + 1, 100),
                         np.linspace(X_scaled[:, 1].min() - 1, X_scaled[:, 1].max() + 1, 100))

    # 预测网格点的标签
    Z = model.predict(np.c_[xx.ravel(), yy.ravel()])
    Z = Z.reshape(xx.shape)

    # 绘制决策边界
    plt.contourf(xx, yy, Z, alpha=0.5, cmap=plt.cm.Paired)

    # 绘制样本点，使用指定颜色
    colors = ['#87CEFA' if i == 1 else '#FFB6C1' for i in y]
    plt.scatter(X_scaled[:, 0], X_scaled[:, 1], edgecolors='k', color=colors)

    plt.xlabel('密度（标准化后）')
    plt.ylabel('含糖率（标准化后）')
    plt.title(f'SVM with {kernel.capitalize()} Kernel')
    plt.show()


# 绘制不同核函数的决策边界
plot_svm_decision_boundary('linear')
plot_svm_decision_boundary('poly', degree=2, gamma=1)
plot_svm_decision_boundary('sigmoid', gamma=0.1)
plot_svm_decision_boundary('rbf', gamma=0.1)
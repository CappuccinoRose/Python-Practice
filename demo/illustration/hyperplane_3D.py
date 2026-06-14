from sklearn import datasets
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVC
import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
import matplotlib as mpl

# 设置中文字体
mpl.rcParams['font.family'] = 'Microsoft YaHei'  # 或 'SimHei'
mpl.rcParams['axes.unicode_minus'] = False  # 解决负号显示问题

# 生成三维数据
X, y = datasets.make_classification(n_samples=100, n_features=3, n_informative=3, n_redundant=0, random_state=42)
y = y * 2 - 1  # 将标签转换为1和-1

# 数据标准化
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# 分割数据
X_train, X_test, y_train, y_test = train_test_split(X_scaled, y, test_size=0.2, random_state=42)

# 训练SVM
svm = SVC(kernel='linear')
svm.fit(X_train, y_train)

# 获取SVM的法向量和偏置项
w = svm.coef_[0]
b = svm.intercept_[0]

# 创建网格
xx, yy = np.meshgrid(np.linspace(X_train[:, 0].min(), X_train[:, 0].max(), 10),
                     np.linspace(X_train[:, 1].min(), X_train[:, 1].max(), 10))
zz = -(w[0] * xx + w[1] * yy + b) / w[2]

# 绘制3D图形
fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')

# 绘制决策平面
ax.plot_surface(xx, yy, zz, alpha=0.5, color='blue')

# 绘制训练数据点
ax.scatter(X_train[y_train == 1, 0], X_train[y_train == 1, 1], X_train[y_train == 1, 2], color='#87CEFA', label='类别1')
ax.scatter(X_train[y_train == -1, 0], X_train[y_train == -1, 1], X_train[y_train == -1, 2], color='#FFB6C1', label='类别2')

# 设置图例和标签
ax.legend()
ax.set_xlabel('X1')
ax.set_ylabel('X2')
ax.set_zlabel('X3')

plt.show()

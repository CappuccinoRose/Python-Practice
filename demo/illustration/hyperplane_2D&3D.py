import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
import matplotlib as mpl

# 设置随机种子，保证结果可复现
np.random.seed(42)

# 设置中文字体
mpl.rcParams['font.family'] = 'Microsoft YaHei'  # 或 'SimHei'
mpl.rcParams['axes.unicode_minus'] = False  # 解决负号显示问题
# ------------------------------
# 1. 生成模拟数据（二维和三维）
# ------------------------------

# 二维数据：两类点（浅蓝A类、浅粉B类）
class_A_2d = np.random.multivariate_normal([1, 1], [[0.8, 0.3], [0.3, 0.8]], size=15)
class_B_2d = np.random.multivariate_normal([-1, -1], [[0.8, -0.3], [-0.3, 0.8]], size=15)

# 三维数据：两类点（浅蓝A类、浅粉B类）
class_A_3d = np.random.multivariate_normal([1, 1, 1],
                                          [[0.8, 0.3, 0.1], [0.3, 0.8, 0.2], [0.1, 0.2, 0.8]],
                                          size=15)
class_B_3d = np.random.multivariate_normal([-1, -1, -1],
                                          [[0.8, -0.3, 0.1], [-0.3, 0.8, -0.2], [0.1, -0.2, 0.8]],
                                          size=15)

# ------------------------------
# 2. 定义分类超平面（线性可分）
# ------------------------------

# 二维超平面：直线 y = x（即 x - y = 0）
def line_func(x):
    return x  # y = x

# 三维超平面：平面 x + y + z = 0（通过三个点确定）
# 点1：(1, -1, 0)、点2：(-1, 1, 0)、点3：(0, 0, 0)
# 平面方程：x + y + z = 0
def plane_func(X, Y):
    return -X - Y  # z = -x - y

# ------------------------------
# 3. 绘制二维分类图（左图）
# ------------------------------

plt.figure(figsize=(12, 5))

# 子图1：二维分类
ax1 = plt.subplot(121)
ax1.scatter(class_A_2d[:, 0], class_A_2d[:, 1], c='#87CEFA', s=50, label='类别A')  # 浅蓝
ax1.scatter(class_B_2d[:, 0], class_B_2d[:, 1], c='#FFB6C1', s=50, label='类别B')  # 浅粉
ax1.plot([-3, 3], [-3, 3], 'k-', linewidth=2, label='分类超平面（直线）')  # 分类直线

# 添加中文注释
ax1.set_title('二维空间：超平面为直线', fontsize=14)
ax1.set_xlabel('特征X1', fontsize=12)
ax1.set_ylabel('特征X2', fontsize=12)
ax1.grid(True, linestyle='--', alpha=0.7)
ax1.legend(loc='upper left')
ax1.set_xlim(-3, 3)
ax1.set_ylim(-3, 3)

# ------------------------------
# 4. 绘制三维分类图（右图）
# ------------------------------

# 子图2：三维分类
ax2 = plt.subplot(122, projection='3d')
ax2.scatter(class_A_3d[:, 0], class_A_3d[:, 1], class_A_3d[:, 2], c='#87CEFA', s=50, label='类别A')  # 浅蓝
ax2.scatter(class_B_3d[:, 0], class_B_3d[:, 1], class_B_3d[:, 2], c='#FFB6C1', s=50, label='类别B')  # 浅粉

# 绘制三维平面（分类超平面）
x_range = np.linspace(-3, 3, 10)
y_range = np.linspace(-3, 3, 10)
X_plane, Y_plane = np.meshgrid(x_range, y_range)
Z_plane = plane_func(X_plane, Y_plane)
ax2.plot_surface(X_plane, Y_plane, Z_plane, color='#90EE90', alpha=0.6, label='分类超平面（平面）')  # 浅绿平面

# 添加中文注释
ax2.set_title('三维空间：超平面为平面', fontsize=14)
ax2.set_xlabel('特征X1', fontsize=12)
ax2.set_ylabel('特征X2', fontsize=12)
ax2.set_zlabel('特征X3', fontsize=12)
ax2.legend(loc='upper right')
ax2.set_xlim(-3, 3)
ax2.set_ylim(-3, 3)
ax2.set_zlim(-3, 3)

# ------------------------------
# 5. 显示图表
# ------------------------------
plt.tight_layout()
plt.show()

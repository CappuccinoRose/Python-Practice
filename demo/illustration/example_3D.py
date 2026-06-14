import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
import numpy as np
import matplotlib as mpl

# 设置中文字体
mpl.rcParams['font.family'] = 'Microsoft YaHei'
mpl.rcParams['axes.unicode_minus'] = False  # 解决负号显示问题
# 创建一个图形对象
fig = plt.figure()

# 添加一个3D坐标轴
ax = fig.add_subplot(111, projection='3d')

# 定义墙壁的位置
x_wall = 0

# 创建墙壁的网格
y = np.linspace(-5, 5, 10)
z = np.linspace(-5, 5, 10)
Y, Z = np.meshgrid(y, z)
X = np.full_like(Y, x_wall)

# 绘制墙壁
ax.plot_surface(X, Y, Z, alpha=0.3, color='blue')

ax.text(0.04, 0, 0, '墙壁外', alpha=0.7,color='c', fontsize=15)
ax.text(-0.04, 0, 0, '墙壁内', color='#FFB6C1', fontsize=15)


# 设置坐标轴标签
ax.set_xlabel('X 轴')
ax.set_ylabel('Y 轴')
ax.set_zlabel('Z 轴')

# 设置视角
ax.view_init(elev=20, azim=120)

# 显示图形
plt.show()
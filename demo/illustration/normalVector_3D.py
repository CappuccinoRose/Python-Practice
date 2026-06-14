import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D

# 创建三维图形
fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')

# 定义平面的参数
# 平面方程: ax + by + cz = d
a, b, c, d = 1, 2, 3, 4
point = np.array([0, 0, d/c])  # 平面上的一点
normal = np.array([a, b, c])   # 法向量

# 创建平面的网格
xx, yy = np.meshgrid(range(-5, 6), range(-5, 6))
zz = (-a * xx - b * yy + d) * 1.0 / c

# 绘制平面
ax.plot_surface(xx, yy, zz, alpha=0.5, rstride=100, cstride=100, color='blue', edgecolor='none')

# 绘制法向量
ax.quiver(point[0], point[1], point[2], normal[0], normal[1], normal[2], color='red', arrow_length_ratio=0.1)

# 设置图形属性
ax.set_xlabel('X axis')
ax.set_ylabel('Y axis')
ax.set_zlabel('Z axis')
ax.set_xlim([-5, 5])
ax.set_ylim([-5, 5])
ax.set_zlim([-5, 5])

# 显示图形
plt.show()
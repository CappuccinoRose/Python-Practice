import numpy as np
import matplotlib.pyplot as plt

# 创建二维坐标系
fig, ax = plt.subplots()

# 绘制一条直线
x = np.linspace(-10, 10, 100)
y = 2 * x + 1
ax.plot(x, y, label='Line y = 2x + 1')

# 绘制直线的法向量
# 法向量为 (2, -1) 的单位向量
norm_vector = np.array([2, -1])
norm_vector = norm_vector / np.linalg.norm(norm_vector)
ax.quiver(0, 0, norm_vector[0], norm_vector[1], scale=5, color='red', label='Normal Vector')

# 设置图形属性
ax.axhline(0, color='black',linewidth=0.5)
ax.axvline(0, color='black',linewidth=0.5)
ax.set_xlim(-10, 10)
ax.set_ylim(-10, 10)
ax.set_xlabel('X axis')
ax.set_ylabel('Y axis')
ax.legend()
ax.grid(True)

# 显示图形
plt.show()
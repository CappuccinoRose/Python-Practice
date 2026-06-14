import numpy as np
import matplotlib.pyplot as plt
import matplotlib as mpl

# 设置中文字体
mpl.rcParams['font.family'] = 'Microsoft YaHei'
mpl.rcParams['axes.unicode_minus'] = False  # 解决负号显示问题

# 定义法向量
w1, w2 = 1, 1

# 定义不同的b值
b_values = [0, 2, -2]
colors = ['blue', 'lightblue', '#4682B4']

# 创建图像
plt.figure(figsize=(8, 8))

# 绘制不同b值的直线
for b, color in zip(b_values, colors):
    # 直线方程：w1*x1 + w2*x2 + b = 0
    # 为了绘制直线，我们解出x2关于x1的方程：x2 = - (w1*x1 + b) / w2
    x1 = np.linspace(-10, 10, 400)
    x2 = - (w1 * x1 + b) / w2
    plt.plot(x1, x2, label=f'b = {b}', color=color)

# 标记原点
plt.scatter([0], [0], color='black')

# 设置图例和坐标轴
plt.legend()
plt.xlabel('x1')
plt.ylabel('x2')
plt.axhline(0, color='black',linewidth=0.5)
plt.axvline(0, color='black',linewidth=0.5)
plt.grid(color = 'gray', linestyle = '--', linewidth = 0.5)
plt.title('常数b对超平面的影响 (二维空间下)')

# 显示图像
plt.show()
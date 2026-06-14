import numpy as np
import matplotlib.pyplot as plt
import matplotlib as mpl

# 设置中文字体（确保系统安装了微软雅黑字体）
mpl.rcParams['font.family'] = 'Microsoft YaHei'
mpl.rcParams['axes.unicode_minus'] = False  # 解决负号显示问题

# 定义直线方程参数（2x + 3y - 6 = 0）
a, b, c = 2, 3, -6

# 点P的坐标
px, py = 1, 4

# 计算点到直线的距离
distance = abs(a * px + b * py + c) / np.sqrt(a**2 + b**2)

# 计算垂足坐标（标准公式）
t = (a * px + b * py + c) / (a**2 + b**2)
qx = px - a * t
qy = py - b * t

# 生成直线上的点用于绘图
x_line = np.linspace(-2, 4, 100)
y_line = (-c - a * x_line) / b  # 由直线方程解出y

# 创建图形
plt.figure(figsize=(8, 6))

# 绘制直线（黑色实线）
plt.plot(x_line, y_line, color='black', linewidth=2, label='直线: 2x + 3y - 6 = 0')

# 绘制点P（粉红色）
plt.scatter(px, py, color='#FF69B4', s=50, label='点 P(1, 4)')

# 绘制垂足Q（蓝色）
plt.scatter(qx, qy, color='#4682B4', s=50, label='垂足 Q')

# 绘制距离线段（蓝色虚线）
plt.plot([px, qx], [py, qy], color='#4682B4', linestyle='--', linewidth=2)

# 添加距离标注（红色，位于两点中间）
mid_x = (px + qx) / 2
mid_y = (py + qy) / 2
plt.text(mid_x, mid_y, f'距离: {distance:.2f}', color='red', fontsize=12, ha='center', va='center')

# 设置坐标轴标签和标题
plt.xlabel('X')
plt.ylabel('Y')
plt.title('点到直线的距离')

# 添加图例（右上角）
plt.legend(loc='upper right')

# 显示网格
plt.grid(True, linestyle='-', alpha=0.3)

# 调整坐标轴范围（与目标图片一致）
plt.xlim(-2, 4)
plt.ylim(-1, 6)

# 显示图形
plt.tight_layout()
plt.show()

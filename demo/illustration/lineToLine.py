import numpy as np
import matplotlib.pyplot as plt
import matplotlib as mpl

# 设置中文字体
mpl.rcParams['font.family'] = 'Microsoft YaHei'
mpl.rcParams['axes.unicode_minus'] = False  # 解决负号显示问题

# 定义平行线方程参数（A=2, B=3）
A, B = 2, 3
C1 = -6  # L1: 2x + 3y - 6 = 0 → 2x + 3y + (-6) = 0
C2 = 4   # L2: 2x + 3y + 4 = 0

# 计算平行线之间的距离
distance = abs(C2 - C1) / np.sqrt(A**2 + B**2)

# 在 L1 上取一点 P（例如解方程 2x + 3y - 6 = 0 得到的点）
# 当 x=0 时，y = (6 - 2*0)/3 = 2 → P(0, 2)
px, py = 0, 2

# 生成直线上的点用于绘图
x_range = np.linspace(-6, 4, 100)
y_L1 = (-C1 - A * x_range) / B  # L1: y = (-A*x - C1)/B
y_L2 = (-C2 - A * x_range) / B  # L2: y = (-A*x - C2)/B

# 创建图形
plt.figure(figsize=(8, 6))

# 绘制 L1（淡蓝色）
plt.plot(x_range, y_L1, color='#4682B4', linewidth=2, label=f'L1: {A}x + {B}y + ({C1}) = 0')

# 绘制 L2（红色）
plt.plot(x_range, y_L2, color='red', linewidth=2, label=f'L2: {A}x + {B}y + ({C2}) = 0')

# 绘制点 P（淡粉色）
plt.scatter(px, py, color='#FF69B4', s=50, label='点P在L1上')

# 绘制距离线段（绿色虚线）
plt.plot([px, px], [py, py - distance], color='green', linestyle='--', linewidth=2)

# 添加距离标注（绿色框）
plt.annotate(f'距离 = {distance:.2f}',
             xy=(px, py - distance/2),
             xytext=(px + 0.5, py - distance/2),
             bbox=dict(boxstyle="round,pad=0.3", facecolor="lightgreen", alpha=0.7),
             arrowprops=dict(arrowstyle='->', color='green'),
             fontsize=12)

# 设置坐标轴标签和标题
plt.xlabel('X')
plt.ylabel('Y')
plt.title('两条平行线之间的距离公式|C1-C2|/√(A^2+B^2)')

# 添加图例
plt.legend(loc='upper right')

# 显示网格
plt.grid(True, linestyle='-', alpha=0.3)

# 调整坐标轴范围（与目标图片一致）
plt.xlim(-6, 4)
plt.ylim(-5, 5)

# 显示图形
plt.tight_layout()
plt.show()

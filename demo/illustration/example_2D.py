import matplotlib.pyplot as plt
import numpy as np
import matplotlib as mpl

# 设置中文字体
mpl.rcParams['font.family'] = 'Microsoft YaHei'
mpl.rcParams['axes.unicode_minus'] = False # 解决负号显示问题

# 创建一个图形和坐标轴
fig, ax = plt.subplots()

# 设置横轴和纵轴的标签
ax.set_xlabel('种植年限（年）')
ax.set_ylabel('受教育年限（年）')

# 设置横轴和纵轴的范围
ax.set_xlim(0, 40)
ax.set_ylim(0, 20)

# 画出直线 Y = X - 5，即 Y = X - 5
x = np.linspace(0, 40, 100)
y = x - 5
ax.plot(x, y, label='Y = X - 5')

# 标记两个示例点，颜色分别改为#87CEFA和#FFB6C1
ax.plot(5, 15, 'o', color='#87CEFA', label='愿意采纳新技术的农户 (5, 15)')
ax.plot(30, 6, 'o', color='#FFB6C1', label='不愿意采纳新技术的农户 (30, 6)')

# 添加图例
ax.legend()

# 添加标题
ax.set_title('种植年限与受教育年限对农户采纳新技术意愿的影响')

# 显示图形
plt.show()
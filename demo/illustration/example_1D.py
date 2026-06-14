import matplotlib.pyplot as plt
import numpy as np
import matplotlib as mpl

# 设置中文字体
mpl.rcParams['font.family'] = 'Microsoft YaHei'
mpl.rcParams['axes.unicode_minus'] = False  # 解决负号显示问题
# 创建一个数轴
fig, ax = plt.subplots()
ax.spines['left'].set_position('zero')
ax.spines['left'].set_color('none')
ax.spines['right'].set_color('none')
ax.spines['bottom'].set_position('zero')
ax.spines['top'].set_color('none')
ax.yaxis.set_major_locator(plt.NullLocator())
ax.xaxis.set_ticks_position('bottom')

# 设置数轴范围
ax.set_xlim(0, 100)
ax.set_ylim(-1, 1)

# 画出一个点表示60分
point = 60
ax.plot(point, 0, 'ro')  # 红色的点
ax.text(point, 0.1, '60', horizontalalignment='center')

# 标注区域
ax.fill_betweenx([0], 0, point, color='#87CEFA', alpha=0.3)
ax.text(30, 0.5, '不及格', horizontalalignment='center', color='#87CEFA')
ax.fill_betweenx([0], point, 100, color='#FFB6C1', alpha=0.3)
ax.text(80, 0.5, '及格', horizontalalignment='center', color='#FFB6C1')

# 添加标题
plt.title('学生成绩及格与不及格的划分')

# 显示图表
plt.show()
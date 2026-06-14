import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Wedge

# 数据准备
processes = ["反复髹漆与打磨", "选贝与处理", "镶嵌", "切割/构图", "设计与画稿", "抛光/推光"]
percentages = [30, 25, 16.7, 15, 10, 3.3]
# 红色系渐变（从深到浅）
colors = ['#8B0000', '#DC143C', '#FF4500', '#FF6347', '#FFB6C1', '#FFE4E1']
# 计算角度（心脏结构分为上腔和下腔，调整扇区分布模拟心脏解剖结构）
angles = np.cumsum([p * 3.6 for p in percentages])
start_angles = np.insert(angles[:-1], 0, 0)

# 创建画布
fig, ax = plt.subplots(figsize=(10, 12))
ax.set_aspect('equal')
ax.axis('off')

# 绘制心脏形扇区（模拟解剖图的左右心室、心房结构分布扇区）
center = (0, 0)
# 上半部分半径（主动脉区域）
radius_top = 1.2
# 下半部分半径（心室区域，略大以模拟心脏形状）
radius_bottom = 1.5

for i, (start, end, pct, color, process) in enumerate(zip(
        start_angles, angles, percentages, colors, processes
)):
    # 区分上半部分和下半部分扇区，模拟心脏解剖结构的上下比例
    if i in [0, 1, 2]:  # 上半部分扇区（反复髹漆、选贝、镶嵌）
        wedge = Wedge(center, radius_top, start, end, facecolor=color, edgecolor='white', linewidth=1.5)
    else:  # 下半部分扇区（切割、设计、抛光）
        wedge = Wedge(center, radius_bottom, start, end, facecolor=color, edgecolor='white', linewidth=1.5)
    ax.add_patch(wedge)

    # 添加标签（焦点工序“反复髹漆与打磨”字体最大、最醒目）
    mid_angle = (start + end) / 2
    # 区分上下扇区的标签半径
    radius_label = radius_top * 0.6 if i in [0, 1, 2] else radius_bottom * 0.6
    x = radius_label * np.cos(np.radians(mid_angle))
    y = radius_label * np.sin(np.radians(mid_angle))
    fontsize = 16 if i == 0 else 10
    fontweight = 'bold' if i == 0 else 'normal'
    ax.text(x, y, f"{process}\n{str(pct)}%", ha='center', va='center',
            fontsize=fontsize, fontweight=fontweight, color='white')

# 添加标题
ax.text(0, radius_bottom * 1.3, "工艺时间占比：匠人之心（心脏解剖形态）",
        ha='center', va='center', fontsize=18, fontweight='bold', color='#8B0000')

# 保存图片
plt.tight_layout()
plt.savefig("anatomical_heart_time_distribution.png", dpi=300, bbox_inches='tight')
plt.show()
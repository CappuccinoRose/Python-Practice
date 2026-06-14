import plotly.graph_objects as go

# 1. 数据准备（总时间240小时，计算各工序耗时）
total_hours = 240
hours = [p * total_hours / 100 for p in percentages]  # 各工序耗时
# 节点定义：左侧（总时间）→ 中间（各工序）→ 右侧（成果）
labels = ["总时间\n(240小时)",
          "反复髹漆与打磨", "选贝与处理", "镶嵌", "切割/构图", "设计与画稿", "抛光/推光",
          "匠人心力\n(成品)"]
# 节点索引（source→target的连接关系）
source = [0, 0, 0, 0, 0, 0]  # 左侧总时间节点
target = [1, 2, 3, 4, 5, 6]  # 中间各工序节点
second_source = [1, 2, 3, 4, 5, 6]  # 中间各工序节点
second_target = [7, 7, 7, 7, 7, 7]  # 右侧成果节点
# 合并连接关系
all_sources = source + second_source
all_targets = target + second_target
all_values = hours + hours  # 流宽度=耗时
# 颜色：与主视觉保持一致，中间工序用对应红色，两侧节点用深灰/浅灰
node_colors = ["#444444"] + colors + ["#DDDDDD"]
link_colors = [c + "80" for c in colors] + [c + "80" for c in colors]  # 半透明避免遮挡

# 2. 创建桑基图
fig = go.Figure(data=[go.Sankey(
    arrangement="snap",
    node=dict(
        pad=15,  # 节点间距
        thickness=20,  # 节点厚度
        line=dict(color="black", width=0.5),
        label=labels,
        color=node_colors
    ),
    link=dict(
        source=all_sources,
        target=all_targets,
        value=all_values,
        color=link_colors
    )
)])

# 3. 调整布局与标题
fig.update_layout(
    title_text="工艺时间流向：从投入到成果",
    font_size=12,
    width=800,
    height=500
)

# 4. 保存图片（可直接在浏览器打开交互）
fig.write_image("time_sankey_diagram.png", scale=3)
fig.show()
import turtle  # 导入turtle模块，用于绘制图形

# 定义一个颜色列表，包含6种颜色
color = ['pink', 'purple', 'blue', 'silver', 'gold', 'green']
# 设置turtle的绘制速度为最快（0表示最快）
turtle.speed(0)

# 使用for循环绘制图形，循环120次
for i in range(0, 120):
    # 设置画笔颜色，使用颜色列表中的颜色，通过取模运算循环使用颜色
    turtle.pencolor(color[i % 6])
    # 设置画笔粗细为3
    turtle.pensize(3)
    # 向前移动，移动距离为i+1（每次循环移动距离递增）
    turtle.forward(i + 1)
    # 向右旋转60度
    turtle.right(60)

# 隐藏turtle的画笔图标
turtle.hideturtle()
# 保持窗口显示，直到用户关闭窗口
turtle.done()

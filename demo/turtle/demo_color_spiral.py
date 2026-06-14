import turtle  # 导入turtle模块，用于绘制图形

t = turtle.Turtle()  # 创建一个海龟对象t，用于绘图
t.speed(0)  # 设置海龟的速度为最快（0表示最快，1-10表示不同速度）

colors = ['red', 'orange', 'yellow', 'green', 'blue', 'purple']  # 定义一个颜色列表，包含6种颜色

for i in range(360):  # 循环360次，每次绘制一条线段
    t.pencolor(colors[i % len(colors)])  # 根据循环次数i选择颜色，i%6确保颜色循环使用
    t.forward(i)  # 向前移动i个单位长度，每次循环移动距离递增
    t.right(59)  # 右转59度，使海龟改变方向，形成螺旋效果

turtle.done()  # 保持窗口打开，直到用户手动关闭


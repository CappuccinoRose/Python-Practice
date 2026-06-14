import turtle  # 导入turtle模块，用于绘制图形

p = turtle.Pen()  # 创建一个画笔对象，命名为p
p.pensize(2)  # 设置画笔的粗细为2像素
p.speed(0)  # 设置画笔移动速度为最快（0表示最快，1-10表示逐渐变慢）

colors = ['#FFB6C1', '#FFD700', '#ADFF2F', '#40E0D0', '#DDA0DD']   # 定义五个不同的颜色

for y in range(5):  # 外层循环，重复5次
    p.pencolor(colors[y])  # 设置当前花瓣的颜色
    for x in range(20):  # 内层循环，每次重复20次
        p.circle(x*10)  # 画一个圆，半径为x*10（每次循环半径递增）
    p.left(72)  # 画完20个圆后，画笔左转72度（5次共360度，形成五角星形状）

turtle.done()  # 保持窗口打开，直到用户手动关闭



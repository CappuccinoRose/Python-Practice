from turtle import *
from random import *
from math import *


def drawpetal(size):
    """绘制五瓣樱花花瓣"""
    begin_fill()
    for _ in range(5):
        circle(size, 60)  # 绘制60度的弧
        left(120)  # 转向绘制下一个花瓣
        circle(size, 60)
        left(60)
    end_fill()


def drawflower(x, y, size):
    """在指定位置绘制一朵樱花"""
    pu()
    goto(x, y)
    pd()

    # 随机生成樱花粉色（0.7-0.9红，0.5-0.7绿，0.6-0.8蓝）
    r = 0.7 + random() * 0.2
    g = 0.5 + random() * 0.2
    b = 0.6 + random() * 0.2

    # 花瓣外轮廓颜色
    pencolor(r, g, b)
    # 花瓣填充颜色（稍暗）
    fillcolor(r * 0.9, g * 0.9, b * 0.9)

    # 绘制花瓣
    drawpetal(size)

    # 绘制花蕊
    pu()
    forward(size * 0.2)
    dot(size * 0.8, (1.0, 0.9, 0.2))  # 黄色花蕊
    backward(size * 0.2)
    pd()


def tree(n, l):
    pd()  # 落笔，开始绘制
    t = cos(radians(heading() + 45)) / 8 + 0.25  # 计算颜色值，基于当前朝向
    pencolor(t, t, t)  # 设置画笔颜色为计算出的灰度值
    pensize(n / 3)  # 设置画笔粗细，随递归深度n变化
    forward(l)  # 向前移动距离l，绘制树干

    if n > 0:  # 如果递归深度n大于0，继续绘制分支
        b = random() * 15 + 10  # 随机生成左分支的角度偏移（10~25度）
        c = random() * 15 + 10  # 随机生成右分支的角度偏移（10~25度）
        d = l * (random() * 0.25 + 0.7)  # 随机生成下一级分支的长度（0.7~0.95倍当前长度）

        right(b)  # 右转b度，准备绘制左分支
        tree(n - 1, d)  # 递归绘制左分支（深度减1）
        left(b + c)  # 左转b+c度，准备绘制右分支
        tree(n - 1, d)  # 递归绘制右分支（深度减1）
        right(c)  # 右转c度，恢复原始朝向
    else:  # 如果递归深度n为0，绘制树叶（樱花）
        # 随机决定是否在末端绘制樱花
        if random() > 0.2:  # 80%的概率绘制樱花
            # 保存当前位置和朝向
            pos = position()
            head = heading()

            # 绘制樱花
            drawflower(pos[0], pos[1], 8)

            # 恢复位置和朝向
            pu()
            goto(pos)
            setheading(head)
            pd()

    pu()  # 抬笔
    backward(l)  # 后退距离l，回到分支起点


def falling_petals(count):
    """绘制飘落的花瓣"""
    for _ in range(count):
        # 随机位置
        x = randint(-400, 400)
        y = randint(-400, 400)

        # 随机大小
        size = uniform(1.0, 3.0)

        # 随机樱花粉色（比树上的稍淡）
        r = 0.7 + random() * 0.2
        g = 0.6 + random() * 0.2
        b = 0.7 + random() * 0.2

        # 保存当前状态
        saved_pos = position()
        saved_head = heading()
        saved_pencolor = pencolor()
        saved_fillcolor = fillcolor()

        # 绘制花瓣（不使用透明度）
        pu()
        goto(x, y)
        pd()
        pencolor(r, g, b)
        fillcolor(r * 0.9, g * 0.9, b * 0.9)
        drawpetal(size)

        # 恢复状态
        pu()
        goto(saved_pos)
        setheading(saved_head)
        pencolor(saved_pencolor)
        fillcolor(saved_fillcolor)
        pd()


# 设置画布背景色为淡蓝色（天空）
bgcolor(0.8, 0.9, 1.0)
# 隐藏海龟图标
ht()
# 设置绘制速度为最快
speed(0)
# 关闭动画效果，直接显示最终结果
tracer(0, 0)
# 调整起始位置
pu()
backward(100)
left(90)
pu()
backward(300)

# 绘制樱花树
tree(12, 100)

# 绘制飘落的花瓣
falling_petals(50)

# 更新画面
update()
done()

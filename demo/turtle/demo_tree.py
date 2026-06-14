from turtle import *  # 导入turtle模块的所有功能
from random import *  # 导入random模块的所有功能，用于生成随机数
from math import *  # 导入math模块的所有功能，用于数学计算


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

        left(b + c)  # 左转(b+c)度，准备绘制右分支
        tree(n - 1, d)  # 递归绘制右分支（深度减1）

        right(c)  # 右转c度，恢复原始朝向
    else:  # 如果递归深度n=0，绘制树叶
        right(90)  # 右转90度，准备绘制树叶
        n = cos(radians(heading() - 45)) / 4 + 0.5  # 计算树叶颜色值

        ran = random()  # 生成随机数，决定是否绘制粉色树叶
        if ran > 0.7:  # 30%概率绘制粉色树叶
            begin_fill()  # 开始填充
            circle(3)  # 绘制半径为3的圆
            fillcolor('pink')  # 设置填充颜色为粉色
        pencolor('pink')  # 设置画笔颜色为粉色
        circle(3)  # 绘制半径为3的圆（树叶）
        if ran > 0.7:  # 如果满足条件，结束填充
            end_fill()

        left(90)  # 左转90度，恢复原始朝向

        if random() > 0.7:  # 30%概率绘制额外的装饰点
            pu()  # 抬笔
            t = heading()  # 记录当前朝向
            an = -40 + random() * 40  # 随机生成角度偏移（-40~0度）
            setheading(an)  # 设置朝向为偏移角度
            dis = int(800 * random() * 0.5 + 400 * random() * 0.3 + 200 * random() * 0.2)  # 随机生成距离
            forward(dis)  # 移动到随机位置
            setheading(t)  # 恢复原始朝向
            pd()  # 落笔
            right(90)  # 右转90度
            n = cos(radians(heading() - 45)) / 4 + 0.5  # 计算装饰点颜色值
            pencolor(n * 0.5 + 0.5, 0.4 + n * 0.4, 0.4 + n * 0.4)  # 设置装饰点颜色
            circle(2)  # 绘制半径为2的圆（装饰点）
            left(90)  # 左转90度
            pu()  # 抬笔
            t = heading()  # 记录当前朝向
            setheading(an)  # 设置朝向为偏移角度
            backward(dis)  # 返回原位置
            setheading(t)  # 恢复原始朝向

    pu()  # 抬笔
    backward(l)  # 后退距离l，回到分支起点


# 设置画布背景色为淡蓝色（天空）
bgcolor(0.8, 0.9, 1.0)
# 隐藏海龟图标
ht()
# 设置绘制速度为最快
speed(0)
# 关闭动画效果，直接显示最终结果
tracer(0, 0)
# 抬笔
pu()
# 后退100单位
backward(100)
# 左转90度
left(90)
# 抬笔
pu()
# 后退300单位
backward(300)
# 调用tree函数绘制树，深度为12，初始长度为100
tree(12, 100)
# 保持窗口显示
done()

import turtle as t

# 设置画布大小和画笔速度
t.setup(500, 500)
t.speed(1)


# 定义绘制图形的函数
def draw_square():
    t.color("red")
    for _ in range(4):
        t.forward(200)
        t.left(90)


def draw_rectangle():
    t.color("green")
    for _ in range(2):
        t.forward(200)
        t.left(90)
        t.forward(100)
        t.left(90)


def draw_circle():
    t.color("blue")
    t.circle(60)


def draw_star():
    t.color("yellow","red")
    t.begin_fill()
    for _ in range(5):
        t.forward(300)
        t.left(144)
    t.end_fill()


def draw_octagon():
    t.color("purple")
    for _ in range(8):
        t.forward(80)
        t.left(45)


# 主程序循环
while True:
    print("您可以通过输入数字选择图形呈现形式：")
    print("1：正方形，2：长方形，3：圆形，4：五角星，5：八边形")

    try:
        num = int(input("请输入数字："))
    except ValueError:
        print("输入无效，请输入数字！")
        continue

    if num == 1:
        draw_square()
    elif num == 2:
        draw_rectangle()
    elif num == 3:
        draw_circle()
    elif num == 4:
        draw_star()
    elif num == 5:
        draw_octagon()
    else:
        print("输入数据有误，请重新输入！")
        continue

    # 询问用户是否继续
    continue_choice = input("图形绘制完成。是否继续？(yes/no)：").lower()
    if continue_choice != "yes":
        print("感谢使用该程序！")
        break

# 保持窗口显示
t.done()

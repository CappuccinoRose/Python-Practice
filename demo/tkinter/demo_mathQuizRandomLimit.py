import random
import tkinter as tk
from tkinter import ttk
from tkinter import font

# --- 全局变量 ---
num1 = 0
num2 = 0
operator = ""
answer = 0
entryresult = None


# --- 功能函数 ---

def generateexpression():
    """生成随机数学表达式"""
    global num1, num2, operator, answer, entryresult

    try:
        # 获取用户输入的最小值和最大值
        minvalue = int(entryminvalue.get())
        maxvalue = int(entrymaxvalue.get())

        # 验证输入
        if minvalue >= maxvalue:
            labelresult.config(text="最小值必须小于最大值", foreground="red")
            return

        # 生成随机数和运算符
        num1 = random.randint(minvalue, maxvalue)
        num2 = random.randint(minvalue, maxvalue)
        operator = random.choice(['+', '-', '*', '/'])

        # 计算答案
        if operator == '+':
            answer = num1 + num2
        elif operator == '-':
            answer = num1 - num2
        elif operator == '*':
            answer = num1 * num2
        elif operator == '/':
            # 确保除数不为零，并且结果为整数
            num2 = random.randint(1, maxvalue)
            answer = num1 // num2

        # 显示表达式
        expression = f"{num1} {operator} {num2} = ?"
        labelexpression.config(text=expression)

        # 清空结果显示和输入框，并重新聚焦
        labelresult.config(text="")
        entryresult.delete(0, tk.END)
        entryresult.focus_set()

    except ValueError:
        labelresult.config(text="请输入有效的数字", foreground="red")


def checkanswer():
    """检查用户输入的答案是否正确，并显示结果"""
    global answer, labelresult, entryresult

    user_answer_str = entryresult.get()

    if not user_answer_str:
        labelresult.config(text="请输入答案", foreground="red")
        return

    try:
        user_answer = int(user_answer_str)

        if user_answer == answer:
            labelresult.config(text="正确！", foreground="green")
        else:
            labelresult.config(text=f"错误！正确答案是 {answer}", foreground="red")

    except ValueError:
        labelresult.config(text="请输入有效的数字", foreground="red")


# --- 界面创建与美化 ---

# 1. 创建主窗口
root = tk.Tk()
root.title("--随机数学表达式生成器--Made by CappuccinoRose")
root.geometry("300x450")  # 稍微放大一点以适应新的布局
# root.configure(bg='#f5f5f5')  # 设置窗口背景色
# 设置主题颜色
style = ttk.Style()
style.theme_use('default')
style.configure('.', background='#E6F7E6', foreground='black')

# 2. 创建一个主框架，用于内部布局，增加内边距
main_frame = ttk.Frame(root, padding="10 10 10 10")
main_frame.pack(fill=tk.BOTH, expand=True)

# 3. 定义样式
style = ttk.Style()
# 配置按钮样式
style.configure('TButton', font=('Arial', 11, 'bold'), padding=10)
style.configure('TLabel', font=('Arial', 12))
style.configure('TEntry', font=('Arial', 12), padding=5)  # 为输入框增加内边距
# 设置按钮主题颜色（绿色）
style.map('TButton',
          foreground=[('pressed', 'white'), ('active', 'white')],
          background=[('pressed', '!disabled', '#388E3C'), ('active', '#66BB6A')]
          )

# 4. 使用 grid 布局管理器放置所有组件
# 第0行: 标题
ttk.Label(main_frame, text="随机数学表达式生成器", font=('Arial', 18, 'bold')).grid(row=0, column=0, columnspan=2, pady=(0, 20))

# 第1行: 最小值
ttk.Label(main_frame, text="最小值:").grid(row=1, column=0, sticky=tk.W, pady=5)
entryminvalue = ttk.Entry(main_frame)
entryminvalue.grid(row=1, column=1, sticky=(tk.W, tk.E), pady=5)

# 第2行: 最大值
ttk.Label(main_frame, text="最大值:").grid(row=2, column=0, sticky=tk.W, pady=5)
entrymaxvalue = ttk.Entry(main_frame)
entrymaxvalue.grid(row=2, column=1, sticky=(tk.W, tk.E), pady=5)

# 第3行: 生成按钮
buttongenerate = ttk.Button(main_frame, text="生成表达式", command=generateexpression)
buttongenerate.grid(row=3, column=0, columnspan=2, pady=15)

# 第4行: 表达式显示
labelexpression = ttk.Label(main_frame, text="", font=('Arial', 16, 'bold'))
labelexpression.grid(row=4, column=0, columnspan=2, pady=10)

# 第5行: 答案输入
ttk.Label(main_frame, text="你的答案:").grid(row=5, column=0, sticky=tk.W, pady=5)
entryresult = ttk.Entry(main_frame)
entryresult.grid(row=5, column=1, sticky=(tk.W, tk.E), pady=5)

# 第6行: 检查按钮
buttoncheck = ttk.Button(main_frame, text="检查答案", command=checkanswer)
buttoncheck.grid(row=6, column=0, columnspan=2, pady=15)

# 第7行: 结果显示
labelresult = ttk.Label(main_frame, text="", font=('Arial', 12, 'italic'))
labelresult.grid(row=7, column=0, columnspan=2, pady=10)

# --- 事件绑定和启动主循环 ---

# 绑定回车键到检查答案函数
root.bind('<Return>', lambda event: checkanswer())

# 运行主循环
root.mainloop()




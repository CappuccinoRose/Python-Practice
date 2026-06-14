import tkinter as tk  # 导入tkinter模块，用于创建图形用户界面
from tkinter import ttk, messagebox  # 从tkinter模块中导入ttk和messagebox

history = []  # 创建一个空列表，用于存储历史记录

def add_char(char: str) -> None:  # 定义一个函数，用于在显示屏上添加字符
    """在显示屏上添加字符"""
    display.insert(tk.END, char)  # 在显示屏的末尾添加字符

def clear_display() -> None:  # 定义一个函数，用于清除显示屏上的所有字符
    """清除显示屏上的所有字符"""
    display.delete(0, tk.END)  # 删除显示屏上的所有字符

def delete_char() -> None:  # 定义一个函数，用于删除显示屏上的最后一个字符
    """删除显示屏上的最后一个字符"""
    current_text = display.get()  # 获取显示屏上的文本
    if current_text:  # 如果显示屏上有文本
        display.delete(len(current_text)-1)  # 删除显示屏上的最后一个字符

def calculate() -> None:  # 定义一个函数，用于计算显示屏上表达式的结果，并显示结果
    """计算显示屏上表达式的结果，并显示结果"""
    try:  # 尝试执行以下代码
        expression = display.get()  # 获取显示屏上的表达式
        result = eval(expression)  # 计算表达式的结果
        history.append(f"{expression} = {result}")  # 将结果添加到历史记录中
        clear_display()  # 清除显示屏上的所有字符
        display.insert(tk.END, str(result))  # 在显示屏上显示结果
    except ZeroDivisionError:  # 如果发生除零错误
        messagebox.showerror("错误", "除零错误")  # 显示一个错误消息框
    except Exception:  # 如果发生其他错误
        messagebox.showerror("错误", "无效的表达式")  # 显示一个错误消息框

def show_history() -> None:  # 定义一个函数，用于显示历史记录
    """显示历史记录"""
    messagebox.showinfo("历史记录", "\n".join(history))  # 显示一个信息消息框，内容为历史记录

# 创建主窗口
root = tk.Tk()  # 创建主窗口
root.title("简单计算器")  # 设置主窗口的标题

# 创建显示屏
display = ttk.Entry(root, font=("Arial", 18))  # 创建一个文本框，用于显示表达式和结果
display.grid(row=0, column=0, columnspan=4, padx=10, pady=10)  # 将文本框添加到主窗口上

# 定义按钮上的文本
buttons = [  # 定义按钮上的文本
    '7', '8', '9', '/',
    '4', '5', '6', '*',
    '1', '2', '3', '-',
    '0', '.', '=', '+'
]

# 布局按钮
row_val = 1  # 定义按钮的行位置
col_val = 0  # 定义按钮的列位置
for button_text in buttons:  # 对于每一个按钮文本
    action = lambda x=button_text: add_char(x) if x != '=' else calculate()  # 定义按钮的动作
    button = ttk.Button(root, text=button_text, command=action, width=5)  # 创建一个按钮
    button.grid(row=row_val, column=col_val, padx=5, pady=5)  # 将按钮添加到主窗口上
    col_val += 1      # 列位置加1
    if col_val > 3:   # 如果列位置大于3
        col_val = 0   # 列位置重置为0
        row_val += 1  # 行位置加1

# 添加删除和清除按钮
ttk.Button(root, text="C", command=clear_display, width=5).grid(row=row_val, column=0, padx=5, pady=5)  # 创建一个清除按钮，并添加到主窗口上
ttk.Button(root, text="DEL", command=delete_char, width=5).grid(row=row_val, column=1, padx=5, pady=5)  # 创建一个删除按钮，并添加到主窗口上

# 添加历史记录按钮
ttk.Button(root, text="历史记录", command=show_history, width=10).grid(row=row_val, column=2, columnspan=2, padx=5, pady=5)  # 创建一个历史记录按钮，并添加到主窗口上

# 设置主题
style = ttk.Style()      # 创建一个样式对象
style.theme_use('clam')  # 设置主题为'clam'

style.configure('TButton', foreground='black', background='lightgray')  # 设置按钮的前景色为黑色，背景色为浅灰色

root.mainloop()  # 开始主循环
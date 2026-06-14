import random
import tkinter as tk
from tkinter import messagebox
from threading import Timer

class MathQuiz:
    def __init__(self, master):
        self.master = master
        self.master.title("--数学四则运算小程序--Made by CappuccinoRose")
        self.master.geometry("400x400")
        self.master.iconbitmap('hourglass')
        # 背景为浅绿色
        self.master.configure(background="#bee3b5")

        # 创建渐变背景头部和尾部
        self.canvas = tk.Canvas(self.master, width=400, height=40)
        self.canvas.pack(side="top")
        self.create_gradient_background()
        self.canvas = tk.Canvas(self.master, width=400, height=40)
        self.canvas.pack(side="bottom")
        self.create_gradient_background()

        # 设置按钮框架
        self.frame_buttons = tk.Frame(self.master,width=100)
        self.frame_buttons.pack(pady=15,ipady=5) # 默认显示
        # 开始答题和结束答题按钮
        self.start_button = tk.Button(self.frame_buttons,text="开始答题", command=self.start_quiz)
        self.start_button.pack(side=tk.LEFT, padx=15,ipadx=5)
        self.cancel_button = tk.Button(self.frame_buttons, text="结束答题", command=self.cancel_quiz)
        self.cancel_button.pack(side=tk.RIGHT, padx=15,ipady=5)

        # 答题区域框架
        self.frame_quiz = tk.Frame(self.master)
        self.frame_quiz.pack_forget()  # 默认不显示

        # 提示答题要求
        self.prompt_label = tk.Label(self.frame_quiz, text="请在半分钟内输入您的答案:",font=("Arial", 12))
        self.prompt_label.pack(pady=15,ipadx=5)

        # 问题标签
        self.question_label = tk.Label(self.frame_quiz, text="", font=("Arial", 16))
        self.question_label.pack(pady=15)

        # 答案输入框
        self.answer_entry = tk.Entry(self.frame_quiz)
        self.answer_entry.pack(pady=15)

        # 提交答案按钮
        self.submit_button = tk.Button(self.frame_quiz, text="提交答案", command=self.submit_answer)
        self.submit_button.pack(pady=15)

        # 计时器
        self.timer = None


    def create_gradient_background(self):
        # 定义渐变颜色
        colors = [(173, 216, 230), (255, 255, 224), (255, 192, 203)]
        step = 2  # 渐变块的大小

        # 计算颜色插值
        def interpolate_color(color1, color2, t):
            return tuple(int(a + (b - a) * t) for a, b in zip(color1, color2))

        # 绘制渐变矩形
        height = 40
        for i in range(0, height, step):
            t = i / height
            if t <= 0.5:
                color = interpolate_color(colors[0], colors[1], t * 2)
            else:
                color = interpolate_color(colors[1], colors[2], (t - 0.5) * 2)
            color_hex = '#{:02x}{:02x}{:02x}'.format(*color)
            self.canvas.create_rectangle(0, i, 400, i + step, fill=color_hex, outline=color_hex)

    def start_quiz(self):
        self.frame_quiz.pack()  # 显示答题区域
        self.generate_question()
        self.start_button.config(state=tk.DISABLED)  # 禁用开始按钮
        self.timer = Timer(30, self.timeout)  # 设置半分钟计时器
        self.timer.start()

    def cancel_quiz(self):
        if self.timer:
            self.timer.cancel()  # 停止计时器
        self.frame_quiz.pack_forget()  # 隐藏答题区域
        self.answer_entry.delete(0, tk.END)  # 清空答案输入框
        self.start_button.config(state=tk.NORMAL)  # 启用开始按钮

    def generate_question(self):
        num1 = random.randint(1, 10)
        num2 = random.randint(1, 10)
        self.operator = random.choice(['+', '-', '*','/'])
        self.correct_answer = eval(f"{num1}{self.operator}{num2}")
        self.question_label.config(text=f"{num1} {self.operator} {num2} = ?")

    def submit_answer(self):
        try:
            user_answer = float(self.answer_entry.get())
            if user_answer == self.correct_answer:
                messagebox.showinfo("正确", "恭喜你，答对了！")
            else:
                messagebox.showinfo("错误", f"正确答案是：{self.correct_answer}")
        except ValueError:
            messagebox.showerror("错误", "请输入一个有效的数字。")


    def timeout(self):
        messagebox.showinfo("时间到", "时间已到，请点击开始答题再次尝试。")
        self.cancel_quiz()


if __name__ == "__main__":
    root = tk.Tk()
    app = MathQuiz(root)
    root.mainloop()


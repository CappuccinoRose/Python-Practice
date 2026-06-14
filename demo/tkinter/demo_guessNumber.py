import random
import tkinter as tk

class GuessNumber:
    """猜数游戏,猜测一个1-1024之间的整数，最多猜10次。"""

    def __init__(self, master):
        """初始化游戏界面,并生成一个1-1024之间的整数。,并初始化剩余猜测次数为10次。"""
        self.master = master
        self.master.title("--猜数游戏--Made by CappuccinoRose")  # 设置窗口标题
        self.master.geometry("300x250")  # 设置窗口大小
        self.master.configure(background='#e3fffb') # 设置窗口背景颜色

        self.lower_bound = 1  # 猜测数的下界
        self.upper_bound = 1024  # 猜测数的上界
        self.number = random.randint(self.lower_bound, self.upper_bound)  # 生成一个1-1024之间的整数
        self.remaining_guesses = 10  # 剩余猜测次数
        # 设置标签
        self.guess_label = tk.Label(self.master,
                                    text=f"请输入一个{self.lower_bound}-{self.upper_bound}之间的整数：",font=16)
        # 设置标签的位置
        self.guess_label.pack(pady=10)
        #提示要求
        self.prompt_label = tk.Label(self.master,
                                    text=f"注意你一共只有{self.remaining_guesses}次机会哦！")
        # 设置标签的位置
        self.prompt_label.pack(pady=10)

        # 设置输入框,用于输入猜测的数
        self.guess_entry = tk.Entry(self.master)
        # 设置输入框的位置
        self.guess_entry.pack(pady=10)
        # 设置按钮,用于提交猜测的数
        self.guess_button = tk.Button(self.master, text="猜数", font=14,command=self.guess)
        # 设置按钮的位置
        self.guess_button.pack(pady=10,ipadx=5)
        # 设置标签,用于显示猜测结果
        self.result_label = tk.Label(self.master, text=f"你还有{self.remaining_guesses}次机会")
        self.result_label.pack(pady=10)  # 设置标签的位置

    def guess(self):
        """猜测数的处理函数,用于处理猜测数的逻辑。"""
        guess = int(self.guess_entry.get())  # 获取输入框中的猜测数

        self.remaining_guesses -= 1  # 剩余猜测次数减1

        if guess == self.number:  # 判断猜测数是否等于生成的数
            self.result_label.config(text="太厉害了，你只用了{self.remaining_guesses}次就猜中了！")  # 设置标签的文本
            self.guess_button.config(state=tk.DISABLED)  # 设置按钮为禁用状态
        elif guess > self.number:  # 判断猜测数是否大于生成的数
            self.result_label.config(text=f"猜的数大了,你还有{self.remaining_guesses}次机会。")  # 设置标签的文本
        else:
            self.result_label.config(text=f"猜的数小了,你还有{self.remaining_guesses}次机会。")  # 设置标签的文本

        if self.remaining_guesses == 0:  # 判断剩余猜测次数是否为0
            self.result_label.config(text=f"你没猜中哦，正确的数是{self.number}。")  # 设置标签的文本
            self.guess_button.config(state=tk.DISABLED)  # 设置按钮为禁用状态
        else:
            self.guess_entry.delete(0, tk.END)  # 清空输入框
            self.guess_entry.focus()  # 设置输入框获取焦点


if __name__ == "__main__":
    root = tk.Tk()  # 创建一个窗口
    app = GuessNumber(root)  # 创建一个猜数游戏对象
    root.mainloop()  # 进入事件循环
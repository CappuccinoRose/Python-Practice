import tkinter as tk
from tkinter import ttk, messagebox
from tkinter.scrolledtext import ScrolledText


class ChickenProblemSolver:
    def __init__(self, master):
        """初始化应用程序界面"""
        self.master = master
        master.title("--百钱百鸡问题求解器--Made by CappuccinoRose")
        master.geometry("600x600")

        # 设置样式
        self.setup_styles()

        # 创建界面组件
        self.create_widgets()

        # 设置默认值
        self.entry_n.insert(0, "100")
        self.entry_m.insert(0, "100")

    def setup_styles(self):
        """配置应用程序样式"""
        self.style = ttk.Style()
        self.style.configure('TFrame', background='#e3fffb')
        self.style.configure('TLabel', background='#e3fffb', font=('微软雅黑', 10))
        self.style.configure('TButton', font=('微软雅黑', 10), padding=5)
        self.style.configure('Title.TLabel', font=('微软雅黑', 14, 'bold'))

        self.bg_color = '#e3fffb'
        self.button_color = '#4a7a8c'
        self.text_bg = '#ffffff'

    def create_widgets(self):
        """创建所有界面组件"""
        # 主框架
        main_frame = ttk.Frame(self.master, padding="10")
        main_frame.pack(fill=tk.BOTH, expand=True)

        # 标题
        title_label = ttk.Label(
            main_frame,
            text="百钱百鸡问题求解器",
            style='Title.TLabel'
        )
        title_label.pack(pady=(0, 15))

        # 输入面板
        input_frame = ttk.Frame(main_frame)
        input_frame.pack(fill=tk.X, pady=5)

        # 总钱数输入
        label_n = ttk.Label(input_frame, text="总钱数:")
        label_n.grid(row=0, column=0, padx=5, sticky=tk.W)
        self.entry_n = ttk.Entry(input_frame, width=15)
        self.entry_n.grid(row=0, column=1, padx=5)

        # 总鸡数输入
        label_m = ttk.Label(input_frame, text="总鸡数:")
        label_m.grid(row=1, column=0, padx=5, sticky=tk.W)
        self.entry_m = ttk.Entry(input_frame, width=15)
        self.entry_m.grid(row=1, column=1, padx=5)

        # 按钮面板
        button_frame = ttk.Frame(main_frame)
        button_frame.pack(pady=10)

        self.calc_button = ttk.Button(
            button_frame,
            text="计算解",
            command=self.calculate,
            style='TButton'
        )
        self.calc_button.pack(side=tk.LEFT, padx=5)

        self.enum_button = ttk.Button(
            button_frame,
            text="枚举过程",
            command=self.enumerate_process,
            style='TButton'
        )
        self.enum_button.pack(side=tk.LEFT, padx=5)

        self.clear_button = ttk.Button(
            button_frame,
            text="清空结果",
            command=self.clear_result,
            style='TButton'
        )
        self.clear_button.pack(side=tk.LEFT, padx=5)

        # 结果文本框
        result_frame = ttk.Frame(main_frame)
        result_frame.pack(fill=tk.BOTH, expand=True)

        self.text_result = ScrolledText(
            result_frame,
            width=60,
            height=20,
            wrap=tk.WORD,
            font=('Consolas', 10),
            bg=self.text_bg
        )
        self.text_result.pack(fill=tk.BOTH, expand=True)

        # 状态栏
        self.status_var = tk.StringVar()
        self.status_var.set("就绪")
        status_bar = ttk.Label(
            main_frame,
            textvariable=self.status_var,
            relief=tk.SUNKEN,
            anchor=tk.W
        )
        status_bar.pack(fill=tk.X, pady=(5, 0))

    def validate_input(self):
        """验证输入是否有效"""
        try:
            n = int(self.entry_n.get())
            m = int(self.entry_m.get())

            if n <= 0 or m <= 0:
                messagebox.showerror("错误", "请输入正整数")
                return False

            return True
        except ValueError:
            messagebox.showerror("错误", "请输入有效的整数")
            return False

    def calculate(self):
        """计算符合条件的解"""
        if not self.validate_input():
            return

        n = int(self.entry_n.get())
        m = int(self.entry_m.get())

        self.text_result.config(state=tk.NORMAL)
        self.text_result.delete(1.0, tk.END)

        solutions = []
        for x in range(n + 1):
            for y in range(n + 1 - x):
                z = n - x - y
                if z >= 0 and x * 5 + y * 3 + z / 3 == m:
                    solutions.append((x, y, z))

        if solutions:
            self.text_result.insert(tk.END, "找到以下解:\n\n")
            for idx, (x, y, z) in enumerate(solutions, 1):
                self.text_result.insert(
                    tk.END,
                    f"解{idx}: 公鸡{x}只，母鸡{y}只，小鸡{z}只\n"
                )
            self.status_var.set(f"找到 {len(solutions)} 个解")
        else:
            self.text_result.insert(tk.END, "无解")
            self.status_var.set("无解")

        self.text_result.config(state=tk.DISABLED)

    def enumerate_process(self):
        """枚举所有可能的组合并显示验证过程"""
        if not self.validate_input():
            return

        n = int(self.entry_n.get())
        m = int(self.entry_m.get())

        self.text_result.config(state=tk.NORMAL)
        self.text_result.delete(1.0, tk.END)
        self.text_result.insert(tk.END, "开始枚举所有可能组合...\n\n")

        solution_count = 0

        for x in range(n + 1):
            for y in range(n + 1 - x):
                z = n - x - y
                if z >= 0:
                    self.text_result.insert(
                        tk.END,
                        f"组合: 公鸡{x}只，母鸡{y}只，小鸡{z}只 => "
                    )

                    if x * 5 + y * 3 + z / 3 == m:
                        self.text_result.insert(tk.END, "符合条件\n", 'valid')
                        solution_count += 1
                    else:
                        self.text_result.insert(tk.END, "不符合条件\n", 'invalid')

                    self.text_result.see(tk.END)
                    self.master.update()

        self.text_result.insert(tk.END, f"\n枚举完成，共找到 {solution_count} 个解\n")
        self.status_var.set(f"枚举完成，共找到 {solution_count} 个解")
        self.text_result.config(state=tk.DISABLED)

    def clear_result(self):
        """清空结果文本框"""
        self.text_result.config(state=tk.NORMAL)
        self.text_result.delete(1.0, tk.END)
        self.text_result.config(state=tk.DISABLED)
        self.status_var.set("就绪")


if __name__ == "__main__":
    root = tk.Tk()
    app = ChickenProblemSolver(root)

    # 配置文本标签样式
    app.text_result.tag_config('valid', foreground='green')
    app.text_result.tag_config('invalid', foreground='red')

    root.mainloop()

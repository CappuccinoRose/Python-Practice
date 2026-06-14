import tkinter as tk
import math


class GeometryCalculator:
    def __init__(self, master):
        self.master = master
        self.master.title("--几何体计算器--Made by CappuccinoRose")
        self.master.geometry("400x400")

        # 几何体类型变量
        self.geometry_type = tk.StringVar()
        self.geometry_type.set("球体")

        # 输入变量
        self.radius = tk.StringVar()
        self.radius.set("1")
        self.length = tk.StringVar()
        self.length.set("1")
        self.width = tk.StringVar()
        self.width.set("1")
        self.height = tk.StringVar()
        self.height.set("1")
        self.side = tk.StringVar()  # 正三棱柱边长
        self.side.set("1")

        # 结果变量
        self.result = tk.StringVar()
        self.result.set("请选择几何体类型并输入参数")

        # 创建控件框架
        self.input_frame = tk.Frame(self.master)
        self.input_frame.pack(pady=10)

        # 几何体类型选择
        self.type_label = tk.Label(self.master, text="请选择几何体类型：")
        self.type_label.pack()

        geometry_types = ["球体", "正方体", "长方体", "圆柱体", "圆锥体", "正三棱柱"]
        self.type_menu = tk.OptionMenu(self.master, self.geometry_type, *geometry_types, command=self.update_inputs)
        self.type_menu.pack()

        # 输入控件（初始隐藏）
        self.radius_frame = tk.Frame(self.input_frame)
        self.radius_label = tk.Label(self.radius_frame, text="半径:")
        self.radius_entry = tk.Entry(self.radius_frame, textvariable=self.radius, width=10)

        self.length_frame = tk.Frame(self.input_frame)
        self.length_label = tk.Label(self.length_frame, text="长度:")
        self.length_entry = tk.Entry(self.length_frame, textvariable=self.length, width=10)

        self.width_frame = tk.Frame(self.input_frame)
        self.width_label = tk.Label(self.width_frame, text="宽度:")
        self.width_entry = tk.Entry(self.width_frame, textvariable=self.width, width=10)

        self.height_frame = tk.Frame(self.input_frame)
        self.height_label = tk.Label(self.height_frame, text="高度:")
        self.height_entry = tk.Entry(self.height_frame, textvariable=self.height, width=10)

        self.side_frame = tk.Frame(self.input_frame)
        self.side_label = tk.Label(self.side_frame, text="边长:")
        self.side_entry = tk.Entry(self.side_frame, textvariable=self.side, width=10)

        # 计算按钮
        self.calc_button = tk.Button(self.master, text="计算", command=self.calculate)
        self.calc_button.pack(pady=10)

        # 结果显示
        self.result_label = tk.Label(self.master, textvariable=self.result, wraplength=350)
        self.result_label.pack()

        # 初始显示
        self.update_inputs()

    def update_inputs(self, *args):
        # 隐藏所有输入框
        for widget in self.input_frame.winfo_children():
            widget.pack_forget()

        geometry_type = self.geometry_type.get()

        if geometry_type == "球体":
            self.radius_label.pack(side=tk.LEFT)
            self.radius_entry.pack(side=tk.LEFT)
            self.radius_frame.pack()

        elif geometry_type == "正方体":
            self.length_label.pack(side=tk.LEFT)
            self.length_entry.pack(side=tk.LEFT)
            self.length_frame.pack()

        elif geometry_type == "长方体":
            self.length_label.pack(side=tk.LEFT)
            self.length_entry.pack(side=tk.LEFT)
            self.length_frame.pack()

            self.width_label.pack(side=tk.LEFT)
            self.width_entry.pack(side=tk.LEFT)
            self.width_frame.pack()

            self.height_label.pack(side=tk.LEFT)
            self.height_entry.pack(side=tk.LEFT)
            self.height_frame.pack()

        elif geometry_type in ["圆柱体", "圆锥体"]:
            self.radius_label.pack(side=tk.LEFT)
            self.radius_entry.pack(side=tk.LEFT)
            self.radius_frame.pack()

            self.height_label.pack(side=tk.LEFT)
            self.height_entry.pack(side=tk.LEFT)
            self.height_frame.pack()

        elif geometry_type == "正三棱柱":
            self.side_label.pack(side=tk.LEFT)
            self.side_entry.pack(side=tk.LEFT)
            self.side_frame.pack()

            self.height_label.pack(side=tk.LEFT)
            self.height_entry.pack(side=tk.LEFT)
            self.height_frame.pack()

    def calculate(self):
        try:
            geometry_type = self.geometry_type.get()

            if geometry_type == "球体":
                radius = float(self.radius.get())
                surface_area = 4 * math.pi * radius ** 2
                volume = (4 / 3) * math.pi * radius ** 3

            elif geometry_type == "正方体":
                length = float(self.length.get())
                surface_area = 6 * length ** 2
                volume = length ** 3

            elif geometry_type == "长方体":
                length = float(self.length.get())
                width = float(self.width.get())
                height = float(self.height.get())
                surface_area = 2 * (length * width + length * height + width * height)
                volume = length * width * height

            elif geometry_type == "圆柱体":
                radius = float(self.radius.get())
                height = float(self.height.get())
                surface_area = 2 * math.pi * radius * (radius + height)
                volume = math.pi * radius ** 2 * height

            elif geometry_type == "圆锥体":
                radius = float(self.radius.get())
                height = float(self.height.get())
                slant_height = math.sqrt(radius ** 2 + height ** 2)
                surface_area = math.pi * radius * (radius + slant_height)
                volume = (1 / 3) * math.pi * radius ** 2 * height

            elif geometry_type == "正三棱柱":
                side = float(self.side.get())
                height = float(self.height.get())
                base_area = (math.sqrt(3) / 4) * side ** 2
                surface_area = 2 * base_area + 3 * side * height
                volume = base_area * height

            else:
                surface_area = 0
                volume = 0

            self.result.set(f"表面积: {surface_area:.2f}\n体积: {volume:.2f}")

        except ValueError:
            self.result.set("错误: 请输入有效的数字")


if __name__ == "__main__":
    root = tk.Tk()
    app = GeometryCalculator(root)
    root.mainloop()

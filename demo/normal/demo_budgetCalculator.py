import tkinter as tk
from tkinter import messagebox
from tkinter import filedialog
import json


def calculate_finances(income, expenses, savings_goal):
    monthly_balance = income - expenses
    if monthly_balance > 0:
        months_to_goal = savings_goal / monthly_balance
    else:
        months_to_goal = float('inf')  # 无法实现储蓄目标
    return monthly_balance, months_to_goal


def on_calculate():
    try:
        income = float(income_entry.get())
        rent = float(rent_entry.get())
        food = float(food_entry.get())
        entertainment = float(entertainment_entry.get())
        other = float(other_entry.get())
        savings_goal = float(goal_entry.get())

        total_expenses = rent + food + entertainment + other
        balance, months = calculate_finances(income, total_expenses, savings_goal)

        result_text = f"每月结余: {balance:.2f} 元\n"
        if months == float('inf'):
            result_text += "当前支出超过收入，无法实现储蓄目标。"
        else:
            result_text += f"达到储蓄目标需要的月份: {months:.1f}"

        result_label.config(text=result_text)
    except ValueError:
        messagebox.showerror("输入错误", "请输入有效的数字")


def save_data():
    data = {
        "income": income_entry.get(),
        "rent": rent_entry.get(),
        "food": food_entry.get(),
        "entertainment": entertainment_entry.get(),
        "other": other_entry.get(),
        "savings_goal": goal_entry.get()
    }
    file_path = filedialog.asksaveasfilename(defaultextension=".json", filetypes=[("JSON files", "*.json")])
    if file_path:
        with open(file_path, 'w') as f:
            json.dump(data, f)
        messagebox.showinfo("保存成功", "数据已保存")


def load_data():
    file_path = filedialog.askopenfilename(filetypes=[("JSON files", "*.json")])
    if file_path:
        with open(file_path, 'r') as f:
            data = json.load(f)
            income_entry.delete(0, tk.END)
            income_entry.insert(0, data.get("income", ""))
            rent_entry.delete(0, tk.END)
            rent_entry.insert(0, data.get("rent", ""))
            food_entry.delete(0, tk.END)
            food_entry.insert(0, data.get("food", ""))
            entertainment_entry.delete(0, tk.END)
            entertainment_entry.insert(0, data.get("entertainment", ""))
            other_entry.delete(0, tk.END)
            other_entry.insert(0, data.get("other", ""))
            goal_entry.delete(0, tk.END)
            goal_entry.insert(0, data.get("savings_goal", ""))
        messagebox.showinfo("加载成功", "数据已加载")


app = tk.Tk()
app.title("个人理财计算器")

# 输入框和标签
tk.Label(app, text="每月收入:").grid(row=0, column=0)
income_entry = tk.Entry(app)
income_entry.grid(row=0, column=1)

tk.Label(app, text="房租:").grid(row=1, column=0)
rent_entry = tk.Entry(app)
rent_entry.grid(row=1, column=1)

tk.Label(app, text="食品支出:").grid(row=2, column=0)
food_entry = tk.Entry(app)
food_entry.grid(row=2, column=1)

tk.Label(app, text="娱乐支出:").grid(row=3, column=0)
entertainment_entry = tk.Entry(app)
entertainment_entry.grid(row=3, column=1)

tk.Label(app, text="其他支出:").grid(row=4, column=0)
other_entry = tk.Entry(app)
other_entry.grid(row=4, column=1)

tk.Label(app, text="储蓄目标:").grid(row=5, column=0)
goal_entry = tk.Entry(app)
goal_entry.grid(row=5, column=1)

# 计算按钮
calculate_button = tk.Button(app, text="计算", command=on_calculate)
calculate_button.grid(row=6, column=0, columnspan=2)

# 保存和加载按钮
save_button = tk.Button(app, text="保存数据", command=save_data)
save_button.grid(row=7, column=0)

load_button = tk.Button(app, text="加载数据", command=load_data)
load_button.grid(row=7, column=1)

# 结果显示
result_label = tk.Label(app, text="")
result_label.grid(row=8, column=0, columnspan=2)

app.mainloop()
import pandas as pd
import matplotlib.pyplot as plt
plt.rcParams["font.family"] = ["SimHei"]
df = pd.read_excel("副本三年二班身高体重数据.xlsx")
# 按性别拆分
男生数据 = df[df["性别"] == "男"]
女生数据 = df[df["性别"] == "女"]
# 画散点图
plt.scatter(男生数据["身高(cm)"], 男生数据["体重(kg)"], color="blue",
label="男生")
plt.scatter(女生数据["身高(cm)"], 女生数据["体重(kg)"], color="red",
label="女生")
plt.title("身高体重散点图")
plt.xlabel("身高(cm)")
plt.ylabel("体重(kg)")
plt.legend()
plt.show()
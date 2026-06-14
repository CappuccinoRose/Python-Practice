import pandas as pd
import numpy as np
from matplotlib import font_manager
import matplotlib.pyplot as plt
from statsmodels.tsa.seasonal import seasonal_decompose
from statsmodels.graphics.tsaplots import plot_acf, plot_pacf

# 设置中文字体
plt.rcParams['font.sans-serif'] = ['Microsoft YaHei']  # 使用微软雅黑
plt.rcParams['axes.unicode_minus'] = False  # 解决负号显示问题

# 读取数据
data = {
    '年份': [2024, 2023, 2022, 2021, 2020, 2019, 2018, 2017, 2016, 2015, 2014, 2013, 2012, 2011, 2010, 2009, 2008, 2007, 2006, 2005, 2004, 2003, 2002, 2001, 2000, 1999, 1998, 1997, 1996],
    '教育经费(万元)': [81737340, 18896320, 14954384, 14151375, 13169806, 12490355, 11375081, 10545862, 10049114, 9674438, 9101672, 8926920, 7038342, 6838342, 5143635, 4637457, 3806168, 2855270, 2288723, 2331533, 2047443, 1859411, 1597679, 1354171, 1014584, 852509, 732270, 605601, 550750]
}

df = pd.DataFrame(data)
df.set_index('年份', inplace=True)

# 数据可视化
plt.figure(figsize=(12, 6))
plt.plot(df.index, df['教育经费(万元)'], marker='o')
plt.title('1996-2024年教育经费变化')
plt.xlabel('年份')
plt.ylabel('教育经费(万元)')
plt.grid(True)
plt.show()

# 趋势分析
rolling_mean = df['教育经费(万元)'].rolling(window=5).mean()
plt.figure(figsize=(12, 6))
plt.plot(df.index, df['教育经费(万元)'], label='原始数据')
plt.plot(df.index, rolling_mean, color='red', label='滚动平均')
plt.title('教育经费趋势分析')
plt.xlabel('年份')
plt.ylabel('教育经费(万元)')
plt.legend()
plt.grid(True)
plt.show()

# 季节性分解
# 由于数据是年度数据，我们假设一个较长的周期（例如10年），但实际应用中需要根据具体情况进行调整
result = seasonal_decompose(df['教育经费(万元)'], model='additive', period=10)
result.plot()
plt.title('教育经费的季节性分解')
plt.show()

# 自相关图和偏自相关图
plot_acf(df['教育经费(万元)'], lags=20)
plt.title('自相关图')
plt.show()

plot_pacf(df['教育经费(万元)'], lags=13)
plt.title('偏自相关图')
plt.show()

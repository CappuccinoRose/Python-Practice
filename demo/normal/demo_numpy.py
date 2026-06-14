import numpy as np
from scipy import optimize, interpolate, stats

# 1. 优化: 找到函数的最小值
def objective(x):
    return x**2 + 10*np.sin(x)

result = optimize.minimize_scalar(objective)
print("1. 优化结果:")
print(f"   函数 f(x) = x^2 + 10*sin(x) 的最小值点: x = {result.x:.4f}")
print(f"   最小值: f(x) = {result.fun:.4f}")
print()

# 2. 插值: 基于已知数据点进行插值
x = np.array([0, 1, 2, 3, 4, 5])
y = np.array([0, 2, 4, 6, 4, 2])

interpolator = interpolate.interp1d(x, y, kind='quadratic')

x_new = 3.5
y_new = interpolator(x_new)

print("2. 插值结果:")
print(f"   在 x = {x_new} 处的插值结果: y = {y_new:.4f}")
print()

# 3. 统计: 进行简单的统计分析
data = np.array([2, 4, 5, 4, 6, 7, 5, 8, 6, 5])

mean = np.mean(data)
median = np.median(data)
mode_result = stats.mode(data, keepdims=True)
std_dev = np.std(data)

print("3. 统计分析结果:")
print(f"   数据: {data}")
print(f"   均值: {mean:.2f}")
print(f"   中位数: {median:.2f}")
print(f"   众数: {mode_result.mode} (出现 {mode_result.count} 次)")
print(f"   标准差: {std_dev:.2f}")
print()

# 4. 简单的假设检验
sample1 = np.random.normal(0, 1, 100)  # 均值为0，标准差为1的正态分布
sample2 = np.random.normal(0.5, 1, 100)  # 均值为0.5，标准差为1的正态分布

t_statistic, p_value = stats.ttest_ind(sample1, sample2)

print("4. 假设检验结果:")
print(f"   两样本t检验 p值: {p_value:.4f}")
print(f"   结论: {'样本均值有显著差异' if p_value < 0.05 else '样本均值无显著差异'}")
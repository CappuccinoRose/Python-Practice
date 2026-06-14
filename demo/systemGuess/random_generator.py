# 导入NumPy库，并使用别名np，这是业界的标准做法
import numpy as np

def generate_custom_distribution(num_samples=500):
    outputs = [50, 60, 70, 85, 100]
    probabilities = [0.1, 0.3, 0.2, 0.1, 0.3]
    samples = np.random.choice(outputs, size=num_samples, p=probabilities)

    return samples


# --- 主程序入口 ---
if __name__ == "__main__":
    num_to_generate = 500
    print(f"正在使用NumPy生成 {num_to_generate} 个符合指定分布的随机数...")
    random_data = generate_custom_distribution(num_to_generate)

    # 打印前20个生成的随机数，用于快速验证
    print("\n--- 生成的随机样本（前20个）---")
    print(random_data[:20])

    # --- (可选) 验证分布是否正确 ---
    # 我们可以统计每个值出现的次数，看看频率是否接近概率
    print("\n--- 频率验证 ---")
    # np.unique返回数组中唯一的值和它们出现的次数
    unique_values, counts = np.unique(random_data, return_counts=True)

    print("产量(吨)  出现次数  实际频率")
    for value, count in zip(unique_values, counts):
        frequency = count / num_to_generate
        print(f"{value:<8} {count:<8} {frequency:.2%}")


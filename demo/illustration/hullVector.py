import numpy as np
import matplotlib.pyplot as plt
from scipy.spatial import ConvexHull, distance
import matplotlib as mpl

# 设置中文字体
mpl.rcParams['font.family'] = 'Microsoft YaHei'
mpl.rcParams['axes.unicode_minus'] = False  # 解决负号显示问题

def plot_step(points, initial_hull_points, current_shell_vectors, title, ax):
    """辅助函数，用于绘制算法的每一步"""
    ax.clear()
    # 绘制所有普通点
    ax.scatter(points[:, 0], points[:, 1], c='lightblue', s=50, label='训练集 X')

    # 绘制初始壳向量
    if len(initial_hull_points) > 0:
        ax.scatter(initial_hull_points[:, 0], initial_hull_points[:, 1], c='red', s=80, edgecolor='k',
                   label='初始壳向量 V₀', zorder=5)

    # 绘制当前（最终）壳向量
    if len(current_shell_vectors) > 0:
        ax.scatter(current_shell_vectors[:, 0], current_shell_vectors[:, 1], c='lime', s=100, edgecolor='k', marker='*',
                   label='最终壳向量 V', zorder=6)
        # 绘制最终壳向量构成的凸包
        hull = ConvexHull(current_shell_vectors)
        for simplex in hull.simplices:
            ax.plot(current_shell_vectors[simplex, 0], current_shell_vectors[simplex, 1], 'g--', lw=2)

    ax.set_title(title)
    ax.set_xlabel("X轴")
    ax.set_ylabel("Y轴")
    ax.legend()
    ax.grid(True, linestyle='--', alpha=0.6)
    ax.set_aspect('equal', adjustable='box')


def find_shell_vectors(X):
    """
    根据您提供的算法步骤寻找壳向量
    """
    # --- 步骤 1: 初始化 V₀ ---
    # V₀ 是包含给定训练集 X 在内的最小包围球面上的点集
    # 这里我们简化处理，直接使用整个数据集的凸包顶点作为初始 V₀
    # 因为凸包顶点必然在最小包围球面上或接近球面
    if len(X) < 3:
        return X  # 如果点数太少，直接返回

    initial_hull = ConvexHull(X)
    V = X[initial_hull.vertices]
    V_initial = V.copy()  # 保存一份初始状态用于绘图

    # --- 步骤 2: 对训练集 X 按照到超球中心的距离进行降序排列 ---
    # "超球中心"在这里我们简化为数据集的中心点（质心）
    center = np.mean(X, axis=0)
    distances = distance.cdist([center], X)[0]
    sorted_indices = np.argsort(distances)[::-1]  # 降序排列的索引

    # X_sorted 是排序后的点集
    X_sorted = X[sorted_indices]

    # --- 步骤 3: 外层 while 循环 ---
    # 这一步在原始描述中有些模糊，一个合理的解释是：
    # 遍历所有点，检查它们是否能被当前V的凸包“解释”
    # 如果不能，就加入V。但为了保持V是“最小”的，我们会在下一步移除冗余点。
    # 一个更直接的实现是：我们直接进入步骤4，对初始V进行精简。
    # 这里的实现将聚焦于步骤4，因为它更能体现“寻找最小壳向量集”的核心思想。

    # --- 步骤 4: 内层 while 循环 (核心精简步骤) ---
    # 不断尝试从V中移除点，直到V中的每个点都是必需的
    changed = True
    while changed and len(V) > 2:  # 至少需要3个点才能构成凸包
        changed = False
        # 遍历V中的每个点x，尝试移除它
        for i in range(len(V)):
            x_to_remove = V[i]
            V_candidate = np.delete(V, i, axis=0)  # 候选集，即 V - x

            # F(x, V) 的判断逻辑：点x是否在V的凸包上？
            # 一个等价的判断是：移除x后，剩余点V_candidate的凸包是否仍然包含x？
            # 如果包含，说明x是冗余的，可以被移除。
            if len(V_candidate) >= 3:
                try:
                    hull_candidate = ConvexHull(V_candidate)
                    # 检查点 x_to_remove 是否在新凸包内部或边上
                    # 使用 hull_candidate.equations 来判断
                    # 对于点p，如果所有 ax + by + c <= 0，则p在凸包内或边上
                    is_inside = np.all(
                        np.dot(hull_candidate.equations[:, :-1], x_to_remove.T) + hull_candidate.equations[:,
                                                                                  -1] <= 1e-9)

                    if is_inside:
                        V = V_candidate  # 移除成功，更新V
                        changed = True
                        break  # 重新开始遍历新的V
                except Exception as e:
                    # 如果候选点无法构成凸包（如共线），则跳过
                    continue

    return V_initial, V


# --- 主程序 ---
if __name__ == "__main__":
    # 1. 生成示例数据
    # 为了让效果更明显，我们生成一个带有一些内部点的“甜甜圈”形数据
    np.random.seed(42)
    theta = np.linspace(0, 2 * np.pi, 50)
    r = 5
    x_outer = r * np.cos(theta) + np.random.randn(50) * 0.3
    y_outer = r * np.sin(theta) + np.random.randn(50) * 0.3

    # 添加一些内部点
    x_inner = np.random.randn(20) * 2
    y_inner = np.random.randn(20) * 2

    X = np.vstack([np.column_stack([x_outer, y_outer]), np.column_stack([x_inner, y_inner])])

    # 2. 运行算法
    V_initial, V_final = find_shell_vectors(X)

    # 3. 可视化结果
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 7))

    # 绘制初始状态
    plot_step(X, V_initial, np.array([]), "步骤1: 初始化 - 找到初始壳向量 V0", ax1)

    # 绘制最终结果
    plot_step(X, V_initial, V_final, "步骤4: 精简后 - 得到最终壳向量 V", ax2)

    plt.suptitle("壳向量算法可视化", fontsize=16)
    plt.tight_layout(rect=[0, 0, 1, 0.96])
    plt.show()


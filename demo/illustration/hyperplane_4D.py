import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D

def plot_hyperplane(ax, w, b, color='lightblue', alpha=0.5):
    """
    绘制四维空间中的超平面。
    参数:
    ax -- 3D坐标轴对象
    w -- 超平面的法向量，长度为4
    b -- 超平面的偏置项
    color -- 平面的颜色
    alpha -- 平面的透明度
    """
    # 创建一个网格
    xx, yy = np.meshgrid(range(-5, 6), range(-5, 6))
    # 计算z和t的值，使得点满足超平面方程 w[0]*x + w[1]*y + w[2]*z + w[3]*t + b = 0
    # 这里我们固定t为0，来绘制三维空间中的截面
    zz = (-w[0]*xx - w[1]*yy - b) / w[2]
    # 绘制平面
    ax.plot_surface(xx, yy, zz, color=color, alpha=alpha)

def main():
    fig = plt.figure(figsize=(10, 8))
    ax = fig.add_subplot(111, projection='3d')

    # 设置坐标轴标签
    ax.set_xlabel('X')
    ax.set_ylabel('Y')
    ax.set_zlabel('Z')

    # 绘制坐标轴
    ax.quiver(0, 0, 0, 1, 0, 0, length=1, color='r')
    ax.quiver(0, 0, 0, 0, 1, 0, length=1, color='g')
    ax.quiver(0, 0, 0, 0, 0, 1, length=1, color='b')

    # 绘制超平面，例如 w=[1, 1, 1, 0], b=0 的超平面
    plot_hyperplane(ax, w=[1, 1, 1, 0], b=0)

    # 设置视角
    ax.view_init(elev=20, azim=120)

    plt.show()

if __name__ == '__main__':
    main()

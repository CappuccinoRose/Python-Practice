import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D


def draw_plane(ax, points, color, alpha=0.2):
    """绘制通过三个点定义的平面"""
    if len(points) != 3:
        raise ValueError("需要恰好三个点来定义一个平面")

    xs, ys, zs = zip(*points)
    triangles = [[0, 1, 2]]  # 定义三角形的顶点索引
    ax.plot_trisurf(xs, ys, zs, triangles=triangles, color=color, alpha=alpha)


def main():
    fig = plt.figure(figsize=(10, 8))
    ax = fig.add_subplot(111, projection='3d')

    # 设置坐标轴标签
    ax.set_xlabel('X')
    ax.set_ylabel('Y')
    ax.set_zlabel('Z')

    # 绘制坐标轴
    ax.quiver(0, 0, 0, 1, 0, 0, color='r', arrow_length_ratio=0.1)
    ax.quiver(0, 0, 0, 0, 1, 0, color='g', arrow_length_ratio=0.1)
    ax.quiver(0, 0, 0, 0, 0, 1, color='b', arrow_length_ratio=0.1)

    # 绘制代表性的三维子平面
    xy_plane_points = [(0, 0, 0), (1, 0, 0), (0, 1, 0)]
    xz_plane_points = [(0, 0, 0), (1, 0, 0), (0, 0, 1)]
    yz_plane_points = [(0, 0, 0), (0, 1, 0), (0, 0, 1)]

    draw_plane(ax, xy_plane_points, 'red', alpha=0.2)
    draw_plane(ax, xz_plane_points, 'green', alpha=0.2)
    draw_plane(ax, yz_plane_points, 'blue', alpha=0.2)

    # 设置视角
    ax.view_init(elev=20, azim=120)

    plt.show()


if __name__ == '__main__':
    main()

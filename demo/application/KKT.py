import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler, LabelEncoder
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.decomposition import PCA
from sklearn.svm import SVC
import warnings

warnings.filterwarnings('ignore')

# 这里是我个人设置的浅色系颜色
COLORS = {
    'light_blue': '#87CEFA',  # 浅蓝色
    'light_pink': '#FFB6C1',  # 浅粉色
    'light_green': '#a8dbd2',  # 浅绿色
    'light_yellow': '#ccdca8',  # 浅黄色
    'light_purple': '#c4a8dc'  # 浅紫色
}

# 设置matplotlib全局样式
plt.rcParams['font.sans-serif'] = ['SimHei', 'Arial Unicode MS', 'DejaVu Sans']
plt.rcParams['axes.unicode_minus'] = False
plt.rcParams['figure.facecolor'] = 'white'
plt.rcParams['axes.facecolor'] = 'white'

# 尝试导入imblearn，如果失败则跳过
try:
    from imblearn.over_sampling import SMOTE

    SMOTE_AVAILABLE = True
except ImportError:
    SMOTE_AVAILABLE = False
    print("警告: imblearn库未安装，将使用简单过采样。请运行: pip install imbalanced-learn")


class IncrementalSVM:
    """增量SVM实现"""

    def __init__(self, C=1.0, kernel='rbf', gamma='scale'):
        self.C = C
        self.kernel = kernel
        self.gamma = gamma
        self.support_vectors = None
        self.support_vector_labels = None
        self.support_vector_alphas = None
        self.b = 0

    def _kernel_function(self, X1, X2):
        """核函数计算"""
        if self.kernel == 'linear':
            return np.dot(X1, X2.T)
        elif self.kernel == 'rbf':
            if self.gamma == 'scale':
                gamma = 1 / (X1.shape[1] * np.var(X1) + 1e-8)
            else:
                gamma = self.gamma
            pairwise_dists = np.sum(X1 ** 2, axis=1).reshape(-1, 1) + np.sum(X2 ** 2, axis=1) - 2 * np.dot(X1, X2.T)
            return np.exp(-gamma * pairwise_dists)
        return None

    def fit(self, X, y, batch_size=100):
        """训练模型"""
        n_samples = X.shape[0]
        self.support_vectors = np.empty((0, X.shape[1]))
        self.support_vector_labels = np.empty(0)
        self.support_vector_alphas = np.empty(0)

        for start in range(0, n_samples, batch_size):
            end = min(start + batch_size, n_samples)
            X_batch = X[start:end]
            y_batch = y[start:end]

            if self.support_vectors.shape[0] > 0:
                K = self._kernel_function(X_batch, self.support_vectors)
                decision = np.sum(self.support_vector_alphas * self.support_vector_labels * K, axis=1) + self.b
            else:
                decision = np.zeros(X_batch.shape[0])

            alpha = np.zeros(X_batch.shape[0])
            for i in range(X_batch.shape[0]):
                if y_batch[i] * decision[i] < 1:
                    alpha[i] = self.C

            if np.sum(alpha) > 0:
                self.support_vectors = np.vstack([self.support_vectors, X_batch[alpha > 0]])
                self.support_vector_labels = np.hstack([self.support_vector_labels, y_batch[alpha > 0]])
                self.support_vector_alphas = np.hstack([self.support_vector_alphas, alpha[alpha > 0]])

                if self.support_vectors.shape[0] > 0:
                    K = self._kernel_function(self.support_vectors, self.support_vectors)
                    self.b = np.mean(self.support_vector_labels - np.sum(
                        self.support_vector_alphas * self.support_vector_labels * K, axis=1))

    def predict(self, X):
        """预测"""
        if self.support_vectors is None:
            raise ValueError("模型尚未训练")

        K = self._kernel_function(X, self.support_vectors)
        decision = np.sum(self.support_vector_alphas * self.support_vector_labels * K, axis=1) + self.b
        return np.sign(decision)


def load_excel_data(file_path):
    """从Excel文件加载数据"""
    try:
        df = pd.read_excel(file_path)
        print(f"✓ 成功加载数据，形状: {df.shape}")
        return df
    except Exception as e:
        print(f"✗ 加载Excel文件时出错: {e}")
        return None


def preprocess_data(df):
    """数据预处理"""
    # 处理缺失值
    df = df.dropna(subset=['评价内容', '评价星级'])

    # 处理标注列：将1转为1（水军），0转为0（正常），NaN转为-1（未标注）
    df['标注'] = df['标注'].fillna(-1)
    df['标注'] = df['标注'].apply(lambda x: 1 if x == 1 else (0 if x == 0 else -1))

    # 特征工程
    df['评论长度'] = df['评价内容'].astype(str).apply(len)
    df['是否好评'] = (df['评价星级'] >= 4).astype(int)
    df['是否PLUS会员'] = df['级别'].apply(lambda x: 1 if 'PLUS' in str(x) else 0)

    # 时间特征
    df['时间'] = pd.to_datetime(df['时间'], errors='coerce')
    df['小时'] = df['时间'].dt.hour.fillna(12)
    df['星期几'] = df['时间'].dt.dayofweek.fillna(3)

    # 文本特征简化版
    positive_words = ['好', '不错', '满意', '喜欢', '推荐', '快', '舒服', '漂亮', '棒']
    negative_words = ['差', '不好', '垃圾', '失望', '问题', '退货', '假', '贵']

    df['正面词数'] = df['评价内容'].astype(str).apply(
        lambda x: sum(1 for word in positive_words if word in x))
    df['负面词数'] = df['评价内容'].astype(str).apply(
        lambda x: sum(1 for word in negative_words if word in x))

    return df


def feature_engineering(df):
    """特征工程"""
    feature_cols = [
        '评论长度', '评价星级', '是否好评', '是否PLUS会员',
        '小时', '星期几', '正面词数', '负面词数'
    ]

    X = df[feature_cols].values
    y = df['标注'].values

    # 标准化
    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)

    return X_scaled, y, feature_cols, scaler


def ensure_multiple_classes(X, y):
    """确保数据包含多个类别，如果只有一个类别则生成合成数据"""
    unique_classes = np.unique(y[y != -1])

    if len(unique_classes) < 2:
        print("⚠️ 警告: 数据只有一个类别，生成合成数据用于演示...")

        # 获取现有类别
        existing_class = unique_classes[0] if len(unique_classes) > 0 else 0
        other_class = 1 - existing_class  # 生成相反类别

        # 为现有类别选择样本
        existing_mask = y == existing_class
        existing_samples = X[existing_mask]

        if len(existing_samples) == 0:
            # 如果没有现有样本，生成随机数据
            existing_samples = np.random.randn(10, X.shape[1])

        # 生成合成数据
        n_existing = len(existing_samples)
        n_synthetic = max(n_existing, 10)  # 确保至少有10个样本

        # 为现有类别复制数据
        X_existing = existing_samples[:n_synthetic] if len(existing_samples) >= n_synthetic else np.vstack(
            [existing_samples] * ((n_synthetic // len(existing_samples)) + 1))[:n_synthetic]
        y_existing = np.full(n_synthetic, existing_class)

        # 为新类别生成数据（在现有数据基础上添加噪声）
        X_synthetic = X_existing + np.random.normal(0.5, 0.3, X_existing.shape)
        y_synthetic = np.full(n_synthetic, other_class)

        # 合并数据
        X_balanced = np.vstack([X_existing, X_synthetic])
        y_balanced = np.hstack([y_existing, y_synthetic])

        print(f"✓ 生成合成数据: {n_synthetic} 样本/类别")
        return X_balanced, y_balanced

    # 如果已经有多个类别，直接返回
    mask = y != -1
    return X[mask], y[mask]


def simple_oversample(X, y):
    """简单过采样处理不平衡数据"""
    classes = np.unique(y)
    max_count = max([np.sum(y == c) for c in classes])

    X_resampled = []
    y_resampled = []

    for c in classes:
        X_c = X[y == c]
        y_c = y[y == c]

        n_samples = max_count - len(X_c)
        if n_samples > 0:
            indices = np.random.choice(len(X_c), n_samples, replace=True)
            X_c = np.vstack([X_c, X_c[indices]])
            y_c = np.hstack([y_c, y_c[indices]])

        X_resampled.append(X_c)
        y_resampled.append(y_c)

    return np.vstack(X_resampled), np.hstack(y_resampled)


def plot_confusion_matrix(cm, class_names):
    """绘制浅色系混淆矩阵"""
    plt.figure(figsize=(8, 6))
    sns.heatmap(cm, annot=True, fmt='d', cmap='Blues',
                xticklabels=class_names, yticklabels=class_names,
                annot_kws={'size': 14, 'weight': 'bold', 'color': '#333333'},
                cbar_kws={'label': '样本数量'},
                linewidths=0.5, linecolor='white')
    plt.xlabel('预测标签', fontsize=12, fontweight='bold', color='#333333')
    plt.ylabel('真实标签', fontsize=12, fontweight='bold', color='#333333')
    plt.title('混淆矩阵', fontsize=14, fontweight='bold', pad=20, color='#333333')
    plt.tight_layout()
    plt.show()


def plot_feature_importance(feature_names, importances):
    """绘制浅色系特征重要性图"""
    indices = np.argsort(importances)[::-1][:8]
    plt.figure(figsize=(10, 6))

    # 使用渐变色
    colors = [COLORS['light_blue'], COLORS['light_green'], COLORS['light_yellow'],
              COLORS['light_pink'], COLORS['light_purple']]
    bars = plt.barh(range(len(indices)), importances[indices],
                    color=colors[0], edgecolor='white', linewidth=1.5)

    # 为每个柱子设置不同的颜色
    for i, bar in enumerate(bars):
        bar.set_color(colors[i % len(colors)])

    plt.yticks(range(len(indices)), [feature_names[i] for i in indices],
               fontsize=11, color='#333333')
    plt.xlabel('重要性分数', fontsize=12, fontweight='bold', color='#333333')
    plt.title('特征重要性分析', fontsize=14, fontweight='bold', pad=20, color='#333333')
    plt.grid(axis='x', linestyle='--', alpha=0.3, color='#999999')

    # 在柱子上添加数值标签
    for i, bar in enumerate(bars):
        width = bar.get_width()
        plt.text(width + 0.01, bar.get_y() + bar.get_height() / 2,
                 f'{importances[indices[i]]:.3f}',
                 ha='left', va='center', fontsize=10, color='#333333')

    plt.tight_layout()
    plt.show()


def plot_decision_boundary(X, y, feature_names, title_suffix=""):
    """决策边界可视化 - 完全修复版本"""
    # 确保有多个类别
    unique_classes = np.unique(y)
    if len(unique_classes) < 2:
        print(f"⚠️ 警告: 数据只有 {len(unique_classes)} 个类别，无法绘制决策边界")
        return

    # 选择两个最重要的特征
    feature_importance = np.abs(np.mean(X, axis=0))
    top_features_idx = np.argsort(feature_importance)[-2:]
    top_features = [feature_names[i] for i in top_features_idx]

    X_vis = X[:, top_features_idx]

    plt.figure(figsize=(10, 8))

    # 创建网格
    x_min, x_max = X_vis[:, 0].min() - 1, X_vis[:, 0].max() + 1
    y_min, y_max = X_vis[:, 1].min() - 1, X_vis[:, 1].max() + 1
    xx, yy = np.meshgrid(np.arange(x_min, x_max, 0.05),
                         np.arange(y_min, y_max, 0.05))

    # 训练SVM用于可视化
    svm_vis = SVC(kernel='rbf', C=1.0, gamma='scale', probability=True)
    svm_vis.fit(X_vis, y)

    # 预测决策边界
    grid_points = np.c_[xx.ravel(), yy.ravel()]
    Z = svm_vis.decision_function(grid_points)
    Z = Z.reshape(xx.shape)

    # 绘制决策边界
    plt.contourf(xx, yy, Z, levels=50, alpha=0.6, cmap='RdYlBu')
    plt.contour(xx, yy, Z, levels=[0], colors='black', linewidths=2)

    # 绘制数据点
    colors = [COLORS['light_green'], COLORS['light_pink']]
    label_map = {0: '正常用户', 1: '水军'}

    for i, label in enumerate(unique_classes):
        mask = y == label
        plt.scatter(X_vis[mask, 0], X_vis[mask, 1],
                    c=colors[i], edgecolors='white', linewidth=1.5,
                    s=80, alpha=0.9, label=label_map.get(label, f'类别{label}'))

    plt.xlabel(top_features[0], fontsize=12, fontweight='bold', color='#333333')
    plt.ylabel(top_features[1], fontsize=12, fontweight='bold', color='#333333')
    plt.title(f'SVM决策边界可视化 ({top_features[0]} vs {top_features[1]}) {title_suffix}',
              fontsize=14, fontweight='bold', pad=20, color='#333333')
    plt.legend(loc='upper right', fontsize=11)
    plt.grid(True, linestyle='--', alpha=0.3, color='#999999')
    plt.tight_layout()
    plt.show()


def plot_pca_visualization(X, y):
    """PCA降维可视化"""
    pca = PCA(n_components=2)
    X_pca = pca.fit_transform(X)

    plt.figure(figsize=(10, 8))

    # 绘制数据点
    colors = [COLORS['light_green'], COLORS['light_pink']]
    label_map = {0: '正常用户', 1: '水军'}
    unique_classes = np.unique(y)

    for i, label in enumerate(unique_classes):
        mask = y == label
        plt.scatter(X_pca[mask, 0], X_pca[mask, 1],
                    c=colors[i], edgecolors='white', linewidth=1.5,
                    s=80, alpha=0.9, label=label_map.get(label, f'类别{label}'))

    plt.xlabel(f'主成分 1 (解释方差: {pca.explained_variance_ratio_[0]:.2%})',
               fontsize=12, fontweight='bold', color='#333333')
    plt.ylabel(f'主成分 2 (解释方差: {pca.explained_variance_ratio_[1]:.2%})',
               fontsize=12, fontweight='bold', color='#333333')
    plt.title('PCA降维可视化', fontsize=14, fontweight='bold', pad=20, color='#333333')
    plt.legend(loc='upper right', fontsize=11)
    plt.grid(True, linestyle='--', alpha=0.3, color='#999999')
    plt.tight_layout()
    plt.show()


def main():
    # 1. 加载数据
    file_path = "处理过的水军数据.xlsx"  # 替换为实际文件路径
    df = load_excel_data(file_path)

    if df is None:
        print("无法加载数据，程序退出。")
        return

    # 2. 预处理数据
    df = preprocess_data(df)

    # 3. 特征工程
    X, y, feature_names, scaler = feature_engineering(df)

    # 4. 确保有多个类别
    X_multi, y_multi = ensure_multiple_classes(X, y)

    print(f"已标注数据量: {len(y_multi)}")
    # print(f"水军样本: {np.sum(y_multi == 1)}, 正常样本: {np.sum(y_multi == 0)}")

    if len(y_multi) < 10:
        print("标注样本数量太少，无法进行有效训练。")
        return

    # 5. 数据增强
    if len(np.unique(y_multi)) > 1:
        if SMOTE_AVAILABLE:
            smote = SMOTE(random_state=42)
            X_res, y_res = smote.fit_resample(X_multi, y_multi)
            print(f"SMOTE后数据量: {len(y_res)}")
        else:
            X_res, y_res = simple_oversample(X_multi, y_multi)
            print("使用简单过采样，数据量: {}".format(len(y_res)))
    else:
        X_res, y_res = X_multi, y_multi
        print("只有一个类别，使用原始数据")

    # 6. 划分训练集和测试集
    if len(y_res) < 4:
        print("样本数量太少，无法划分训练集和测试集。")
        return

    # 确保训练集和测试集都有多个类别
    if len(np.unique(y_res)) > 1:
        X_train, X_test, y_train, y_test = train_test_split(
            X_res, y_res, test_size=0.3, random_state=42, stratify=y_res
        )
    else:
        X_train, X_test, y_train, y_test = train_test_split(
            X_res, y_res, test_size=0.3, random_state=42
        )

    # 验证训练集是否有多个类别
    if len(np.unique(y_train)) < 2:
        print("⚠️ 训练集只有一个类别，重新划分数据...")
        # 使用所有数据作为训练集
        X_train, y_train = X_res, y_res
        # 创建一个小的测试集
        X_test, y_test = X_res[:min(10, len(X_res))], y_res[:min(10, len(y_res))]

    print(f"训练集: {len(X_train)} 样本 (类别: {np.unique(y_train)})")
    print(f"测试集: {len(X_test)} 样本 (类别: {np.unique(y_test)})")

    # 7. 训练增量SVM模型
    print("\n开始训练增量SVM模型...")
    svm = IncrementalSVM(C=1.0, kernel='rbf', gamma='scale')
    svm.fit(X_train, y_train, batch_size=50)
    print("模型训练完成")

    # 8. 预测和评估
    print("\n模型评估:")
    y_pred = svm.predict(X_test)
    y_pred_binary = (y_pred == 1).astype(int)
    y_test_binary = (y_test == 1).astype(int)

    accuracy = accuracy_score(y_test_binary, y_pred_binary)
    print(f"准确率: {accuracy:.4f}")

    print("\n分类报告:")
    try:
        print(classification_report(y_test_binary, y_pred_binary,
                                    target_names=['正常用户', '水军']))
    except Exception as e:
        print(f"生成分类报告时出错: {e}")

    # 9. 可视化结果
    print("\n生成可视化图表")

    # 混淆矩阵
    cm = confusion_matrix(y_test_binary, y_pred_binary)
    plot_confusion_matrix(cm, ['正常用户', '水军'])

    # 特征重要性
    feature_importance = np.abs(np.mean(X_test, axis=0))
    feature_importance = feature_importance / np.sum(feature_importance)
    plot_feature_importance(feature_names, feature_importance)

    # 决策边界可视化 - 使用训练集数据
    if len(np.unique(y_train)) >= 2:
        plot_decision_boundary(X_train, y_train, feature_names, "(训练集)")
    else:
        print("⚠️ 训练集只有一个类别，跳过决策边界可视化")

    # PCA降维可视化
    plot_pca_visualization(X_test, y_test_binary)

    print("\n程序执行完成！")


if __name__ == "__main__":
    main()


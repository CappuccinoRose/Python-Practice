import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.preprocessing import StandardScaler, MinMaxScaler
from scipy import stats
import warnings

warnings.filterwarnings('ignore')

# 设置中文字体和样式
plt.rcParams['font.sans-serif'] = ['SimHei', 'Arial Unicode MS']
plt.rcParams['axes.unicode_minus'] = False

# 定义专业配色方案 - 扩展颜色列表
ACADEMIC_COLORS = {
    'primary': '#2E86AB',  # 深蓝色 - 主色调
    'secondary': '#A23B72',  # 紫红色 - 辅助色
    'accent': '#F18F01',  # 橙色 - 强调色
    'success': '#C73E1D',  # 红色 - 成功/重要
    'info': '#6C757D',  # 灰色 - 信息
    'light': '#F8F9FA',  # 浅色 - 背景
    'pastel': [
        '#FFE5E5', '#E5F3FF', '#F0E5FF', '#E5FFE5', '#FFF5E5',  # 柔和色系
        '#FFE5F1', '#E5FFF5', '#F5E5FF', '#E5FFF0', '#FFF0E5',
        '#FFE5E8', '#E8F5FF', '#F5E5F8', '#E8FFE5', '#FFF8E5'
    ]
}


# 1. 数据加载和初步探索
def load_and_explore_data():
    """加载高考成绩数据并进行初步探索"""
    try:
        # 从URL加载数据
        df = pd.read_csv('高考成绩_100学生.csv')
    except:
        print('文件不存在')

    print("=" * 60)
    print("高考成绩数据分析报告")
    print("=" * 60)
    print(f"数据集形状: {df.shape}")
    print(f"学生数量: {len(df)}")
    print(f"科目数量: {len(df.columns) - 1}")
    print("\n数据集信息:")
    print(df.info())
    print("\n前5行数据:")
    print(df.head())

    return df


# 2. 数据预处理
def data_preprocessing(df):
    """数据预处理：处理缺失值、异常值等"""
    print("\n" + "=" * 60)
    print("数据预处理")
    print("=" * 60)

    # 检查缺失值
    missing_values = df.isnull().sum()
    print("缺失值统计:")
    print(missing_values)

    # 检查异常值（使用IQR方法）
    subjects = ['语文', '数学', '英语', '物理', '化学', '生物']
    print("\n异常值检测:")

    outlier_info = {}
    for subject in subjects:
        Q1 = df[subject].quantile(0.25)
        Q3 = df[subject].quantile(0.75)
        IQR = Q3 - Q1
        lower_bound = Q1 - 1.5 * IQR
        upper_bound = Q3 + 1.5 * IQR

        outliers = df[(df[subject] < lower_bound) | (df[subject] > upper_bound)]
        outlier_count = len(outliers)
        outlier_info[subject] = outlier_count

        print(f"{subject}: {outlier_count} 个异常值 (范围: {lower_bound:.1f} - {upper_bound:.1f})")

        if outlier_count > 0:
            print(f"  异常值学生ID: {outliers['学生ID'].tolist()}")

    # 计算总分和平均分
    df['总分'] = df[subjects].sum(axis=1)
    df['平均分'] = df[subjects].mean(axis=1)

    # 添加排名
    df['总分排名'] = df['总分'].rank(ascending=False, method='min').astype(int)
    df['平均分排名'] = df['平均分'].rank(ascending=False, method='min').astype(int)

    print(f"\n预处理完成！新增字段: 总分, 平均分, 总分排名, 平均分排名")

    return df, outlier_info


# 3. 数据规范化
def data_normalization(df):
    """数据规范化：标准化和归一化"""
    print("\n" + "=" * 60)
    print("数据规范化")
    print("=" * 60)

    subjects = ['语文', '数学', '英语', '物理', '化学', '生物']

    # 3.1 Z-score标准化
    scaler_standard = StandardScaler()
    df_standard = df.copy()
    df_standard[subjects] = scaler_standard.fit_transform(df[subjects])

    print("Z-score标准化完成")
    print("标准化后的统计信息:")
    print(df_standard[subjects].describe().round(3))

    # 3.2 Min-Max归一化
    scaler_minmax = MinMaxScaler()
    df_minmax = df.copy()
    df_minmax[subjects] = scaler_minmax.fit_transform(df[subjects])

    print("\nMin-Max归一化完成")
    print("归一化后的统计信息:")
    print(df_minmax[subjects].describe().round(3))

    return df_standard, df_minmax, scaler_standard, scaler_minmax


# 4. 基础统计分析
def basic_statistical_analysis(df):
    """基础统计分析"""
    print("\n" + "=" * 60)
    print("基础统计分析")
    print("=" * 60)

    subjects = ['语文', '数学', '英语', '物理', '化学', '生物']

    # 各科目基本统计
    print("各科目基本统计:")
    stats_df = df[subjects].describe().T
    stats_df['变异系数'] = stats_df['std'] / stats_df['mean']
    print(stats_df.round(2))

    # 成绩分布特征
    print(f"\n成绩分布特征:")
    for subject in subjects:
        skewness = df[subject].skew()
        kurtosis = df[subject].kurtosis()
        print(f"{subject}: 偏度={skewness:.3f}, 峰度={kurtosis:.3f}")

    # 科目间相关性
    correlation_matrix = df[subjects].corr()
    print(f"\n科目间相关系数矩阵:")
    print(correlation_matrix.round(3))

    return stats_df, correlation_matrix


# 5. 数据可视化 - 基础图表
def create_basic_visualizations(df, outlier_info):
    """创建基础数据可视化图表"""
    print("\n生成基础可视化图表...")

    subjects = ['语文', '数学', '英语', '物理', '化学', '生物']

    # 确保有足够的颜色
    colors = ACADEMIC_COLORS['pastel'][:len(subjects)]
    if len(colors) < len(subjects):
        # 如果颜色不够，生成更多颜色
        import matplotlib.colors as mcolors
        additional_colors = plt.cm.Set3(np.linspace(0, 1, len(subjects) - len(colors)))
        colors.extend([mcolors.rgb2hex(color) for color in additional_colors])

    # 创建大画布
    fig = plt.figure(figsize=(20, 16))
    fig.patch.set_facecolor('#F8F9FA')
    fig.suptitle('高考成绩数据分析 - 基础可视化', fontsize=20, fontweight='bold', color='#2C3E50')

    # 5.1 各科目成绩分布箱线图
    ax1 = plt.subplot(3, 3, 1)
    box_data = [df[subject] for subject in subjects]
    bp = ax1.boxplot(box_data, patch_artist=True, labels=subjects)

    # 设置箱线图颜色
    for patch, color in zip(bp['boxes'], colors):
        patch.set_facecolor(color)
        patch.set_alpha(0.8)

    ax1.set_title('各科目成绩分布', fontsize=14, fontweight='bold', color='#2C3E50')
    ax1.set_ylabel('成绩', color='#2C3E50')
    ax1.tick_params(colors='#2C3E50')
    ax1.grid(True, alpha=0.3)

    # 5.2 总分分布直方图
    ax2 = plt.subplot(3, 3, 2)
    ax2.hist(df['总分'], bins=20, color=ACADEMIC_COLORS['primary'], alpha=0.7,
             edgecolor='white', linewidth=1)
    ax2.set_title('总分分布', fontsize=14, fontweight='bold', color='#2C3E50')
    ax2.set_xlabel('总分', color='#2C3E50')
    ax2.set_ylabel('学生人数', color='#2C3E50')
    ax2.tick_params(colors='#2C3E50')
    ax2.grid(True, alpha=0.3)

    # 添加平均线
    mean_total = df['总分'].mean()
    ax2.axvline(mean_total, color=ACADEMIC_COLORS['accent'], linestyle='--',
                linewidth=2, label=f'平均分: {mean_total:.1f}')
    ax2.legend()

    # 5.3 各科目平均分雷达图
    ax3 = plt.subplot(3, 3, 3, projection='polar')
    avg_scores = [df[subject].mean() for subject in subjects]
    angles = np.linspace(0, 2 * np.pi, len(subjects), endpoint=False).tolist()
    angles += angles[:1]  # 闭合图形
    avg_scores += avg_scores[:1]  # 闭合图形

    ax3.plot(angles, avg_scores, color=ACADEMIC_COLORS['secondary'], linewidth=3, marker='o', markersize=8)
    ax3.fill(angles, avg_scores, color=ACADEMIC_COLORS['secondary'], alpha=0.3)
    ax3.set_xticks(angles[:-1])
    ax3.set_xticklabels(subjects, color='#2C3E50')
    ax3.set_title('各科目平均分雷达图', fontsize=14, fontweight='bold', color='#2C3E50', pad=20)
    ax3.grid(True, alpha=0.3)

    # 5.4 成绩热力图
    ax4 = plt.subplot(3, 3, 4)
    correlation_matrix = df[subjects].corr()
    sns.heatmap(correlation_matrix, annot=True, fmt='.2f', cmap='RdYlBu_r',
                center=0, ax=ax4, cbar_kws={'label': '相关系数'})
    ax4.set_title('科目间相关性热力图', fontsize=14, fontweight='bold', color='#2C3E50')
    ax4.tick_params(colors='#2C3E50')

    # 5.5 前10名学生成绩对比
    ax5 = plt.subplot(3, 3, 5)
    top10 = df.nlargest(10, '总分')
    x_pos = np.arange(len(top10))

    # 堆叠柱状图
    bottom = np.zeros(len(top10))
    for i, subject in enumerate(subjects):
        values = top10[subject]
        ax5.bar(x_pos, values, bottom=bottom, label=subject,
                color=colors[i], alpha=0.8)
        bottom += values

    ax5.set_title('前10名学生各科目成绩', fontsize=14, fontweight='bold', color='#2C3E50')
    ax5.set_xlabel('学生排名', color='#2C3E50')
    ax5.set_ylabel('成绩', color='#2C3E50')
    ax5.set_xticks(x_pos)
    ax5.set_xticklabels([f"第{i + 1}名" for i in range(10)], rotation=45)
    ax5.tick_params(colors='#2C3E50')
    ax5.legend(bbox_to_anchor=(1.05, 1), loc='upper left')
    ax5.grid(True, alpha=0.3)

    # 5.6 各科目成绩分布密度图
    ax6 = plt.subplot(3, 3, 6)
    for i, subject in enumerate(subjects):
        df[subject].plot(kind='density', ax=ax6, label=subject,
                         color=colors[i], linewidth=2, alpha=0.8)

    ax6.set_title('各科目成绩分布密度图', fontsize=14, fontweight='bold', color='#2C3E50')
    ax6.set_xlabel('成绩', color='#2C3E50')
    ax6.set_ylabel('密度', color='#2C3E50')
    ax6.tick_params(colors='#2C3E50')
    ax6.legend()
    ax6.grid(True, alpha=0.3)

    # 5.7 异常值统计
    ax7 = plt.subplot(3, 3, 7)
    outlier_counts = [outlier_info[subject] for subject in subjects]
    bars = ax7.bar(subjects, outlier_counts, color=ACADEMIC_COLORS['success'], alpha=0.8)
    ax7.set_title('各科目异常值数量', fontsize=14, fontweight='bold', color='#2C3E50')
    ax7.set_xlabel('科目', color='#2C3E50')
    ax7.set_ylabel('异常值数量', color='#2C3E50')
    ax7.tick_params(colors='#2C3E50')
    ax7.grid(True, alpha=0.3, axis='y')

    # 添加数值标签
    for bar, count in zip(bars, outlier_counts):
        if count > 0:
            ax7.text(bar.get_x() + bar.get_width() / 2., bar.get_height() + 0.1,
                     str(count), ha='center', va='bottom', fontweight='bold')

    # 5.8 总分排名分布
    ax8 = plt.subplot(3, 3, 8)
    ax8.scatter(range(len(df)), df['总分'].sort_values(ascending=False),
                color=ACADEMIC_COLORS['info'], alpha=0.6, s=20)
    ax8.set_title('总分排名分布', fontsize=14, fontweight='bold', color='#2C3E50')
    ax8.set_xlabel('排名', color='#2C3E50')
    ax8.set_ylabel('总分', color='#2C3E50')
    ax8.tick_params(colors='#2C3E50')
    ax8.grid(True, alpha=0.3)

    # 5.9 各科目标准差对比
    ax9 = plt.subplot(3, 3, 9)
    std_scores = [df[subject].std() for subject in subjects]
    bars = ax9.bar(subjects, std_scores, color=ACADEMIC_COLORS['accent'], alpha=0.8)
    ax9.set_title('各科目成绩离散程度', fontsize=14, fontweight='bold', color='#2C3E50')
    ax9.set_xlabel('科目', color='#2C3E50')
    ax9.set_ylabel('标准差', color='#2C3E50')
    ax9.tick_params(colors='#2C3E50')
    ax9.grid(True, alpha=0.3, axis='y')

    plt.tight_layout()
    plt.savefig('gaokao_basic_analysis.png', dpi=300, bbox_inches='tight', facecolor='#F8F9FA')
    plt.show()


# 6. 规范化数据可视化
def create_normalization_visualizations(df, df_standard, df_minmax):
    """创建规范化数据的可视化"""
    print("\n生成规范化数据可视化图表...")

    subjects = ['语文', '数学', '英语', '物理', '化学', '生物']
    colors = ACADEMIC_COLORS['pastel'][:len(subjects)]

    fig, axes = plt.subplots(2, 2, figsize=(16, 12))
    fig.patch.set_facecolor('#F8F9FA')
    fig.suptitle('数据规范化效果对比', fontsize=18, fontweight='bold', color='#2C3E50')

    # 6.1 原始数据 vs 标准化数据
    ax1 = axes[0, 0]
    for i, subject in enumerate(subjects):
        # 原始数据
        ax1.scatter([i] * len(df), df[subject], alpha=0.5, s=30,
                    color=colors[i], label=f'{subject}(原始)')
        # 标准化数据
        ax1.scatter([i + 0.3] * len(df_standard), df_standard[subject], alpha=0.5, s=30,
                    color=ACADEMIC_COLORS['primary'], marker='x', label=f'{subject}(标准化)')

    ax1.set_title('原始数据 vs 标准化数据', fontsize=14, fontweight='bold', color='#2C3E50')
    ax1.set_xlabel('科目', color='#2C3E50')
    ax1.set_ylabel('成绩值', color='#2C3E50')
    ax1.set_xticks(range(len(subjects)))
    ax1.set_xticklabels(subjects)
    ax1.tick_params(colors='#2C3E50')
    ax1.grid(True, alpha=0.3)

    # 6.2 标准化数据分布
    ax2 = axes[0, 1]
    for i, subject in enumerate(subjects):
        df_standard[subject].plot(kind='density', ax=ax2, label=subject,
                                  color=colors[i], linewidth=2)

    ax2.set_title('标准化数据分布', fontsize=14, fontweight='bold', color='#2C3E50')
    ax2.set_xlabel('标准化值', color='#2C3E50')
    ax2.set_ylabel('密度', color='#2C3E50')
    ax2.tick_params(colors='#2C3E50')
    ax2.legend()
    ax2.grid(True, alpha=0.3)

    # 6.3 归一化数据分布
    ax3 = axes[1, 0]
    for i, subject in enumerate(subjects):
        df_minmax[subject].plot(kind='density', ax=ax3, label=subject,
                                color=colors[i], linewidth=2)

    ax3.set_title('归一化数据分布', fontsize=14, fontweight='bold', color='#2C3E50')
    ax3.set_xlabel('归一化值 (0-1)', color='#2C3E50')
    ax3.set_ylabel('密度', color='#2C3E50')
    ax3.tick_params(colors='#2C3E50')
    ax3.legend()
    ax3.grid(True, alpha=0.3)

    # 6.4 规范化前后对比箱线图
    ax4 = axes[1, 1]

    # 原始数据
    original_data = [df[subject] for subject in subjects]
    bp1 = ax4.boxplot(original_data, positions=np.array(range(len(subjects))) * 3 - 0.8,
                      patch_artist=True, widths=0.6)
    for patch in bp1['boxes']:
        patch.set_facecolor(ACADEMIC_COLORS['primary'])
        patch.set_alpha(0.7)

    # 标准化数据
    standard_data = [df_standard[subject] for subject in subjects]
    bp2 = ax4.boxplot(standard_data, positions=np.array(range(len(subjects))) * 3,
                      patch_artist=True, widths=0.6)
    for patch in bp2['boxes']:
        patch.set_facecolor(ACADEMIC_COLORS['secondary'])
        patch.set_alpha(0.7)

    # 归一化数据
    minmax_data = [df_minmax[subject] for subject in subjects]
    bp3 = ax4.boxplot(minmax_data, positions=np.array(range(len(subjects))) * 3 + 0.8,
                      patch_artist=True, widths=0.6)
    for patch in bp3['boxes']:
        patch.set_facecolor(ACADEMIC_COLORS['accent'])
        patch.set_alpha(0.7)

    ax4.set_title('规范化前后对比', fontsize=14, fontweight='bold', color='#2C3E50')
    ax4.set_xlabel('科目', color='#2C3E50')
    ax4.set_ylabel('数值', color='#2C3E50')
    ax4.set_xticks(range(0, len(subjects) * 3, 3))
    ax4.set_xticklabels(subjects)
    ax4.tick_params(colors='#2C3E50')
    ax4.grid(True, alpha=0.3)
    ax4.legend(['原始数据', '标准化数据', '归一化数据'], loc='upper right')

    plt.tight_layout()
    plt.savefig('gaokao_normalization_analysis.png', dpi=300, bbox_inches='tight', facecolor='#F8F9FA')
    plt.show()


# 7. 综合分析报告
def generate_comprehensive_report(df, stats_df, correlation_matrix):
    """生成综合分析报告"""
    print("\n" + "=" * 60)
    print("综合分析报告")
    print("=" * 60)

    # 7.1 成绩概况
    print("1. 成绩概况:")
    print(f"   - 总分最高分: {df['总分'].max()} (学生: {df.loc[df['总分'].idxmax(), '学生ID']})")
    print(f"   - 总分最低分: {df['总分'].min()} (学生: {df.loc[df['总分'].idxmin(), '学生ID']})")
    print(f"   - 总分平均分: {df['总分'].mean():.2f}")
    print(f"   - 总分标准差: {df['总分'].std():.2f}")

    # 7.2 科目分析
    print("\n2. 科目分析:")
    best_subject = stats_df['mean'].idxmax()
    worst_subject = stats_df['mean'].idxmin()
    most_stable = stats_df['std'].idxmin()
    most_variable = stats_df['std'].idxmax()

    print(f"   - 平均分最高科目: {best_subject} ({stats_df.loc[best_subject, 'mean']:.2f})")
    print(f"   - 平均分最低科目: {worst_subject} ({stats_df.loc[worst_subject, 'mean']:.2f})")
    print(f"   - 成绩最稳定科目: {most_stable} (标准差: {stats_df.loc[most_stable, 'std']:.2f})")
    print(f"   - 成绩最波动科目: {most_variable} (标准差: {stats_df.loc[most_variable, 'std']:.2f})")

    # 7.3 相关性分析
    print("\n3. 科目相关性分析:")
    # 找出相关性最高的科目对
    corr_pairs = []
    for i in range(len(correlation_matrix.columns)):
        for j in range(i + 1, len(correlation_matrix.columns)):
            subject1 = correlation_matrix.columns[i]
            subject2 = correlation_matrix.columns[j]
            corr_value = correlation_matrix.iloc[i, j]
            corr_pairs.append((subject1, subject2, corr_value))

    corr_pairs.sort(key=lambda x: abs(x[2]), reverse=True)

    print(f"   - 正相关性最强: {corr_pairs[0][0]} 与 {corr_pairs[0][1]} (r={corr_pairs[0][2]:.3f})")
    print(f"   - 负相关性最强: {corr_pairs[-1][0]} 与 {corr_pairs[-1][1]} (r={corr_pairs[-1][2]:.3f})")

    # 7.4 学生分类
    print("\n4. 学生分类:")
    excellent = df[df['总分'] >= df['总分'].quantile(0.9)]
    good = df[(df['总分'] >= df['总分'].quantile(0.7)) & (df['总分'] < df['总分'].quantile(0.9))]
    average = df[(df['总分'] >= df['总分'].quantile(0.3)) & (df['总分'] < df['总分'].quantile(0.7))]
    poor = df[df['总分'] < df['总分'].quantile(0.3)]

    print(f"   - 优秀学生 (前10%): {len(excellent)} 人")
    print(f"   - 良好学生 (70%-90%): {len(good)} 人")
    print(f"   - 中等学生 (30%-70%): {len(average)} 人")
    print(f"   - 待提高学生 (后30%): {len(poor)} 人")

    return {
        'excellent': excellent,
        'good': good,
        'average': average,
        'poor': poor
    }


# 8. 学生成绩详细分析
def detailed_student_analysis(df):
    """学生成绩详细分析"""
    print("\n" + "=" * 60)
    print("学生成绩详细分析")
    print("=" * 60)

    # 8.1 单科状元
    subjects = ['语文', '数学', '英语', '物理', '化学', '生物']
    print("单科状元:")
    for subject in subjects:
        top_student = df.loc[df[subject].idxmax()]
        print(f"   {subject}: {top_student['学生ID']} - {top_student[subject]}分")

    # 8.2 偏科分析
    print("\n偏科分析:")
    df['成绩标准差'] = df[subjects].std(axis=1)
    most_balanced = df.loc[df['成绩标准差'].idxmin()]
    most_unbalanced = df.loc[df['成绩标准差'].idxmax()]

    print(f"   - 最均衡学生: {most_balanced['学生ID']} (成绩标准差: {most_balanced['成绩标准差']:.2f})")
    print(f"   - 最偏科学生: {most_unbalanced['学生ID']} (成绩标准差: {most_unbalanced['成绩标准差']:.2f})")

    # 8.3 进步潜力分析
    print("\n进步潜力分析:")
    # 找出单科成绩较低但总分中等的学生
    potential_students = df[(df['总分'] > df['总分'].median()) &
                            (df[subjects].min(axis=1) < df[subjects].quantile(0.3))]

    if len(potential_students) > 0:
        print(f"   - 有提升潜力学生: {len(potential_students)} 人")
        print("   - 代表学生:")
        for _, student in potential_students.head(3).iterrows():
            weakest_subject = subjects[student[subjects].idxmin()]
            print(f"     {student['学生ID']}: 最弱科目 {weakest_subject} ({student[weakest_subject]}分)")
    else:
        print("   - 暂无明显提升潜力学生")


# 主函数
def main():
    """主函数"""
    print("开始高考成绩数据分析...")

    try:
        # 1. 数据加载和探索
        df = load_and_explore_data()

        # 2. 数据预处理
        df_processed, outlier_info = data_preprocessing(df)

        # 3. 数据规范化
        df_standard, df_minmax, scaler_standard, scaler_minmax = data_normalization(df_processed)

        # 4. 基础统计分析
        stats_df, correlation_matrix = basic_statistical_analysis(df_processed)

        # 5. 基础可视化
        create_basic_visualizations(df_processed, outlier_info)

        # 6. 规范化数据可视化
        create_normalization_visualizations(df_processed, df_standard, df_minmax)

        # 7. 综合分析报告
        student_categories = generate_comprehensive_report(df_processed, stats_df, correlation_matrix)

        # 8. 学生成绩详细分析
        detailed_student_analysis(df_processed)

        print("\n" + "=" * 60)
        print("分析完成！生成的文件:")
        print("- gaokao_basic_analysis.png (基础分析图表)")
        print("- gaokao_normalization_analysis.png (规范化分析图表)")
        print("=" * 60)

    except Exception as e:
        print(f"分析过程中出现错误: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()

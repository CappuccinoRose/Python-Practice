# Python Practice

这是一个 Python 练手项目集合，包含基础语法练习、桌面 GUI、绘图可视化、数据分析、机器学习实验、文档生成和网络请求示例等内容。

## 项目结构

```text
demo/
├── application/      # KKT / 机器学习相关实验
├── demo_heroShow/    # Flask + 网络请求展示示例
├── illustration/     # 几何、向量、超平面、核函数等可视化
├── normal/           # 基础练习、小工具、数据分析入门
├── python_docx/      # Word 文档生成练习
├── score/            # 成绩 / 数据分析脚本
├── systemGuess/      # 随机生成与处理练习
├── tkinter/          # Tkinter 桌面小程序
├── turtle/           # Turtle 绘图练习
├── visualisation/    # Matplotlib / Plotly 可视化
└── watermelon/       # 西瓜数据集 / SVM 相关实验
```

## 环境准备

建议使用 Python 3.10 或更高版本。

```bash
python -m venv .venv
```

Windows PowerShell：

```powershell
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

## 运行示例

普通脚本：

```bash
python demo/normal/demo_whetherPrime.py
```

Tkinter 桌面程序：

```bash
python demo/tkinter/demo_calculator.py
```

Turtle 绘图程序：

```bash
python demo/turtle/demo_flower.py
```

Flask 示例：

```bash
python demo/demo_heroShow/app.py
```

## 依赖说明

第三方依赖已整理在 `requirements.txt` 中，主要包括：

- 数据处理：`numpy`、`pandas`、`scipy`
- 可视化：`matplotlib`、`seaborn`、`plotly`
- 机器学习：`scikit-learn`、`imbalanced-learn`
- Web / 爬取：`flask`、`requests`、`lxml`
- 文档生成：`python-docx`
- 统计分析：`statsmodels`

## 健壮性核查

本项目已通过 Python 语法编译检查：

```bash
python -m compileall -q demo
```

详细核查结果见 `ROBUSTNESS_REPORT.md`。

当前建议重点优化：

- 将 `eval()` 替换为更安全的表达式解析。
- 为 `requests.get()` 增加 `timeout`。
- 将裸 `except:` 改为明确异常类型。
- 为交互式输入补充非法输入处理。
- 将运行时生成文件统一输出到独立目录。

## Git 上传说明

首次上传可按以下流程执行：

```bash
git init
git add .
git commit -m "first commit"
git branch -M main
git remote add origin https://github.com/CappuccinoRose/Python-Practice.git
git push -u origin main
```

说明：这里使用 `git add .`，是为了上传源码、README、依赖清单和核查报告；`.gitignore` 会排除虚拟环境、IDE 配置和缓存文件。

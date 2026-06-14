# Python 练手项目健壮性核查报告

## 核查范围

- 已核查 `demo/` 下 51 个 Python 源文件。
- 已排除 `.venv/`、`.idea/`、`__pycache__/` 等非源码目录。
- 已执行语法编译检查：`python -m compileall -q demo`，结果通过。

## 目录归类

| 目录 | 数量 | 内容说明 |
| --- | ---: | --- |
| `demo/application` | 1 | KKT / 机器学习相关实验 |
| `demo/demo_heroShow` | 1 | Flask + 爬取展示示例 |
| `demo/illustration` | 14 | 几何、向量、核函数、超平面等可视化示例 |
| `demo/normal` | 10 | 基础语法、数据分析、小工具、学生管理等练习 |
| `demo/python_docx` | 3 | Word 文档生成练习 |
| `demo/score` | 1 | 成绩/数据分析脚本 |
| `demo/systemGuess` | 2 | 随机生成与处理练习 |
| `demo/tkinter` | 6 | Tkinter 桌面小程序 |
| `demo/turtle` | 6 | Turtle 绘图练习 |
| `demo/visualisation` | 2 | Matplotlib / Plotly 可视化示例 |
| `demo/watermelon` | 5 | 西瓜数据集 / SVM 相关实验 |

## 已发现的主要风险

| 文件 | 风险点 | 建议 |
| --- | --- | --- |
| `demo/tkinter/demo_calculator.py` | 使用 `eval()` 计算表达式 | 后续可替换为安全表达式解析，限制允许的数字和运算符 |
| `demo/tkinter/demo_mathQuizPrescribedLimit.py` | 使用 `eval()` 计算题目答案 | 当前表达式由程序生成，风险较低；仍建议改成显式运算分支 |
| `demo/demo_heroShow/app.py` | `requests.get()` 未设置 `timeout` | 增加 `timeout=10`，避免网络阻塞 |
| `demo/normal/demo_novel.py` | `requests.get()` 未设置 `timeout`，并按标题直接写文件 | 增加超时、清理文件名非法字符、避免覆盖已有文件 |
| `demo/score/analysis.py` | 存在裸 `except:` | 改为捕获明确异常类型，避免隐藏真实错误 |
| 多个交互式脚本 | `input()` 未统一处理非法输入 | 后续可补充循环校验和错误提示 |
| 多个 GUI / 绘图脚本 | 依赖图形界面环境 | 在 README 中标注需本地桌面环境运行 |

## 已完成整理

- 新增 `.gitignore`，避免上传虚拟环境、IDE 配置、缓存和运行输出。
- 新增 `requirements.txt`，整理第三方依赖。
- 新增 `README.md`，说明项目结构、运行方式和注意事项。
- 新增本报告，记录本次健壮性核查结果。

## 后续优化建议

- 将高风险 `eval()` 替换为安全解析逻辑。
- 为网络请求统一设置超时和失败重试。
- 为会写文件的 demo 增加输出目录，例如 `outputs/`。
- 为可复用逻辑增加函数封装，避免脚本导入时立即执行。
- 对数据分析类脚本补充样例数据说明，方便别人复现。

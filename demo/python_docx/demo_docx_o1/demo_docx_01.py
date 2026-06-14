import pandas as pd
# 读取CSV文件
df = pd.read_csv('flowers.csv')
from docx import Document
def replace_text_in_doc(template_path, output_path, data_dict):
    # 加载模板文档
    doc = Document(template_path)
    # 遍历每个段落
    for paragraph in doc.paragraphs:
        for key, value in data_dict.items():
            if key in paragraph.text:
                paragraph.text = paragraph.text.replace(key, value)
    # 保存生成的文档
    doc.save(output_path)
# 循环遍历数据框的每一行
for index, row in df.iterrows():
    # 将行转换为字典
    data_dict = row.to_dict()
    # 格式化输出文件名
    output_path = f"flower_report_{index}.docx"
    # 调用函数生成报告
    replace_text_in_doc('flowertemplate.docx', output_path, data_dict)

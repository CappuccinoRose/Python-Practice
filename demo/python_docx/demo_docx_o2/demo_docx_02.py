import pandas as pd
# 读取CSV数据
df = pd.read_csv('contract_data.csv')

from docx import Document
def fill_contract(template_path, output_path, data_dict):
    doc = Document(template_path)
    # 遍历段落替换占位符
    for paragraph in doc.paragraphs:
        for key, value in data_dict.items():
            if f'#{key}#' in paragraph.text:
                paragraph.text = paragraph.text.replace(f'#{key}#', str(value))
    # 遍历表格替换占位符（如果模板中有表格）
    for table in doc.tables:
        for row in table.rows:
            for cell in row.cells:
                for key, value in data_dict.items():
                    if f'#{key}#' in cell.text:
                        cell.text = cell.text.replace(f'#{key}#', str(value))
    doc.save(output_path)

def number_to_cn(number):
    cn_numbers = ['零', '壹', '贰', '叁', '肆', '伍', '陆', '柒', '捌', '玖']
    cn_units = ['', '拾', '佰', '仟', '万', '亿']
    # 简化的转换逻辑（实际项目需更完整）
    s = str(int(number))
    result = ''
    for i, char in enumerate(s):
        result += cn_numbers[int(char)] + cn_units[len(s)-i-1]
    return result + '元整'

for index, row in df.iterrows():
    data = row.to_dict()
    data['金额大写'] = number_to_cn(data['金额'])  # 添加大写金额字段
    output_path = f'contract_{data["合同编号"]}.docx'
    fill_contract('contract_template.docx', output_path, data)

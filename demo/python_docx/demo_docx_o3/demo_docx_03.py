import csv
from docx import Document
# 读取数据
def read_data(csv_file):
    with open(csv_file, mode='r', encoding='utf-8') as file:
        reader = csv.DictReader(file)
        return list(reader)
# 替换模板中的占位符
def replace_placeholders(doc, data):
    for paragraph in doc.paragraphs:
        for key, value in data.items():
            placeholder = f'#{key}#'
            if placeholder in paragraph.text:
                paragraph.text = paragraph.text.replace(placeholder, value)
# 生成通知书
def generate_notifications(template_path, data_list):
    for i, data in enumerate(data_list):
        doc = Document(template_path)
        replace_placeholders(doc, data)
        output_path = f'notification_{i+1}.docx'
        doc.save(output_path)
        print(f'Generated: {output_path}')
# 主程序
if __name__ == '__main__':
    template_path = 'notification_template.docx'
    csv_file = 'notification_data.csv'
    data_list = read_data(csv_file)
    generate_notifications(template_path, data_list)

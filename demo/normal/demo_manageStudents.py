import csv

class Student:
    def __init__(self, sid, name, score):
        self.sid = sid
        self.name = name
        try:
            self.score = float(score)
        except ValueError:
            raise ValueError("成绩必须为数字")

class StudentManager:
    def __init__(self):
        self.students = []
        self.load_from_csv()  # 初始化时自动加载数据

    def add_student(self, sid, name, score):
        """添加学生信息"""
        try:
            # 检查学号是否已存在
            if any(s.sid == sid for s in self.students):
                raise ValueError("学号已存在")

            student = Student(sid, name, score)
            self.students.append(student)
            print("添加成功！")
        except ValueError as e:
            print(f"添加失败：{e}")

    def query_score(self, sid):
        """按学号查询成绩"""
        for student in self.students:
            if student.sid == sid:
                print(f"学号：{sid} 姓名：{student.name} 成绩：{student.score}")
                return
        print("未找到该学号的学生记录")

    def delete_student(self, sid):
        """删除学生记录"""
        for i, student in enumerate(self.students):
            if student.sid == sid:
                del self.students[i]
                print("删除成功！")
                return
        print("未找到该学号的学生记录")

    def save_to_csv(self):
        """保存数据到CSV文件"""
        try:
            with open('students.csv', 'w', newline='', encoding='utf-8') as f:
                writer = csv.writer(f)
                writer.writerow(['学号', '姓名', '成绩'])  # 写入表头
                for student in self.students:
                    writer.writerow([student.sid, student.name, student.score])
            print("数据保存成功！")
        except Exception as e:
            print(f"保存失败：{e}")

    def load_from_csv(self):
        """从CSV文件加载数据"""
        try:
            with open('students.csv', 'r', encoding='utf-8') as f:
                reader = csv.reader(f)
                next(reader)  # 跳过表头
                for row in reader:
                    if len(row) == 3:
                        try:
                            self.students.append(Student(row[0], row[1], row[2]))
                        except ValueError:
                            print(f"忽略无效数据行：{row}")
        except FileNotFoundError:
            print("未找到数据文件，将创建新文件")
        except Exception as e:
            print(f"加载数据失败：{e}")

def main():
    manager = StudentManager()

    while True:
        print("\n学生成绩管理系统")
        print("1. 添加学生信息")
        print("2. 查询学生成绩")
        print("3. 删除学生记录")
        print("4. 保存数据到文件")
        print("5. 退出系统")

        choice = input("请选择操作（1-5）：")
        if choice == '1':
            try:
                sid = input("请输入学号：").strip()
                name = input("请输入姓名：").strip()
                score = input("请输入成绩：").strip()
                if not sid or not name or not score:
                    raise ValueError("输入不能为空")
                manager.add_student(sid, name, score)
            except Exception as e:
                print(f"输入错误：{e}")
        elif choice == '2':
            sid = input("请输入要查询的学号：").strip()
            manager.query_score(sid)
        elif choice == '3':
            sid = input("请输入要删除的学号：").strip()
            manager.delete_student(sid)
        elif choice == '4':
            manager.save_to_csv()
        elif choice == '5':
            manager.save_to_csv()  # 退出前自动保存
            print("感谢使用，再见！")
            break
        else:
            print("无效的输入，请重新选择")

if __name__ == "__main__":
    main()
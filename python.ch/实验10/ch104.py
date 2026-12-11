class Student:
    def __init__(self, name, course_list):
        self.name = name
        self.course_list = course_list

    def __str__(self):
        return f"学生：{self.name}"

    def __len__(self):
        return len(self.course_list)

if __name__ == "__main__":
    s = Student("李四", ["语文", "数学", "英语"])
    print(s)
    print("课程数量：", len(s))
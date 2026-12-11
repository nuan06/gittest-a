class Student:
    def __init__(self, name, sid, score):
        self.name = name
        self.sid = sid
        self.score = score

    def show_info(self):
        print(f"姓名：{self.name}，学号：{self.sid}，分数：{self.score}")

if __name__ == "__main__":
    s1 = Student("张三", "2026001", 88)
    s1.show_info()
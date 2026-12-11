class Student:
    def __init__(self, name, sid, score):
        self.name = name
        self.sid = sid
        self.score = score

    def show(self):
        print(f"{self.sid} {self.name} 成绩：{self.score}")

class ScoreManager:
    def __init__(self):
        self.stu_list = []

    def add(self, stu):
        self.stu_list.append(stu)

    def show_all(self):
        for s in self.stu_list:
            s.show()

    def avg_score(self):
        if not self.stu_list:
            return 0
        return sum(s.score for s in self.stu_list) / len(self.stu_list)

if __name__ == "__main__":
    mgr = ScoreManager()
    mgr.add(Student("张三", "2026001", 88))
    mgr.add(Student("李四", "2026002", 92))
    mgr.show_all()
    print(f"平均分：{mgr.avg_score():.2f}")
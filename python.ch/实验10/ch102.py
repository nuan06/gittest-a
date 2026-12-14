class Person:
    def speak(self):
        print("人可以说话")

class Teacher(Person):
    # def speak(self):
    #     print("老师讲课")
    def print(self):
        print("1234")

if __name__ == "__main__":
    t = Teacher()
    s = Person()
    t.speak()
    t.print()
    s.speak()
class Person:
    def speak(self):
        print("人可以说话")

class Teacher(Person):
    def speak(self):
        print("老师讲课")

if __name__ == "__main__":
    t = Teacher()
    t.speak()
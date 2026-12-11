class Person:
    def speak(self):
        pass

class Teacher(Person):
    def speak(self):
        print("老师讲课")

class Doctor(Person):
    def speak(self):
        print("医生问诊")

def test_poly(p):
    p.speak()

if __name__ == "__main__":
    t = Teacher()
    d = Doctor()
    test_poly(t)
    test_poly(d)